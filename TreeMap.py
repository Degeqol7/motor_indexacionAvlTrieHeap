# binary_search_tree.py

from LinkedBinaryTree import LinkedBinaryTree
from MapBase import MapBase

class TreeMap(LinkedBinaryTree, MapBase):
  """Implementación de mapa ordenado usando un árbol de búsqueda binario."""

  #---------------------------- sobrescribir clase Position ----------------------------
  class Position(LinkedBinaryTree.Position):
    def key(self):
      """Devuelve la clave del par clave-valor del mapa."""
      return self.element()._key

    def value(self):
      """Devuelve el valor del par clave-valor del mapa."""
      return self.element()._value

  #------------------------------- utilidades no públicas -------------------------------
  def _subtree_search(self, p, k):
    """Devuelve la Posición del subárbol de p que tiene la clave k, o el último nodo buscado."""
    if k == p.key():                                   # coincidencia encontrada
      return p
    elif k < p.key():                                  # buscar en subárbol izquierdo
      if self.left(p) is not None:
        return self._subtree_search(self.left(p), k)
    else:                                              # buscar en subárbol derecho
      if self.right(p) is not None:
        return self._subtree_search(self.right(p), k)
    return p                                           # búsqueda no exitosa

  def _subtree_first_position(self, p):
    """Devuelve la Posición del primer elemento en el subárbol con raíz en p."""
    walk = p
    while self.left(walk) is not None:                 # seguir caminando hacia la izquierda
      walk = self.left(walk)
    return walk

  def _subtree_last_position(self, p):
    """Devuelve la Posición del último elemento en el subárbol con raíz en p."""
    walk = p
    while self.right(walk) is not None:                # seguir caminando hacia la derecha
      walk = self.right(walk)
    return walk
  
  #--------------------- métodos públicos que proporcionan soporte "posicional" ---------------------
  def first(self):
    """Devuelve la primera Posición en el árbol (o None si está vacío)."""
    return self._subtree_first_position(self.root()) if len(self) > 0 else None

  def last(self):
    """Devuelve la última Posición en el árbol (o None si está vacío)."""
    return self._subtree_last_position(self.root()) if len(self) > 0 else None

  def before(self, p):
    """Devuelve la Posición justo antes de p en el orden natural.

    Devuelve None si p es la primera posición.
    """
    self._validate(p)                            # heredado de LinkedBinaryTree
    if self.left(p):
      return self._subtree_last_position(self.left(p))
    else:
      # ascender
      walk = p
      above = self.parent(walk)
      while above is not None and walk == self.left(above):
        walk = above
        above = self.parent(walk)
      return above

  def after(self, p):
    """Devuelve la Posición justo después de p en el orden natural.

    Devuelve None si p es la última posición.
    """
    self._validate(p)                            # heredado de LinkedBinaryTree
    if self.right(p):
      return self._subtree_first_position(self.right(p))
    else:
      walk = p
      above = self.parent(walk)
      while above is not None and walk == self.right(above):
        walk = above
        above = self.parent(walk)
      return above

  def find_position(self, k):
    """Devuelve la posición con clave k, o un vecino (o None si está vacío)."""
    if self.is_empty():
      return None
    else:
      p = self._subtree_search(self.root(), k)
      self._rebalance_access(p)                  # punto de extensión para subclases de árbol balanceado
      return p

  def delete(self, p):
    """Eliminar el elemento en la Posición dada."""
    self._validate(p)                            # heredado de LinkedBinaryTree
    if self.left(p) and self.right(p):           # p tiene dos hijos
      replacement = self._subtree_last_position(self.left(p))
      self._replace(p, replacement.element())    # de LinkedBinaryTree
      p = replacement
    # ahora p tiene como máximo un hijo
    parent = self.parent(p)
    self._delete(p)                              # heredado de LinkedBinaryTree
    self._rebalance_delete(parent)               # si se borró la raíz, parent es None
      
  #--------------------- métodos públicos para la interfaz de mapa (estándar) ---------------------
  def __getitem__(self, k):
    """Devuelve el valor asociado con la clave k (lanza KeyError si no se encuentra)."""
    if self.is_empty():
      raise KeyError('Key Error: ' + repr(k))
    else:
      p = self._subtree_search(self.root(), k)
      self._rebalance_access(p)                  # punto de extensión para subclases de árbol balanceado
      if k != p.key():
        raise KeyError('Key Error: ' + repr(k))
      return p.value()

  def __setitem__(self, k, v):
    """Asigna el valor v a la clave k, sobrescribiendo el valor existente si está presente."""
    if self.is_empty():
      leaf = self._add_root(self._Item(k,v))     # de LinkedBinaryTree
    else:
      p = self._subtree_search(self.root(), k)
      if p.key() == k:
        p.element()._value = v                   # reemplaza el valor del elemento existente
        self._rebalance_access(p)                # punto de extensión para subclases de árbol balanceado
        return
      else:
        item = self._Item(k,v)
        if p.key() < k:
          leaf = self._add_right(p, item)        # heredado de LinkedBinaryTree
        else:
          leaf = self._add_left(p, item)         # heredado de LinkedBinaryTree
    self._rebalance_insert(leaf)                 # punto de extensión para subclases de árbol balanceado

  def __delitem__(self, k):
    """Eliminar el elemento asociado con la clave k (lanza KeyError si no se encuentra)."""
    if not self.is_empty():
      p = self._subtree_search(self.root(), k)
      if k == p.key():
        self.delete(p)                           # confiar en la versión posicional
        return                                   # eliminación exitosa completada
      self._rebalance_access(p)                  # punto de extensión para subclases de árbol balanceado
    raise KeyError('Key Error: ' + repr(k))

  def __iter__(self):
    """Genera una iteración de todas las claves en el mapa en orden."""
    p = self.first()
    while p is not None:
      yield p.key()
      p = self.after(p)

  #--------------------- métodos públicos para la interfaz de mapa ordenado ---------------------
  def __reversed__(self):
    """Genera una iteración de todas las claves en el mapa en orden inverso."""
    p = self.last()
    while p is not None:
      yield p.key()
      p = self.before(p)

  def find_min(self):
    """Devuelve el par (clave,valor) con la clave mínima (o None si está vacío)."""
    if self.is_empty():
      return None
    else:
      p = self.first()
      return (p.key(), p.value())

  def find_max(self):
    """Devuelve el par (clave,valor) con la clave máxima (o None si está vacío)."""
    if self.is_empty():
      return None
    else:
      p = self.last()
      return (p.key(), p.value())

  def find_le(self, k):
    """Devuelve el par (clave,valor) con la clave más grande menor o igual a k.

    Devuelve None si no existe tal clave.
    """
    if self.is_empty():
      return None
    else:
      p = self.find_position(k)
      if k < p.key():
        p = self.before(p)
      return (p.key(), p.value()) if p is not None else None

  def find_lt(self, k):
    """Devuelve el par (clave,valor) con la clave más grande estrictamente menor que k.

    Devuelve None si no existe tal clave.
    """
    if self.is_empty():
      return None
    else:
      p = self.find_position(k)
      if not p.key() < k:
        p = self.before(p)
      return (p.key(), p.value()) if p is not None else None

  def find_ge(self, k):
    """Devuelve el par (clave,valor) con la clave más pequeña mayor o igual a k.

    Devuelve None si no existe tal clave.
    """
    if self.is_empty():
      return None
    else:
      p = self.find_position(k)                   # puede no encontrar coincidencia exacta
      if p.key() < k:                             # la clave de p es muy pequeña
        p = self.after(p)
      return (p.key(), p.value()) if p is not None else None

  def find_gt(self, k):
    """Devuelve el par (clave,valor) con la clave más pequeña estrictamente mayor que k.

    Devuelve None si no existe tal clave.
    """
    if self.is_empty():
      return None
    else:
      p = self.find_position(k)
      if not k < p.key():                   
        p = self.after(p)
      return (p.key(), p.value()) if p is not None else None
  
  def find_range(self, start, stop):
    """Itera sobre todos los pares (clave,valor) tales que start <= clave < stop.

    Si start es None, la iteración comienza con la clave mínima del mapa.
    Si stop es None, la iteración continúa hasta la clave máxima del mapa.
    """
    if not self.is_empty():
      if start is None:
        p = self.first()
      else:
        # inicializamos p con lógica similar a find_ge
        p = self.find_position(start)
        if p.key() < start:
          p = self.after(p)
      while p is not None and (stop is None or p.key() < stop):
        yield (p.key(), p.value())
        p = self.after(p)

  #--------------------- punto de extensións utilizados por subclases para balancear un árbol ---------------------
  def _rebalance_insert(self, p):
    """Llamada para indicar que la posición p es recién añadida."""
    pass

  def _rebalance_delete(self, p):
    """Llamada para indicar que un hijo de p ha sido eliminado."""
    pass

  def _rebalance_access(self, p):
    """Llamada para indicar que la posición p fue accedida recientemente."""
    pass

  #--------------------- métodos no públicos para soportar el balanceo del árbol ---------------------

  def _relink(self, parent, child, make_left_child):
    """Reenlaza el nodo padre con el nodo hijo (permitimos que el hijo sea None)."""
    if make_left_child:                           # hacerlo hijo izquierdo
      parent._left = child
    else:                                         # hacerlo hijo derecho
      parent._right = child
    if child is not None:                         # hacer que el hijo apunte al padre
      child._parent = parent

  def _rotate(self, p):
    """Rota la Posición p por encima de su padre.

    Cambia entre estas configuraciones, dependiendo de si p==a o p==b.

          b                  a
         / \\                /  \\
        a  t2             t0   b
       / \\                     / \\
      t0  t1                  t1  t2

    El que llama debe asegurarse de que p no sea la raíz.
    """
    x = p._node
    y = x._parent                                 # asumimos que existe
    z = y._parent                                 # abuelo (posiblemente None)
    if z is None:
      self._root = x                              # x se convierte en la raíz
      x._parent = None
    else:
      self._relink(z, x, y == z._left)            # x se convierte en hijo directo de z
    # ahora rota x e y, incluyendo la transferencia del subárbol medio
    if x == y._left:
      self._relink(y, x._right, True)             # x._right se convierte en hijo izquierdo de y
      self._relink(x, y, False)                   # y se convierte en hijo derecho de x
    else:
      self._relink(y, x._left, False)             # x._left se convierte en hijo derecho de y
      self._relink(x, y, True)                    # y se convierte en hijo izquierdo de x

  def _restructure(self, x):
    """Realiza una reestructuración trínodo entre la Posición x, su padre y su abuelo.

    Devuelve la Posición que se convierte en la raíz del subárbol reestructurado.

    Asume que los nodos están en una de las siguientes configuraciones:

        z=a                 z=c           z=a               z=c  
       /  \                /  \          /  \              /  \  
      t0  y=b             y=b  t3       t0   y=c          y=a  t3 
         /  \            /  \               /  \         /  \     
        t1  x=c         x=a  t2            x=b  t3      t0   x=b    
           /  \        /  \               /  \              /  \    
          t2  t3      t0  t1             t1  t2            t1  t2   

    El subárbol será reestructurado de modo que el nodo con clave b se convierta en su raíz.

              b
            /   \
          a       c
         / \     / \
        t0  t1  t2  t3

    El que llama debe asegurarse de que x tenga un abuelo.
    """
    """Realiza la reestructuración trínodo de la Posición x con su padre/abuelo."""
    y = self.parent(x)
    z = self.parent(y)
    if (x == self.right(y)) == (y == self.right(z)):  # alineaciones coincidentes
      self._rotate(y)                                 # rotación simple (de y)
      return y                                        # y es la nueva raíz del subárbol
    else:                                             # alineaciones opuestas
      self._rotate(x)                                 # rotación doble (de x)
      self._rotate(x)
      return x                                        # x es la nueva raíz del subárbol
