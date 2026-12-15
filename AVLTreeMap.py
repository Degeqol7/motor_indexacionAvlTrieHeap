# AVLTreeMap

from TreeMap import TreeMap

class AVLTreeMap(TreeMap):
  """Implementación de mapa ordenado usando un árbol AVL."""

  #-------------------------- clase anidada _Node --------------------------
  class _Node(TreeMap._Node):
    """Clase Nodo para AVL mantiene el valor de altura para el balanceo.

    Usamos la convención de que un hijo "None" tiene altura 0, por lo tanto una hoja tiene altura 1.
    """
    __slots__ = '_height'         # miembro de datos adicional para almacenar la altura

    def __init__(self, element, parent=None, left=None, right=None):
      super().__init__(element, parent, left, right)
      self._height = 0            # será recalculado durante el balanceo
      
    def left_height(self):
      return self._left._height if self._left is not None else 0

    def right_height(self):
      return self._right._height if self._right is not None else 0

  #------------------------- métodos de utilidad basados en posición -------------------------
  def _recompute_height(self, p):
    p._node._height = 1 + max(p._node.left_height(), p._node.right_height())

  def _isbalanced(self, p):
    return abs(p._node.left_height() - p._node.right_height()) <= 1

  def _tall_child(self, p, favorleft=False): # parámetro controla el desempate
    if p._node.left_height() + (1 if favorleft else 0) > p._node.right_height():
      return self.left(p)
    else:
      return self.right(p)

  def _tall_grandchild(self, p):
    child = self._tall_child(p)
    # si el hijo está a la izquierda, favorece al nieto izquierdo; si no, favorece al nieto derecho
    alignment = (child == self.left(p))
    return self._tall_child(child, alignment)

  def _rebalance(self, p):
    while p is not None:
      old_height = p._node._height                          # trivialmente 0 si es un nodo nuevo
      if not self._isbalanced(p):                           # ¡desbalance detectado!
        # perform trinode restructuring, setting p to resulting root,
        # and recompute new local heights after the restructuring
        p = self._restructure(self._tall_grandchild(p))
        self._recompute_height(self.left(p))                
        self._recompute_height(self.right(p))                           
      self._recompute_height(p)                             # ajustar por cambios recientes
      if p._node._height == old_height:                     # ¿ha cambiado la altura?
        p = None                                            # no se necesitan más cambios
      else:
        p = self.parent(p)                                  # repetir con el padre

  #---------------------------- sobrescribir punto de extensións de balanceo ----------------------------
  def _rebalance_insert(self, p):
    self._rebalance(p)

  def _rebalance_delete(self, p):
    self._rebalance(p)
