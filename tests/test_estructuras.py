# tests/test_estructuras.py
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from estructuras.trie import Trie, normalizar
from estructuras.heap import MonticuloTopK
from estructuras.indice_codigo import IndiceCodigo


# ---------------- Trie ----------------
def test_trie_vacio():
    t = Trie()
    assert t.buscar_prefijo("Gar") == []
    print("OK trie vacío")

def test_trie_un_apellido():
    t = Trie()
    t.insertar("García", 100)
    assert t.buscar_prefijo("Gar") == [100]
    assert t.buscar_prefijo("García") == [100]
    assert t.buscar_prefijo("Garcia") == [100]     # normalización de tildes
    assert t.buscar_prefijo("G") == [100]
    assert t.buscar_prefijo("X") == []
    print("OK trie un apellido")

def test_trie_prefijo_compartido():
    t = Trie()
    t.insertar("García", 100)
    t.insertar("Garay", 200)
    t.insertar("Garrido", 300)
    t.insertar("Gutiérrez", 400)
    assert sorted(t.buscar_prefijo("Gar")) == [100, 200, 300]
    assert sorted(t.buscar_prefijo("Garc")) == [100]
    assert sorted(t.buscar_prefijo("G")) == [100, 200, 300, 400]
    print("OK trie prefijo compartido")

def test_trie_eliminar_uno_de_varios():
    t = Trie()
    t.insertar("García", 100)
    t.insertar("García", 200)
    t.eliminar("García", 100)
    assert t.buscar_prefijo("García") == [200]
    print("OK trie eliminar uno de varios")

def test_trie_eliminar_ultimo_poda():
    t = Trie()
    t.insertar("García", 100)
    t.insertar("Garay", 200)
    t.eliminar("García", 100)
    # "García" ya no debe existir, pero "Garay" sí
    assert t.buscar_prefijo("García") == []
    assert t.buscar_prefijo("Garay") == [200]
    assert t.buscar_prefijo("Gar") == [200]
    print("OK trie eliminar último con poda")

def test_trie_normalizar():
    assert normalizar("García") == "garcia"
    assert normalizar("GUTIÉRREZ") == "gutierrez"
    assert normalizar("Ñandú") == "nandu"
    print("OK normalización")


# ---------------- Heap ----------------
def test_heap_k0():
    h = MonticuloTopK(0)
    h.ofrecer(100, 1)
    assert h.obtener_top() == []
    print("OK heap K=0")

def test_heap_k1():
    h = MonticuloTopK(1)
    for p, c in [(100, 1), (200, 2), (50, 3)]:
        h.ofrecer(p, c)
    top = h.obtener_top()
    assert len(top) == 1
    assert top[0] == (200, 2)
    print("OK heap K=1")

def test_heap_k_mayor_que_n():
    h = MonticuloTopK(10)
    for p, c in [(100, 1), (200, 2), (50, 3)]:
        h.ofrecer(p, c)
    top = h.obtener_top()
    assert len(top) == 3
    assert top[0][0] == 200
    assert top[1][0] == 100
    assert top[2][0] == 50
    print("OK heap K>n")

def test_heap_empates():
    h = MonticuloTopK(3)
    for p, c in [(100, 1), (100, 2), (100, 3), (100, 4)]:
        h.ofrecer(p, c)
    top = h.obtener_top()
    assert len(top) == 3
    assert all(p == 100 for p, _ in top)
    print("OK heap empates")

def test_heap_orden_descendente():
    h = MonticuloTopK(5)
    for p, c in [(10, 1), (50, 2), (30, 3), (90, 4), (20, 5), (70, 6)]:
        h.ofrecer(p, c)
    top = h.obtener_top()
    assert [p for p, _ in top] == [90, 70, 50, 30, 20]
    print("OK heap orden descendente")


# ---------------- IndiceCodigo ----------------
def test_indice_codigo():
    idx = IndiceCodigo()
    assert idx.insertar(100, "r100") is True
    assert idx.insertar(200, "r200") is True
    assert idx.insertar(100, "dup") is False
    assert idx.buscar(100) == "r100"
    assert idx.buscar(999) is None
    assert idx.buscar_rango(100, 200) == ["r100", "r200"]
    assert idx.in_order() == ["r100", "r200"]
    assert idx.in_order_inverso() == ["r200", "r100"]
    assert idx.eliminar(100) is True
    assert idx.eliminar(100) is False
    assert idx.buscar(100) is None
    print("OK IndiceCodigo")


if __name__ == "__main__":
    test_trie_vacio()
    test_trie_un_apellido()
    test_trie_prefijo_compartido()
    test_trie_eliminar_uno_de_varios()
    test_trie_eliminar_ultimo_poda()
    test_trie_normalizar()
    test_heap_k0()
    test_heap_k1()
    test_heap_k_mayor_que_n()
    test_heap_empates()
    test_heap_orden_descendente()
    test_indice_codigo()
    print("\nTODAS LAS PRUEBAS PASARON")
