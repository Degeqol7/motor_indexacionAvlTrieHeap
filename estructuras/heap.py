# estructuras/heap.py

class MonticuloTopK:
    """Min-heap de tamaño K. Se reconstruye bajo demanda recorriendo el AVL.
    Complejidad: O(n log K) por consulta. Memoria: O(K).
    Cumple RF05: NO ordena la totalidad de los registros."""

    def __init__(self, k):
        self.k = max(0, int(k))
        self.datos = []          # lista de tuplas (puntaje, codigo)
        self.comparaciones = 0
        self.inserciones = 0
        self.reemplazos = 0

    # ---------- operaciones internas del heap ----------
    def _subir(self, i):
        while i > 0:
            padre = (i - 1) // 2
            self.comparaciones += 1
            if self.datos[i][0] < self.datos[padre][0]:
                self.datos[i], self.datos[padre] = self.datos[padre], self.datos[i]
                i = padre
            else:
                break

    def _bajar(self, i):
        n = len(self.datos)
        while True:
            izq, der, menor = 2*i+1, 2*i+2, i
            if izq < n:
                self.comparaciones += 1
                if self.datos[izq][0] < self.datos[menor][0]:
                    menor = izq
            if der < n:
                self.comparaciones += 1
                if self.datos[der][0] < self.datos[menor][0]:
                    menor = der
            if menor == i:
                break
            self.datos[i], self.datos[menor] = self.datos[menor], self.datos[i]
            i = menor

    # ---------- RF05: ofrecer un registro al heap ----------
    def ofrecer(self, puntaje, codigo):
        """Si hay lugar, inserta. Si no, reemplaza la raíz si puntaje > raíz."""
        if self.k == 0:
            return
        if len(self.datos) < self.k:
            self.datos.append((puntaje, codigo))
            self._subir(len(self.datos) - 1)
            self.inserciones += 1
        elif puntaje > self.datos[0][0]:
            self.datos[0] = (puntaje, codigo)
            self._bajar(0)
            self.reemplazos += 1

    # ---------- RF05: extraer los K en orden descendente SIN sorted() ----------
    def obtener_top(self):
        """Extrae todos los elementos del heap en orden descendente.
        Usa una copia y extracción manual (sin sorted, sin heapq)."""
        copia = list(self.datos)      # copia de la lista de tuplas
        resultado = []
        while copia:
            # el mínimo está en la raíz
            resultado.append(copia[0])
            ultimo = copia.pop()
            if copia:
                copia[0] = ultimo
                # reajustar la copia como min-heap
                i = 0
                n = len(copia)
                while True:
                    izq, der, menor = 2*i+1, 2*i+2, i
                    if izq < n and copia[izq][0] < copia[menor][0]:
                        menor = izq
                    if der < n and copia[der][0] < copia[menor][0]:
                        menor = der
                    if menor == i:
                        break
                    copia[i], copia[menor] = copia[menor], copia[i]
                    i = menor
        # resultado viene ascendente (extraemos mínimos); lo invertimos a mano
        resultado.reverse()
        return resultado

    # ---------- RF10: métricas ----------
    def estadisticas(self):
        return {
            "k": self.k,
            "elementos_en_heap": len(self.datos),
            "comparaciones": self.comparaciones,
            "inserciones": self.inserciones,
            "reemplazos": self.reemplazos,
        }
