#Ejemplo 10-1. Clase base abstracta MapBase

class MapBase:
    """Clase base abstracta para mapas. Define la interfaz mínima.
    NO usa collections.abc ni dict. Las subclases implementan los métodos."""

    class _Item:
        """Componente ligero para almacenar un par clave-valor."""
        __slots__ = '_key', '_value'

        def __init__(self, k, v):
            self._key = k
            self._value = v

        def __eq__(self, other):
            return self._key == other._key

        def __ne__(self, other):
            return not (self == other)

        def __lt__(self, other):
            return self._key < other._key

    # --- interfaz que las subclases DEBEN implementar ---
    def __getitem__(self, k):
        raise NotImplementedError('debe implementarse en la subclase')

    def __setitem__(self, k, v):
        raise NotImplementedError('debe implementarse en la subclase')

    def __delitem__(self, k):
        raise NotImplementedError('debe implementarse en la subclase')

    def __iter__(self):
        raise NotImplementedError('debe implementarse en la subclase')

    def __len__(self):
        raise NotImplementedError('debe implementarse en la subclase')

    # --- métodos concretos construidos SOBRE la interfaz ---
    def __contains__(self, k):
        """Devuelve True si la clave k existe. Usa __getitem__, no dict."""
        try:
            self[k]
            return True
        except KeyError:
            return False

    def get(self, k, default=None):
        try:
            return self[k]
        except KeyError:
            return default

    def keys(self):
        """Genera las claves en orden (usa __iter__ de la subclase)."""
        for k in self:
            yield k

    def values(self):
        """Genera los valores en orden de clave."""
        for k in self:
            yield self[k]

    def items(self):
        """Genera pares (clave, valor) en orden de clave."""
        for k in self:
            yield (k, self[k])