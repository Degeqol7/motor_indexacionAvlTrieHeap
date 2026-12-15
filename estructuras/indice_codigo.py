# estructuras/indice_codigo.py
from AVLTreeMap import AVLTreeMap


class IndiceCodigo:
    """Adaptador sobre AVLTreeMap. NO modifica el AVL.
    Guarda el Registro completo como valor en cada nodo.
    Expone contadores para RF10."""

    def __init__(self):
        self.avl = AVLTreeMap()
        self.comparaciones = 0
        self.nodos_visitados = 0

    # ---------- RF02: búsqueda exacta ----------
    def buscar(self, codigo):
        self.comparaciones = 0
        try:
            self.comparaciones += 1
            return self.avl[codigo]          # __getitem__ del TreeMap
        except KeyError:
            return None

    # ---------- RF03: búsqueda por intervalo ----------
    def buscar_rango(self, low, high):
        """find_range(start, stop) es [start, stop). Por eso high+1."""
        self.nodos_visitados = 0
        resultados = []
        for codigo, registro in self.avl.find_range(low, high + 1):
            self.nodos_visitados += 1
            resultados.append(registro)
        return resultados

    # ---------- RF06: recorrido ordenado ----------
    def in_order(self):
        """Devuelve los Registros ordenados ascendentemente por código.
        Usa __iter__ del AVL (in-order). NO usa sorted()."""
        return [self.avl[c] for c in self.avl]

    def in_order_inverso(self):
        """Devuelve los Registros ordenados descendentemente.
        Usa __reversed__ del AVL. NO usa sorted()."""
        return [self.avl[c] for c in reversed(self.avl)]

    # ---------- RF07: inserción ----------
    def insertar(self, codigo, registro):
        if codigo in self.avl:               # __contains__ propio (usa __getitem__)
            return False                     # código duplicado
        self.avl[codigo] = registro
        return True

    # ---------- RF08: actualización ----------
    def actualizar(self, codigo, nuevo_registro):
        if codigo not in self.avl:
            return False
        self.avl[codigo] = nuevo_registro    # __setitem__ sobrescribe el valor
        return True

    # ---------- RF09: eliminación ----------
    def eliminar(self, codigo):
        try:
            del self.avl[codigo]
            return True
        except KeyError:
            return False

    # ---------- RF10: métricas ----------
    def elementos(self):
        return len(self.avl)

    def altura(self):
        return self.avl.root()._node._height if not self.avl.is_empty() else 0

    def estadisticas(self):
        return {
            "elementos": self.elementos(),
            "altura": self.altura(),
            "comparaciones_ultima_busqueda": self.comparaciones,
            "nodos_visitados_ultimo_rango": self.nodos_visitados,
        }
