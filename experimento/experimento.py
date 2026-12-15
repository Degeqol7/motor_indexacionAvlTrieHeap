import sys
import os
import csv
import time

# 1. Configuración de rutas para encontrar modelos, gestor y el CSV
ruta_actual = os.path.dirname(os.path.abspath(__file__))
ruta_raiz = os.path.abspath(os.path.join(ruta_actual, '..'))
sys.path.append(ruta_raiz)

from gestor import GestorDatos
from modelos import Registro

class ErrorValidacion(Exception):
    """Excepción exclusiva para manejar errores de datos en el experimento."""
    pass

class Benchmark:
    def __init__(self, ruta_csv):
        """Inicializa el Benchmark con la ruta del archivo CSV."""
        self.ruta_csv = os.path.join(ruta_raiz, ruta_csv)
        self.gestor = GestorDatos()
        self.registros = []

    # ==========================================
    # RF01: CARGA E INDEXACIÓN
    # ==========================================
    def cargar_datos(self):
        """Lee el archivo CSV, crea los objetos Registro y los inserta en el GestorDatos.
        Imprime el tiempo total de construcción de las estructuras."""
        print(f"Cargando {self.ruta_csv}...")
        with open(self.ruta_csv, encoding="utf-8") as f:
            for fila in csv.DictReader(f):
                self.registros.append(Registro(
                    fila['Codigo'], fila['Nombres'], fila['Apellidos'], 
                    fila['Edad'], fila['Ciudad'], fila['Puntaje']
                ))
        
        inicio = time.perf_counter()
        for r in self.registros:
            self.gestor.insertar(r)
        fin = time.perf_counter()
        
        tiempo = (fin - inicio) * 1000
        print(f"✅ {self.gestor.total} registros cargados en {tiempo:.2f} ms.")
        return tiempo

    # ==========================================
    # VALIDACIONES (Solo para experimentos)
    # ==========================================
    def _validar(self, codigo, nombres, apellidos, edad, ciudad, puntaje):
        """Valida que los datos cumplan con los tipos y rangos exigidos.
        Lanza un ErrorValidacion si algo está mal."""
        try:
            cod, ed, pun = int(codigo), int(edad), int(puntaje)
        except ValueError:
            raise ErrorValidacion("El código, edad y puntaje deben ser números enteros.")
        if not str(nombres).strip() or not str(apellidos).strip() or not str(ciudad).strip():
            raise ErrorValidacion("Nombres, apellidos y ciudad no pueden estar vacíos.")
        if ed < 0 or ed > 120:
            raise ErrorValidacion(f"La edad ({ed}) debe estar entre 0 y 120.")
        if pun < 0 or pun > 1000:
            raise ErrorValidacion(f"El puntaje ({pun}) debe estar entre 0 y 1000.")
        return cod, nombres, apellidos, ed, ciudad, pun

    # ==========================================
    # RF02: BÚSQUEDA EXACTA
    # ==========================================
    def buscar(self, codigo):
        """Busca un registro por su código exacto.
        Retorna una tupla: (Registro, tiempo_en_ms, comparaciones_avl)."""
        inicio = time.perf_counter()
        res = self.gestor.buscar_codigo(codigo)
        fin = time.perf_counter()
        
        if res:
            print(f"✅ Encontrado: {res.nombres} {res.apellidos} | Tiempo: {(fin-inicio)*1000:.4f} ms | Comparaciones: {self.gestor.indice.comparaciones}")
        else:
            print(f"❌ Código {codigo} no encontrado. Tiempo: {(fin-inicio)*1000:.4f} ms")
            
        return res, (fin - inicio) * 1000, self.gestor.indice.comparaciones

    # ==========================================
    # RF03: BÚSQUEDA POR RANGO (Usando Yield)
    # ==========================================
    def buscar_rango(self, inicio_cod, fin_cod):
        """Busca un rango de códigos y retorna los registros uno a uno usando yield.
        Útil para ahorrar memoria en rangos muy grandes."""
        print(f"\n🔍 Buscando en rango [{inicio_cod} - {fin_cod}]:")
        inicio = time.perf_counter()
        resultados = self.gestor.buscar_intervalo(inicio_cod, fin_cod)
        fin = time.perf_counter()
        
        print(f"⏱️ Tiempo de extracción: {(fin-inicio)*1000:.4f} ms.")
        for r in resultados:
            yield r

    # ==========================================
    # RF04: BÚSQUEDA POR PREFIJO (Usando Yield)
    # ==========================================
    def buscar_prefijo(self, prefijo):
        """Busca apellidos por prefijo y retorna los registros uno a uno usando yield.
        Evita cargar miles de resultados en memoria de golpe."""
        print(f"\n🔍 Buscando apellidos con '{prefijo}':")
        inicio = time.perf_counter()
        resultados = self.gestor.buscar_prefijo(prefijo)
        fin = time.perf_counter()
        
        print(f"⏱️ Tiempo de búsqueda: {(fin-inicio)*1000:.4f} ms. Encontrados: {len(resultados)}")
        for r in resultados:
            yield r

    # ==========================================
    # RF05: TOP K
    # ==========================================
    def top_k(self, k):
        """Obtiene los K registros con los puntajes más altos e imprime el podio."""
        print(f"\n🏆 Top {k} mejores puntajes:")
        inicio = time.perf_counter()
        res = self.gestor.top_k(k)
        fin = time.perf_counter()
        
        for i, r in enumerate(res, 1):
            print(f"   {i}. {r.nombres} {r.apellidos} - {r.puntaje} pts")
        print(f"⏱️ Tiempo: {(fin-inicio)*1000:.4f} ms")

    # ==========================================
    # RF06: ORDENADOS
    # ==========================================
    def ordenados(self, ascendente=True):
        """Muestra los registros ordenados por código (ascendente o descendente).
        Aprovecha el recorrido in-orden del AVL."""
        print(f"\n📋 Registros ordenados ({'Ascendente' if ascendente else 'Descendente'}):")
        inicio = time.perf_counter()
        res = self.gestor.ordenados(ascendente)
        fin = time.perf_counter()
        
        for r in res[:10]: # Muestra solo los primeros 10 en consola
            print(f"   {r.codigo} - {r.apellidos}")
        print(f"⏱️ Tiempo: {(fin-inicio)*1000:.4f} ms")

    # ==========================================
    # RF07: INSERTAR
    # ==========================================
    def insertar(self, codigo, nombres, apellidos, edad, ciudad, puntaje):
        """Inserta un nuevo registro validando los tipos y rangos.
        Actualiza el AVL y el Trie simultáneamente."""
        try:
            c, nom, ape, ed, ciu, pun = self._validar(codigo, nombres, apellidos, edad, ciudad, puntaje)
        except ErrorValidacion as e:
            print(f"❌ Error: {e}")
            return
            
        nuevo = Registro(c, nom, ape, ed, ciu, pun)
        inicio = time.perf_counter()
        exito = self.gestor.insertar(nuevo)
        fin = time.perf_counter()
        
        if exito:
            print(f"✅ Registro {c} insertado en {(fin-inicio)*1000:.4f} ms.")
        else:
            print(f"❌ Error: El código {c} ya existe.")

    # ==========================================
    # RF08: ACTUALIZAR
    # ==========================================
    def actualizar(self, codigo, nuevos_apellidos, nuevo_puntaje):
        """Actualiza un registro existente. Si cambia el apellido, 
        reubica la referencia en el Trie para mantener la consistencia."""
        actual = self.gestor.buscar_codigo(codigo)
        if not actual:
            print(f"❌ Error: El código {codigo} no existe.")
            return
        
        try:
            c, nom, ape, ed, ciu, pun = self._validar(codigo, actual.nombres, nuevos_apellidos, actual.edad, actual.ciudad, nuevo_puntaje)
        except ErrorValidacion as e:
            print(f"❌ Error: {e}")
            return

        modificado = Registro(c, nom, ape, ed, ciu, pun)
        inicio = time.perf_counter()
        self.gestor.actualizar(codigo, modificado)
        fin = time.perf_counter()
        print(f"✅ Registro {codigo} actualizado en {(fin-inicio)*1000:.4f} ms.")

    # ==========================================
    # RF09: ELIMINAR
    # ==========================================
    def eliminar(self, codigo):
        """Elimina un registro por su código. 
        Lo remueve del AVL y borra el apellido del Trie."""
        inicio = time.perf_counter()
        exito = self.gestor.eliminar(codigo)
        fin = time.perf_counter()
        
        if exito:
            print(f"✅ Registro {codigo} eliminado en {(fin-inicio)*1000:.4f} ms.")
        else:
            print(f"❌ Error: El código {codigo} no existe.")

    # ==========================================
    # RF10: ESTADÍSTICAS
    # ==========================================
    def estadisticas(self):
        """Muestra el panel de rendimiento con la altura del AVL, 
        el total de registros y los apellidos en el Trie."""
        s = self.gestor.estadisticas()
        print(f"\n📊 ESTADÍSTICAS DEL SISTEMA:")
        print(f"   Total Registros: {self.gestor.total}")
        print(f"   Altura AVL: {s['indice_codigo']['altura']}")
        print(f"   Apellidos en Trie: {s['trie']['apellidos_distintos']}")

    # ==========================================
    # BENCHMARKS (Para el informe E01-E05)
    # ==========================================
    def correr_benchmarks(self):
        """Ejecuta la comparación de rendimiento entre el AVL y la búsqueda secuencial.
        Retorna un diccionario con los resultados (para el informe)."""
        print("\n⏳ Ejecutando Benchmarks (esto puede tardar un poco)...")
        total = len(self.registros)
        codigos = [self.registros[i].codigo for i in range(0, total, total//100)]
        
        # Medir AVL
        t_avl = sum(self.buscar(c)[1] for c in codigos) / len(codigos)
        
        # Medir Búsqueda Secuencial (Línea Base)
        inicio = time.perf_counter()
        for c in codigos:
            for r in self.registros:
                if r.codigo == c: break
        t_sec = (time.perf_counter() - inicio) / len(codigos) * 1000

        # Imprimir resultados
        print(f"\n--- RESULTADOS PARA EL INFORME ---")
        print(f"Búsqueda Exacta (AVL):        {t_avl:.4f} ms")
        print(f"Búsqueda Exacta (Secuencial): {t_sec:.4f} ms")
        print(f"Speedup:                      {t_sec / t_avl:.1f}x más rápido")
        
        return {"avl": t_avl, "secuencial": t_sec, "speedup": t_sec/t_avl}

# ==========================================
# BLOQUE DE EJECUCIÓN
# ==========================================
if __name__ == "__main__":
    # Se instancia la clase. Luego puedes usar 'experimento' en la consola.
    experimento = Benchmark('personas_1000000.csv')
    print("✅ Clase Benchmark cargada. Usa 'experimento.cargar_datos()' en la consola para empezar.")
    
# ==============================================================================
# 💡 GUÍA DE USO EN LA CONSOLA (COPIA Y PEGA ESTOS COMANDOS EN SPYDER)
# ==============================================================================
#
# 1. CARGAR LOS DATOS:
#    experimento.cargar_datos()
#
# 2. BÚSQUEDA EXACTA (Muestra el registro y el tiempo de respuesta):
#    experimento.buscar(100001)
#
# 3. BÚSQUEDA POR PREFIJO (Usa 'yield'. Limitando a 5 resultados con break):
#    contador = 0
#    for r in experimento.buscar_prefijo("Gar"):
#        print(f"-> {r.codigo} | {r.apellidos}")
#        contador += 1
#        if contador == 5: break  # Detiene el bucle tras 5 resultados
#
# 4. BÚSQUEDA POR PREFIJO CON NEXT() (Consumo manual paso a paso):
#    gen = experimento.buscar_prefijo("Gar")
#    r1 = next(gen) # Saca el primero
#    r2 = next(gen) # Saca el segundo
#    print(r1.apellidos, r2.apellidos)
#
#    # Si se acaban los resultados, usa try/except para evitar el error StopIteration:
#    try:
#        r3 = next(gen)
#    except StopIteration:
#        print("No hay más resultados.")
#
# 5. BÚSQUEDA POR RANGO (También usa 'yield', limitado a 10):
#    for r in experimento.buscar_rango(100001, 100050):
#        print(f"-> {r.codigo} | {r.apellidos} | Puntaje: {r.puntaje}")
#        if r.codigo == 100010: break 
#
# 6. TOP K (Muestra el podio de los mejores puntajes):
#    experimento.top_k(5)
#
# 7. VER ORDENADOS (Recorrido in-order del AVL):
#    experimento.ordenados(ascendente=True)
#
# 8. CRUD CON VALIDACIÓN:
#    experimento.insertar(999999, "Ana", "Torres", 25, "Lima", 1000)
#    experimento.actualizar(999999, "Torres Vega", 950)
#    experimento.eliminar(999999)
#
# 9. VER ESTADÍSTICAS (RF10):
#    experimento.estadisticas()
#
# 10. CORRER BENCHMARKS (Genera los números para el informe):
#    experimento.correr_benchmarks()
#
# ==============================================================================