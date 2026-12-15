# estructuras/trie.py

# Tabla manual de normalización (sin unicodedata, para ser purista)
_ACENTOS = {
    'á':'a','é':'e','í':'i','ó':'o','ú':'u','ü':'u','ñ':'n',
    'Á':'a','É':'e','Í':'i','Ó':'o','Ú':'u','Ü':'u','Ñ':'n',
}

def normalizar(texto):
    """Minúsculas y sin tildes. 'García' → 'garcia'."""
    resultado = []
    for c in texto.lower():
        resultado.append(_ACENTOS.get(c, c))
    return ''.join(resultado)


class NodoTrie:
    __slots__ = ("hijos", "es_fin", "codigos")

    def __init__(self):
        self.hijos   = []      # lista de (caracter, NodoTrie) — NO dict
        self.es_fin  = False
        self.codigos = []      # códigos de personas con ese apellido exacto

    def obtener_hijo(self, c):
        for caracter, nodo in self.hijos:
            if caracter == c:
                return nodo
        return None

    def agregar_hijo(self, c):
        nodo = NodoTrie()
        self.hijos.append((c, nodo))
        return nodo

    def quitar_hijo(self, c):
        self.hijos = [(ch, n) for ch, n in self.hijos if ch != c]


class Trie:
    def __init__(self):
        self.raiz = NodoTrie()
        self.ultima_navegacion = 0
        self.ultimo_dfs = 0
        self.total_apellidos = 0     # apellidos distintos

    # ---------- RF04: inserción ----------
    def insertar(self, apellido, codigo):
        actual = self.raiz
        for c in normalizar(apellido):
            hijo = actual.obtener_hijo(c)
            if hijo is None:
                hijo = actual.agregar_hijo(c)
            actual = hijo
        if not actual.es_fin:
            actual.es_fin = True
            self.total_apellidos += 1
        actual.codigos.append(codigo)

    # ---------- RF04: búsqueda por prefijo ----------
    def buscar_prefijo(self, prefijo):
        self.ultima_navegacion = 0
        self.ultimo_dfs = 0
        actual = self.raiz
        for c in normalizar(prefijo):
            actual = actual.obtener_hijo(c)
            self.ultima_navegacion += 1
            if actual is None:
                return []
        resultados = []
        self._dfs(actual, resultados)
        return resultados

    def _dfs(self, nodo, acc):
        self.ultimo_dfs += 1
        if nodo.es_fin:
            acc.extend(nodo.codigos)
        for _, hijo in nodo.hijos:
            self._dfs(hijo, acc)

    # ---------- RF08/RF09: eliminación con poda ----------
    def eliminar(self, apellido, codigo):
        camino = []                    # lista de (padre, caracter)
        actual = self.raiz
        for c in normalizar(apellido):
            padre = actual
            actual = actual.obtener_hijo(c)
            if actual is None:
                return False
            camino.append((padre, c))
        if codigo in actual.codigos:
            actual.codigos.remove(codigo)
        if not actual.codigos:
            actual.es_fin = False
            self.total_apellidos -= 1
        # podar nodos huérfanos desde el final
        for padre, c in reversed(camino):
            hijo = padre.obtener_hijo(c)
            if hijo is not None and not hijo.hijos and not hijo.codigos and not hijo.es_fin:
                padre.quitar_hijo(c)
            else:
                break
        return True

    # ---------- RF10: métricas ----------
    def estadisticas(self):
        return {
            "apellidos_distintos": self.total_apellidos,
            "navegacion_ultimo_prefijo": self.ultima_navegacion,
            "nodos_dfs_ultimo_prefijo": self.ultimo_dfs,
        }