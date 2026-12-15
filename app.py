from flask import Flask, render_template, request
import csv
import time
from gestor import GestorDatos
from modelos import Registro

app = Flask(__name__)

# ==========================================
# CARGA INICIAL DE DATOS (RF01)
# ==========================================
print("Cargando el millón de datos en memoria... (espera un momento)")
g = GestorDatos()
with open('personas_1000000.csv', encoding='utf-8') as f:
    for fila in csv.DictReader(f):
        g.insertar(Registro(fila['Codigo'], fila['Nombres'], fila['Apellidos'], 
                            fila['Edad'], fila['Ciudad'], fila['Puntaje']))
print(f"¡Servidor listo con {g.total} registros!")

# ==========================================
# FUNCIÓN DE VALIDACIÓN (Para no romper el sistema)
# ==========================================
def validar_datos_web(codigo, nombres, apellidos, edad, ciudad, puntaje):
    """Revisa que los datos del formulario web cumplan con los tipos y rangos exigidos."""
    try:
        cod = int(codigo)
        ed = int(edad)
        pun = int(puntaje)
    except ValueError:
        return False, "Error de Tipo: El Código, Edad y Puntaje deben ser números enteros."

    if not str(nombres).strip() or not str(apellidos).strip() or not str(ciudad).strip():
        return False, "Error: Los Nombres, Apellidos y Ciudad no pueden estar vacíos."
    
    if ed < 0 or ed > 120:
        return False, f"Error de Rango: La edad ({ed}) debe estar entre 0 y 120 años."
        
    if pun < 0 or pun > 1000:
        return False, f"Error de Rango: El puntaje ({pun}) debe estar entre 0 y 1000."
        
    return True, ""

