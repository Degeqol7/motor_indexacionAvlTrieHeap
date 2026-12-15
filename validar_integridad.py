# validar_integridad.py
from gestor import GestorDatos


def validar(gestor):
    """Verifica consistencia AVL ↔ Trie. Lanza AssertionError si falla."""
    total_avl = gestor.indice.elementos()

    # 1. Todo código del AVL está en el Trie bajo su apellido
    for codigo in gestor.indice.avl:
        registro = gestor.indice.avl[codigo]
        codigos_en_trie = gestor.trie.buscar_prefijo(registro.apellidos)
        assert codigo in codigos_en_trie, \
            f"El código {codigo} (apellido '{registro.apellidos}') no está en el Trie"

    # 2. Todo código del Trie existe en el AVL
    #    (recorremos los apellidos distintos y sus códigos)
    for apellido, codigos in _todos_los_apellidos(gestor.trie):
        for codigo in codigos:
            assert gestor.indice.buscar(codigo) is not None, \
                f"El código {codigo} del Trie no existe en el AVL"

    # 3. Total coincide
    assert total_avl == gestor.total, \
        f"AVL tiene {total_avl}, gestor dice {gestor.total}"

    print(f"OK: integridad verificada ({total_avl} registros)")


def _todos_los_apellidos(trie):
    """Genera (apellido, codigos) recorriendo el Trie."""
    def rec(nodo, prefijo):
        if nodo.es_fin:
            yield (prefijo, nodo.codigos)
        for c, hijo in nodo.hijos:
            yield from rec(hijo, prefijo + c)
    yield from rec(trie.raiz, "")


if __name__ == "__main__":
    import csv
    from modelos import Registro

    g = GestorDatos()
    with open("datos_muestra.csv", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            g.insertar(Registro(
                fila["Codigo"], fila["Nombres"], fila["Apellidos"],
                fila["Edad"], fila["Ciudad"], fila["Puntaje"]
            ))
    validar(g)

    # Prueba de eliminación
    g.eliminar(100001)
    validar(g)
    print("OK: validación tras eliminación")
