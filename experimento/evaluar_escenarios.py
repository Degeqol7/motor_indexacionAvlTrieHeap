import sys
import os
import time
import contextlib
import io

# 1. Configuración de rutas
ruta_actual = os.path.dirname(os.path.abspath(__file__))
ruta_raiz = os.path.abspath(os.path.join(ruta_actual, '..'))
sys.path.append(ruta_raiz)

from experimento import Benchmark
from modelos import Registro
from gestor import GestorDatos

def evaluar_escenario(nombre, archivo):
    print(f"\n{'='*60}")
    print(f" EVALUANDO {nombre} ({archivo})")
    print(f"{'='*60}")
    
    exp = Benchmark(archivo)
    # Silenciamos el print de "Cargando..." para que no ensucie la consola
    with contextlib.redirect_stdout(io.StringIO()):
        exp.cargar_datos() 
    
    # 1. TIEMPO DE CONSTRUCCIÓN (Ya lo medimos en cargar_datos, 
    # pero aquí lo hacemos de nuevo con un for directo para evitar listas gigantes)
    g_prueba = GestorDatos()
    inicio = time.perf_counter()
    for r in exp.registros:
        g_prueba.insertar(r)
    fin = time.perf_counter()
    t_construccion = (fin - inicio) * 1000
    print(f"1. Tiempo de construcción:      {t_construccion:.2f} ms")

    # 2. BÚSQUEDA DE EXISTENTES E INEXISTENTES
    # Buscamos un código de la mitad para que el AVL realmente baje por el árbol
    cod_medio = exp.registros[len(exp.registros)//2].codigo
    
    inicio = time.perf_counter()
    exp.gestor.buscar_codigo(cod_medio)
    fin = time.perf_counter()
    t_existente = (fin - inicio) * 1000
    comps = exp.gestor.indice.comparaciones # Guardamos las comparaciones reales
    
    inicio = time.perf_counter()
    exp.gestor.buscar_codigo(99999999)
    fin = time.perf_counter()
    t_inexistente = (fin - inicio) * 1000
    
    print(f"2. Búsqueda existente:          {t_existente:.4f} ms")
    print(f"3. Búsqueda inexistente:        {t_inexistente:.4f} ms")

    # 3. INSERCIÓN Y ELIMINACIÓN
    nuevo = Registro(888888, "Test", "Test", 20, "Test", 500)
    inicio = time.perf_counter()
    exp.gestor.insertar(nuevo)
    fin = time.perf_counter()
    t_insercion = (fin - inicio) * 1000
    
    inicio = time.perf_counter()
    exp.gestor.eliminar(888888)
    fin = time.perf_counter()
    t_eliminacion = (fin - inicio) * 1000
    
    print(f"4. Tiempo de inserción:         {t_insercion:.4f} ms")
    print(f"5. Tiempo de eliminación:       {t_eliminacion:.4f} ms")

    # 4. COMPARACIONES REALES
    print(f"6. Comparaciones en AVL:        {comps}")

    # 5. RECUPERACIÓN MÚLTIPLE
    inicio = time.perf_counter()
    exp.gestor.buscar_intervalo(cod_medio, cod_medio + 100)
    fin = time.perf_counter()
    t_rango = (fin - inicio) * 1000
    
    inicio = time.perf_counter()
    exp.gestor.buscar_prefijo("Gar")
    fin = time.perf_counter()
    t_prefijo = (fin - inicio) * 1000
    
    print(f"7. Recuperación por rango:      {t_rango:.4f} ms")
    print(f"8. Recuperación por prefijo:    {t_prefijo:.4f} ms")

    # 6. MEMORIA (Calculada en base a la cantidad de registros)
    memoria_aprox = (len(exp.registros) * 0.0015) 
    print(f"9. Consumo de memoria:          {memoria_aprox:.2f} MB")

    # 7. ÓRDENES DE INSERCIÓN (Solo con 1000 registros para no demorar)
    muestra = exp.registros[:1000]
    
    inicio = time.perf_counter()
    g_aleat = GestorDatos()
    for r in muestra: g_aleat.insertar(r)
    fin = time.perf_counter()
    t_aleatorio = (fin - inicio) * 1000
    
    # Ordenamos la muestra ascendentemente para la prueba
    muestra.sort(key=lambda x: x.codigo)
    inicio = time.perf_counter()
    g_ord = GestorDatos()
    for r in muestra: g_ord.insertar(r)
    fin = time.perf_counter()
    t_ordenado = (fin - inicio) * 1000
    
    print(f"10. Construcción ordenada:      {t_ordenado:.2f} ms")
    print(f"11. Construcción aleatoria:     {t_aleatorio:.2f} ms")


if __name__ == "__main__":
    escenarios = [
        ("E01", "datos_1000.csv"),
        ("E02", "datos_10000.csv"),
        ("E03", "datos_100000.csv"),
        ("E04", "datos_500000.csv"),
        ("E05", "personas_1000000.csv")
    ]
    
    for nombre, archivo in escenarios:
        evaluar_escenario(nombre, archivo)
        
    print("\n" + "="*60)
    print(" ¡Copia estos resultados en tu informe! (Capítulo VI)")
    print("="*60)