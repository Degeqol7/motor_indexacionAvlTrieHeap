# comparacion.py
import sys
import os
import time
import statistics

ruta_actual = os.path.dirname(os.path.abspath(__file__))
ruta_raiz = os.path.abspath(os.path.join(ruta_actual, '..'))
sys.path.append(ruta_raiz)

from experimento import Benchmark
from estructuras.heap import MonticuloTopK


# =====================================================================
# UTILIDAD DE MEDICIÓN (mediana + desviación, N repeticiones)
# =====================================================================
def medir(funcion, repeticiones=5):
    tiempos = []
    resultado = None
    for _ in range(repeticiones):
        inicio = time.perf_counter()
        resultado = funcion()
        fin = time.perf_counter()
        tiempos.append((fin - inicio) * 1000)   # ms
    return {
        "mediana": statistics.median(tiempos),
        "desv": statistics.stdev(tiempos) if len(tiempos) > 1 else 0.0,
        "resultado": resultado,
    }


def imprimir_speedup(t_a, t_b, nombre_a, nombre_b):
    """Imprime quién gana y por cuánto, sin '0.0x' engañoso."""
    if t_a <= t_b:
        print(f"   - Speedup:      {t_b / t_a:.2f}x más rápido ({nombre_a})")
    else:
        print(f"   - Speedup:      {t_a / t_b:.2f}x más rápido ({nombre_b})")


# =====================================================================
# MAIN
# =====================================================================
if __name__ == "__main__":
    print("Cargando 1 millón de datos para las pruebas comparativas...")
    exp = Benchmark('personas_1000000.csv')
    exp.cargar_datos()

    print("\n" + "=" * 60)
    print(" COMPARACIÓN DE RENDIMIENTO (E05: 1,000,000 de registros)")
    print("=" * 60)

    # =================================================================
    # OPERACIÓN 1: BÚSQUEDA EXACTA
    # =================================================================
    codigo_buscar = exp.registros[-1].codigo

    def busqueda_avl():
        return exp.gestor.buscar_codigo(codigo_buscar)

    def busqueda_secuencial():
        for r in exp.registros:
            if r.codigo == codigo_buscar:
                return r
        return None

    # Verificar equivalencia
    res_avl = busqueda_avl()
    res_sec = busqueda_secuencial()
    assert res_avl is not None and res_sec is not None and \
           res_avl.codigo == res_sec.codigo, \
           "¡Búsqueda exacta devuelve resultados distintos!"

    r_avl = medir(busqueda_avl)
    r_sec = medir(busqueda_secuencial)

    print(f"\n1. BÚSQUEDA EXACTA (Código: {codigo_buscar}):")
    print(f"   - AVL:          {r_avl['mediana']:.4f} ms  (desv {r_avl['desv']:.4f})")
    print(f"   - Secuencial:   {r_sec['mediana']:.4f} ms  (desv {r_sec['desv']:.4f})")
    imprimir_speedup(r_avl['mediana'], r_sec['mediana'], "AVL", "Secuencial")

    # =================================================================
    # OPERACIÓN 2: BÚSQUEDA POR PREFIJO (Trie PURO vs startswith)
    # =================================================================
    prefijo = "Gar"
    prefijo_norm = prefijo.lower()

    # Pre-normalizar UNA VEZ, en lista paralela (fuera del cronómetro)
    apellidos_norm = [r.apellidos.lower() for r in exp.registros]

    def busqueda_trie():
        # Trie PURO: no convierte códigos a registros
        return len(exp.gestor.trie.buscar_prefijo(prefijo))

    def busqueda_startswith():
        n = 0
        for ape in apellidos_norm:
            if ape.startswith(prefijo_norm):
                n += 1
        return n

    # Verificar equivalencia
    n_trie = busqueda_trie()
    n_start = busqueda_startswith()
    assert n_trie == n_start, f"¡Distintos! Trie={n_trie}, startswith={n_start}"

    r_trie = medir(busqueda_trie)
    r_start = medir(busqueda_startswith)

    print(f"\n2. BÚSQUEDA POR PREFIJO (Prefijo: '{prefijo}', {n_trie} coincidencias):")
    print(f"   - Trie:         {r_trie['mediana']:.4f} ms  (desv {r_trie['desv']:.4f})")
    print(f"   - startswith:   {r_start['mediana']:.4f} ms  (desv {r_start['desv']:.4f})")
    imprimir_speedup(r_trie['mediana'], r_start['mediana'], "Trie", "startswith")

    # =================================================================
    # OPERACIÓN 3: TOP K (Heap PURO vs sorted)
    # =================================================================
    K = 10

    # Extraer datos UNA VEZ, fuera del cronómetro (misma fuente para ambos)
    datos = [(r.puntaje, r.codigo) for r in exp.registros]

    def top_heap():
        h = MonticuloTopK(K)
        for p, c in datos:
            h.ofrecer(p, c)
        return h.obtener_top()

    def top_sorted():
        return sorted(datos, reverse=True)[:K]

    # Verificar equivalencia SOLO en puntajes (los empates pueden ordenar distinto)
    top_h = top_heap()
    top_s = top_sorted()
    puntajes_h = [p for p, _ in top_h]
    puntajes_s = [p for p, _ in top_s]

    if puntajes_h != puntajes_s:
        print("\n   ⚠️  ATENCIÓN: los Top-10 difieren en puntajes.")
        print(f"      Heap:   {top_h[:3]}")
        print(f"      Sorted: {top_s[:3]}")
        raise AssertionError("El Heap no encuentra los mismos puntajes que sorted")
    else:
        print(f"\n   ✅ Verificación OK: ambos devuelven los mismos {K} puntajes.")

    r_heap = medir(top_heap)
    r_sorted = medir(top_sorted)

    print(f"\n3. TOP {K} PUNTAJES:")
    print(f"   - Heap:         {r_heap['mediana']:.4f} ms  (desv {r_heap['desv']:.4f})")
    print(f"   - Ordenar todo: {r_sorted['mediana']:.4f} ms  (desv {r_sorted['desv']:.4f})")
    imprimir_speedup(r_heap['mediana'], r_sorted['mediana'], "Heap", "sorted")

    print("\n" + "=" * 60)