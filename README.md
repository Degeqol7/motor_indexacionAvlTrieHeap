[README.md](https://github.com/user-attachments/files/36357413/README.md)
# Motor de Indexación y Búsqueda (AVL + Trie + Min-Heap)

## Estructura del proyecto
- `modelos.py`: Clase `Registro` con `__slots__`.
- `Tree.py`, `BinaryTree.py`, `LinkedBinaryTree.py`, `MapBase.py`, `TreeMap.py`, `AVLTreeMap.py`: Jerarquía de árbol binario de búsqueda autobalanceado (AVL).
- `estructuras/indice_codigo.py`: Adaptador `IndiceCodigo` sobre `AVLTreeMap` con conteo de comparaciones.
- `estructuras/trie.py`: Índice secundario `Trie` (`NodoTrie`) con normalización de tildes/eñes y poda en eliminación.
- `estructuras/heap.py`: Estructura `MonticuloTopK` (Min-Heap de tamaño K) sin usar `heapq` ni `sorted()`.
- `gestor.py`: Coordinador central `GestorDatos` (`RF01`–`RF10`).
- `generador_datos.py`: Generador reproducible (semilla `42`) de `datos_muestra.csv` y `personas_1000000.csv`.
- `app.py` y `templates/index.html`: Interfaz web en Flask.
- `tests/test_estructuras.py` y `validar_integridad.py`: Pruebas unitarias y verificación de consistencia AVL ↔ Trie.
- `experimento/evaluacion_experimental.py` y `experimento/resultados/`: Experimentos E01–E05, CSVs y gráficos.

## Ejecución
1. Instalar dependencias:
   ```bash
   pip install flask matplotlib
   ```
2. Generar datos de prueba y dataset completo:
   ```bash
   python generador_datos.py
   ```
3. Ejecutar pruebas unitarias e integridad:
   ```bash
   python tests/test_estructuras.py
   python validar_integridad.py
   ```
4. Ejecutar evaluación experimental (E01–E05) y generar gráficos:
   ```bash
   python experimento/evaluacion_experimental.py
   ```
5. Iniciar aplicación web:
   ```bash
   python app.py
   ```
