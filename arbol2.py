class Nodo:
    """
    Representa un nodo en un árbol binario.
    """
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

class Arbol:
    """
    Representa una estructura de árbol simple.
    """
    def __init__(self, raiz_valor):
        """
        Inicializa el árbol con un nodo raíz.
        
        Args:
            raiz_valor: El valor para el nodo raíz del árbol.
        """
        self.raiz = Nodo(raiz_valor)

# --- Ejemplo de uso ---

# 1. Crear una instancia del árbol
arbol_ejemplo = Arbol(10)

# 2. Agregar nodos a la estructura del árbol.
#    Accedemos a la raíz y le asignamos hijos.
arbol_ejemplo.raiz.izquierda = Nodo(5)
arbol_ejemplo.raiz.derecha = Nodo(15)

# 3. Agregar más nodos al árbol.
#    El nodo 5 ahora tiene hijos.
arbol_ejemplo.raiz.izquierda.izquierda = Nodo(3)
arbol_ejemplo.raiz.izquierda.derecha = Nodo(7)

# La estructura del árbol ahora se ve así:
#           10
#          /  \
#         5    15
#        / \
#       3   7

# Para verificar la estructura, puedes imprimir los valores:
print(f"Raíz: {arbol_ejemplo.raiz.valor}")
print(f"Hijo izquierdo de la raíz: {arbol_ejemplo.raiz.izquierda.valor}")
print(f"Hijo derecho de la raíz: {arbol_ejemplo.raiz.derecha.valor}")
print(f"Hijo izquierdo de 5: {arbol_ejemplo.raiz.izquierda.izquierda.valor}")
print(f"Hijo derecho de 5: {arbol_ejemplo.raiz.izquierda.derecha.valor}")



class Nodo:
    """
    Representa un nodo en un árbol binario.
    """
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

class Arbol:
    """
    Representa una estructura de árbol simple con recorrido Inorden.
    """
    def __init__(self, raiz_valor):
        """
        Inicializa el árbol con un nodo raíz.
        """
        self.raiz = Nodo(raiz_valor)

    def inorden(self, nodo_actual):
        """
        Recorre el árbol de forma Inorden (recursiva).
        
        Args:
            nodo_actual: El nodo desde el que se inicia el recorrido.
        """
        if nodo_actual is not None:
            # 1. Recorre el subárbol izquierdo
            self.inorden(nodo_actual.izquierda)
            
            # 2. Visita el nodo actual (imprime su valor)
            print(nodo_actual.valor, end=" ")
            
            # 3. Recorre el subárbol derecho
            self.inorden(nodo_actual.derecha)

# --- Ejemplo de uso completo ---

# 1. Crear el árbol y los nodos
arbol_ejemplo = Arbol(10)
arbol_ejemplo.raiz.izquierda = Nodo(5)
arbol_ejemplo.raiz.derecha = Nodo(15)
arbol_ejemplo.raiz.izquierda.izquierda = Nodo(3)
arbol_ejemplo.raiz.izquierda.derecha = Nodo(7)
arbol_ejemplo.raiz.derecha.derecha = Nodo(20)

# La estructura del árbol es:
#           10
#          /  \
#         5    15
#        / \    \
#       3   7    20

print("Recorrido Inorden del árbol:")
arbol_ejemplo.inorden(arbol_ejemplo.raiz)

# Salida esperada: 3 5 7 10 15 20
# Los nodos se imprimen en orden ascendente.




class Nodo:
    """
    Representa un nodo en un árbol binario.
    """
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

class Arbol:
    """
    Representa una estructura de árbol simple con recorrido Preorden.
    """
    def __init__(self, raiz_valor):
        """
        Inicializa el árbol con un nodo raíz.
        """
        self.raiz = Nodo(raiz_valor)

    def preorden(self, nodo_actual):
        """
        Recorre el árbol de forma Preorden (recursiva).
        
        Args:
            nodo_actual: El nodo desde el que se inicia el recorrido.
        """
        if nodo_actual is not None:
            # 1. Visita el nodo actual (imprime su valor)
            print(nodo_actual.valor, end=" ")
            
            # 2. Recorre el subárbol izquierdo
            self.preorden(nodo_actual.izquierda)
            
            # 3. Recorre el subárbol derecho
            self.preorden(nodo_actual.derecha)

# --- Ejemplo de uso completo ---





