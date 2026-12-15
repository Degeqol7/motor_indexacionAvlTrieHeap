class Registro:
    """Representa una persona del dataset.
    Usa __slots__ para ahorrar memoria con 1,000,000 de instancias."""
    __slots__ = ("codigo", "nombres", "apellidos", "edad", "ciudad", "puntaje")

    def __init__(self, codigo, nombres, apellidos, edad, ciudad, puntaje):
        self.codigo    = int(codigo)
        self.nombres   = nombres
        self.apellidos = apellidos
        self.edad      = int(edad)
        self.ciudad    = ciudad
        self.puntaje   = int(puntaje)

    def __repr__(self):
        return (f"Registro({self.codigo}, {self.nombres} {self.apellidos}, "
                f"edad={self.edad}, ciudad={self.ciudad}, puntaje={self.puntaje})")

    def como_fila(self):
        """Devuelve una lista para renderizar en tablas HTML."""
        return [self.codigo, self.nombres, self.apellidos,
                self.edad, self.ciudad, self.puntaje]

    def como_dict_para_plantilla(self):
        """Devuelve un dict SOLO para renderizar en Jinja2.
        No se usa para índices ni para búsquedas."""
        return {
            "codigo":    self.codigo,
            "nombres":   self.nombres,
            "apellidos": self.apellidos,
            "edad":      self.edad,
            "ciudad":    self.ciudad,
            "puntaje":   self.puntaje,
        }