# ==========================================
# RUTA PRINCIPAL (Maneja todos los formularios)
# ==========================================
@app.route('/', methods=['GET', 'POST'])
def index():
    # Variables que se enviarán al HTML
    resultado_codigo = None
    resultados_prefijo = []
    resultados_top = []
    resultados_rango = []
    resultados_orden = []
    
    accion = None
    tiempo_ms = 0
    comparaciones = 0
    mensaje_crud = (False, "")
    
    if request.method == 'POST':
        accion = request.form.get('accion')
        
        # ----------------------------------------
        # RF02: BÚSQUEDA EXACTA (AVL)
        # ----------------------------------------
        if accion == 'buscar_codigo':
            try:
                codigo = int(request.form['codigo'])
                inicio = time.perf_counter()
                resultado_codigo = g.buscar_codigo(codigo)
                fin = time.perf_counter()
                tiempo_ms = (fin - inicio) * 1000
                comparaciones = g.indice.comparaciones
            except ValueError:
                resultado_codigo = None
                mensaje_crud = (False, "Error: El código debe ser un número entero.")
            
        # ----------------------------------------
        # RF03: BÚSQUEDA POR RANGO (AVL)
        # ----------------------------------------
        elif accion == 'buscar_rango':
            try:
                inicio = int(request.form['inicio'])
                fin_rango = int(request.form['fin'])
                inicio_t = time.perf_counter()
                resultados_rango = g.buscar_intervalo(inicio, fin_rango)
                fin_t = time.perf_counter()
                tiempo_ms = (fin_t - inicio_t) * 1000
            except ValueError:
                mensaje_crud = (False, "Error: El rango debe contener números enteros.")
            
        # ----------------------------------------
        # RF04: BÚSQUEDA POR PREFIJO (TRIE)
        # ----------------------------------------
        elif accion == 'buscar_prefijo':
            prefijo = request.form['prefijo']
            inicio = time.perf_counter()
            resultados_prefijo = g.buscar_prefijo(prefijo)
            fin = time.perf_counter()
            tiempo_ms = (fin - inicio) * 1000
            
        # ----------------------------------------
        # RF05: TOP K (HEAP)
        # ----------------------------------------
        elif accion == 'buscar_top':
            try:
                k = int(request.form['k'])
                if k <= 0:
                    raise ValueError("K debe ser mayor a 0")
                inicio = time.perf_counter()
                resultados_top = g.top_k(k)
                fin = time.perf_counter()
                tiempo_ms = (fin - inicio) * 1000
            except ValueError:
                mensaje_crud = (False, "Error: K debe ser un número entero mayor a 0.")
            
        # ----------------------------------------
        # RF06: ORDENAR REGISTROS (AVL)
        # ----------------------------------------
        elif accion == 'ordenar':
            sentido = request.form['sentido']
            resultados_orden = g.ordenados(ascendente=(sentido == 'asc'))[:10]

        # ----------------------------------------
        # RF07: INSERTAR (CON VALIDACIÓN)
        # ----------------------------------------
        elif accion == 'insertar':
            es_valido, error = validar_datos_web(
                request.form['codigo'], request.form['nombres'], request.form['apellidos'],
                request.form['edad'], request.form['ciudad'], request.form['puntaje']
            )
            if not es_valido:
                mensaje_crud = (False, f"❌ {error}")
            else:
                nuevo = Registro(
                    int(request.form['codigo']), request.form['nombres'], request.form['apellidos'],
                    int(request.form['edad']), request.form['ciudad'], int(request.form['puntaje'])
                )
                exito = g.insertar(nuevo)
                if exito:
                    mensaje_crud = (True, f"✅ Registro {nuevo.codigo} insertado correctamente.")
                else:
                    mensaje_crud = (False, f"❌ Error: El código {nuevo.codigo} ya existe.")
                
        # ----------------------------------------
        # RF08: ACTUALIZAR (CON VALIDACIÓN)
        # ----------------------------------------
        elif accion == 'actualizar':
            try:
                codigo = int(request.form['codigo'])
                actual = g.buscar_codigo(codigo)
                if actual:
                    es_valido, error = validar_datos_web(
                        codigo, actual.nombres, request.form['nuevos_apellidos'],
                        actual.edad, actual.ciudad, request.form['nuevo_puntaje']
                    )
                    if not es_valido:
                        mensaje_crud = (False, f"❌ {error}")
                    else:
                        actualizado = Registro(
                            codigo, actual.nombres, request.form['nuevos_apellidos'],
                            actual.edad, actual.ciudad, int(request.form['nuevo_puntaje'])
                        )
                        g.actualizar(codigo, actualizado)
                        mensaje_crud = (True, f"✅ Registro {codigo} actualizado.")
                else:
                    mensaje_crud = (False, f"❌ Error: El código {codigo} no existe.")
            except ValueError:
                mensaje_crud = (False, "❌ Error: El código debe ser un número entero.")
                
        # ----------------------------------------
        # RF09: ELIMINAR
        # ----------------------------------------
        elif accion == 'eliminar':
            try:
                codigo = int(request.form['codigo'])
                exito = g.eliminar(codigo)
                if exito:
                    mensaje_crud = (True, f"✅ Registro {codigo} eliminado.")
                else:
                    mensaje_crud = (False, f"❌ Error: El código {codigo} no existe.")
            except ValueError:
                mensaje_crud = (False, "❌ Error: El código debe ser un número entero.")

    # ==========================================
    # RF10: ESTADÍSTICAS (Se envían al HTML)
    # ==========================================
    stats = {
        'apellidos': g.trie.total_apellidos,
        'altura': g.indice.altura() if hasattr(g.indice, 'altura') else 0,
        'comparaciones': g.indice.comparaciones
    }

    # Se renderiza el HTML enviando todos los resultados y métricas
    return render_template('index.html', 
                           resultado_codigo=resultado_codigo,
                           resultados_prefijo=resultados_prefijo,
                           resultados_top=resultados_top,
                           resultados_rango=resultados_rango,
                           resultados_orden=resultados_orden,
                           total=g.total,
                           accion=accion,
                           tiempo_ms=tiempo_ms,
                           comparaciones=comparaciones,
                           mensaje_crud=mensaje_crud,
                           stats=stats)

# ==========================================
# INICIO DEL SERVIDOR
# ==========================================
if __name__ == '__main__':
    # Se ejecuta en el puerto 5000
    app.run(port=5000)