# gestor.py
from estructuras.indice_codigo import IndiceCodigo
from estructuras.trie import Trie
from estructuras.heap import MonticuloTopK


class GestorDatos:
    def __init__(self):
        self.indice = IndiceCodigo()
        self.trie   = Trie()
        self.total  = 0

    # ---------- RF07: inserción ----------
    def insertar(self, registro):
        if not self.indice.insertar(registro.codigo, registro):
            return False                     # código duplicado
        self.trie.insertar(registro.apellidos, registro.codigo)
        self.total += 1
        return True

    # ---------- RF08: actualización ----------
    def actualizar(self, codigo, nuevo_registro):
        viejo = self.indice.buscar(codigo)
        if viejo is None:
            return False
        # Si cambia el apellido, actualizamos el Trie
        if viejo.apellidos != nuevo_registro.apellidos:
            self.trie.eliminar(viejo.apellidos, codigo)
            self.trie.insertar(nuevo_registro.apellidos, codigo)
        # El AVL sobrescribe el valor
        self.indice.actualizar(codigo, nuevo_registro)
        return True

    # ---------- RF09: eliminación ----------
    def eliminar(self, codigo):
        viejo = self.indice.buscar(codigo)
        if viejo is None:
            return False
        # ORDEN CRÍTICO: primero Trie (necesitamos el apellido), luego AVL
        self.trie.eliminar(viejo.apellidos, codigo)
        self.indice.eliminar(codigo)
        self.total -= 1
        return True

    # ---------- RF02: búsqueda exacta ----------
    def buscar_codigo(self, codigo):
        return self.indice.buscar(codigo)

    # ---------- RF03: búsqueda por intervalo ----------
    def buscar_intervalo(self, low, high):
        return self.indice.buscar_rango(low, high)

    # ---------- RF04: búsqueda por prefijo ----------
    def buscar_prefijo(self, prefijo):
        codigos = self.trie.buscar_prefijo(prefijo)
        return [self.indice.buscar(c) for c in codigos]

    # ---------- RF05: Top K ----------
    def top_k(self, k):
        monticulo = MonticuloTopK(k)
        for registro in self.indice.in_order():    # recorre el AVL (in-order)
            monticulo.ofrecer(registro.puntaje, registro.codigo)
        return [self.indice.buscar(c) for _, c in monticulo.obtener_top()]

    # ---------- RF06: ordenados ----------
    def ordenados(self, ascendente=True):
        if ascendente:
            return self.indice.in_order()
        return self.indice.in_order_inverso()

    # ---------- RF10: estadísticas ----------
    def estadisticas(self):
        return {
            "total": self.total,
            "indice_codigo": self.indice.estadisticas(),
            "trie": self.trie.estadisticas(),
        }