# 1. Crear el árbol y los nodos
arbol_ejemplo = Arbol(10)
arbol_ejemplo.raiz.izquierda = Nodo(5)
arbol_ejemplo.raiz.derecha = Nodo(15)
arbol_ejemplo.raiz.izquierda.izquierda = Nodo(3)
arbol_ejemplo.raiz.izquierda.derecha = Nodo(7)
arbol_ejemplo.raiz.derecha.derecha = Nodo(20)

# La estructura del árbol es:
#           10
#          /  \
#         5    15
#        / \    \
#       3   7    20

print("Recorrido Preorden del árbol:")
arbol_ejemplo.preorden(arbol_ejemplo.raiz)

# Salida esperada: 10 5 3 7 15 20



class Nodo:
    """
    Representa un nodo en un árbol binario.
    """
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

class Arbol:
    """
    Representa una estructura de árbol simple con recorrido Postorden.
    """
    def __init__(self, raiz_valor):
        """
        Inicializa el árbol con un nodo raíz.
        """
        self.raiz = Nodo(raiz_valor)

    def postorden(self, nodo_actual):
        """
        Recorre el árbol de forma Postorden (recursiva).
        
        Args:
            nodo_actual: El nodo desde el que se inicia el recorrido.
        """
        if nodo_actual is not None:
            # 1. Recorre el subárbol izquierdo
            self.postorden(nodo_actual.izquierda)
            
            # 2. Recorre el subárbol derecho
            self.postorden(nodo_actual.derecha)
            
            # 3. Visita el nodo actual (imprime su valor)
            print(nodo_actual.valor, end=" ")

# --- Ejemplo de uso completo ---

# 1. Crear el árbol y los nodos
arbol_ejemplo = Arbol(10)
arbol_ejemplo.raiz.izquierda = Nodo(5)
arbol_ejemplo.raiz.derecha = Nodo(15)
arbol_ejemplo.raiz.izquierda.izquierda = Nodo(3)
arbol_ejemplo.raiz.izquierda.derecha = Nodo(7)
arbol_ejemplo.raiz.derecha.derecha = Nodo(20)

# La estructura del árbol es:
#           10
#          /  \
#         5    15
#        / \    \
#       3   7    20

print("Recorrido Postorden del árbol:")
arbol_ejemplo.postorden(arbol_ejemplo.raiz)

# Salida esperada: 3 7 5 20 15 10
# La raíz es el último nodo en ser impreso.




class Nodo:
    """
    Representa un nodo en un árbol binario.
    """
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

class Arbol:
    """
    Representa una estructura de árbol simple con recorrido Postorden y funciones de inserción.
    """
    def __init__(self, raiz_valor=None):
        """
        Inicializa el árbol con un nodo raíz opcional.
        """
        self.raiz = Nodo(raiz_valor) if raiz_valor is not None else None

    def postorden(self, nodo_actual):
        """
        Recorre el árbol de forma Postorden (recursiva).
        
        Args:
            nodo_actual: El nodo desde el que se inicia el recorrido.
        """
        if nodo_actual is not None:
            # 1. Recorre el subárbol izquierdo
            self.postorden(nodo_actual.izquierda)
            
            # 2. Recorre el subárbol derecho
            self.postorden(nodo_actual.derecha)
            
            # 3. Visita el nodo actual (imprime su valor)
            print(nodo_actual.valor, end=" ")

    def insertar(self, valor):
        """
        Inserta un nuevo nodo con un valor dado en el árbol.
        """
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insertar(self.raiz, valor)

    def _insertar(self, nodo_actual, valor):
        """
        Función auxiliar recursiva para la inserción.
        """
        if valor < nodo_actual.valor:
            if nodo_actual.izquierda is None:
                nodo_actual.izquierda = Nodo(valor)
            else:
                self._insertar(nodo_actual.izquierda, valor)
        elif valor > nodo_actual.valor:
            if nodo_actual.derecha is None:
                nodo_actual.derecha = Nodo(valor)
            else:
                self._insertar(nodo_actual.derecha, valor)
        else:
            # No se permiten valores duplicados en este ejemplo simple
            pass

# --- Ejemplo de uso completo ---

# 1. Crear el árbol (ahora puede empezar vacío)
arbol_ejemplo = Arbol()

# 2. Insertar valores en el árbol
arbol_ejemplo.insertar(10)
arbol_ejemplo.insertar(5)
arbol_ejemplo.insertar(15)
arbol_ejemplo.insertar(3)
arbol_ejemplo.insertar(7)
arbol_ejemplo.insertar(20)

# La estructura del árbol resultante es:
#           10
#          /  \
#         5    15
#        / \    \
#       3   7    20

print("Recorrido Postorden del árbol después de la inserción:")
arbol_ejemplo.postorden(arbol_ejemplo.raiz)

# Salida esperada: 3 7 5 20 15 10
# La raíz es el último nodo en ser impreso.





class Nodo:
    """
    Representa un nodo en un árbol binario.
    """
    def __init__(self, valor):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

class Arbol:
    """
    Representa una estructura de árbol simple con recorrido Postorden y funciones de inserción y búsqueda.
    """
    def __init__(self, raiz_valor=None):
        """
        Inicializa el árbol con un nodo raíz opcional.
        """
        self.raiz = Nodo(raiz_valor) if raiz_valor is not None else None

    def postorden(self, nodo_actual):
        """
        Recorre el árbol de forma Postorden (recursiva).
        
        Args:
            nodo_actual: El nodo desde el que se inicia el recorrido.
        """
        if nodo_actual is not None:
            # 1. Recorre el subárbol izquierdo
            self.postorden(nodo_actual.izquierda)
            
            # 2. Recorre el subárbol derecho
            self.postorden(nodo_actual.derecha)
            
            # 3. Visita el nodo actual (imprime su valor)
            print(nodo_actual.valor, end=" ")

    def insertar(self, valor):
        """
        Inserta un nuevo nodo con un valor dado en el árbol.
        """
        if self.raiz is None:
            self.raiz = Nodo(valor)
        else:
            self._insertar(self.raiz, valor)

    def _insertar(self, nodo_actual, valor):
        """
        Función auxiliar recursiva para la inserción.
        """
        if valor < nodo_actual.valor:
            if nodo_actual.izquierda is None:
                nodo_actual.izquierda = Nodo(valor)
            else:
                self._insertar(nodo_actual.izquierda, valor)
        elif valor > nodo_actual.valor:
            if nodo_actual.derecha is None:
                nodo_actual.derecha = Nodo(valor)
            else:
                self._insertar(nodo_actual.derecha, valor)
        else:
            # No se permiten valores duplicados en este ejemplo simple
            pass

    def buscar(self, valor):
        """
        Busca un valor específico en el árbol.
        
        Args:
            valor: El valor a buscar.
            
        Returns:
            El nodo si el valor es encontrado, de lo contrario, None.
        """
        return self._buscar(self.raiz, valor)

    def _buscar(self, nodo_actual, valor):
        """
        Función auxiliar recursiva para la búsqueda.
        """
        # Caso base: el nodo es None o hemos encontrado el valor
        if nodo_actual is None or nodo_actual.valor == valor:
            return nodo_actual
        
        # Si el valor es menor, busca en el subárbol izquierdo
        if valor < nodo_actual.valor:
            return self._buscar(nodo_actual.izquierda, valor)
        # Si el valor es mayor, busca en el subárbol derecho
        else:
            return self._buscar(nodo_actual.derecha, valor)

# --- Ejemplo de uso completo ---

# 1. Crear el árbol (ahora puede empezar vacío)
arbol_ejemplo = Arbol()

# 2. Insertar valores en el árbol
arbol_ejemplo.insertar(10)
arbol_ejemplo.insertar(5)
arbol_ejemplo.insertar(15)
arbol_ejemplo.insertar(3)
arbol_ejemplo.insertar(7)
arbol_ejemplo.insertar(20)

# La estructura del árbol resultante es:
#           10
#          /  \
#         5    15
#        / \    \
#       3   7    20

print("Recorrido Postorden del árbol después de la inserción:")
arbol_ejemplo.postorden(arbol_ejemplo.raiz)
print("\n" + "-"*30)

# 3. Buscar valores en el árbol
valor_a_buscar = 7
nodo_encontrado = arbol_ejemplo.buscar(valor_a_buscar)

if nodo_encontrado:
    print(f"Valor '{valor_a_buscar}' encontrado en el árbol.")
else:
    print(f"Valor '{valor_a_buscar}' no encontrado en el árbol.")

print("-" * 30)

valor_a_buscar = 99
nodo_encontrado = arbol_ejemplo.buscar(valor_a_buscar)

if nodo_encontrado:
    print(f"Valor '{valor_a_buscar}' encontrado en el árbol.")
else:
    print(f"Valor '{valor_a_buscar}' no encontrado en el árbol.")