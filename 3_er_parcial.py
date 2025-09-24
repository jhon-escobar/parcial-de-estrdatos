def camino_labertinto(matriz, inicio, fin, visitados=None):
    if visitados is None:
        visitados = set()
    x, y = inicio
    filas, columnas = len(matriz), len(matriz[0])
    if (x, y) == fin:
        return [fin]
    if (x < 0 or x >= filas or y < 0 or y >= columnas or
        matriz[x][y] == 1 or (x, y) in visitados):
        return []
    visitados.add((x, y))
    # Movimientos: derecha, abajo, izquierda, arriba
    for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
        nx, ny = x + dx, y + dy
        camino = camino_labertinto(matriz, (nx, ny), fin, visitados)
        if camino:
            return [(x, y)] + camino
    visitados.remove((x, y))
    return []



class Nodo:
    def __init__(self, valor, izquierdo=None, derecho=None):
        self.valor = valor
        self.izquierdo = izquierdo
        self.derecho = derecho

class ArbolExpresion:
    def __init__(self, expresion):
        self.expresion = expresion
        self.raiz = self.construir_arbol(self.expresion)

    def construir_arbol(self, expresion):
        tokens = self.tokenizar(expresion)
        return self._construir(tokens)

    def tokenizar(self, expresion):
        tokens = []
        num = ''
        for c in expresion:
            if c.isdigit() or c == '.':
                num += c
            else:
                if num:
                    tokens.append(num)
                    num = ''
                if c in '+-*/()':
                    tokens.append(c)
        if num:
            tokens.append(num)
        return tokens

    def _construir(self, tokens):
        def prioridad(op):
            if op in ('+', '-'):
                return 1
            if op in ('*', '/'):
                return 2
            return 0

        valores = []
        operadores = []

        def aplicar_operador():
            op = operadores.pop()
            derecho = valores.pop()
            izquierdo = valores.pop()
            valores.append(Nodo(op, izquierdo, derecho))

        i = 0
        while i < len(tokens):
            token = tokens[i]
            if token.isdigit() or '.' in token:
                valores.append(Nodo(float(token) if '.' in token else int(token)))
            elif token == '(':
                operadores.append(token)
            elif token == ')':
                while operadores and operadores[-1] != '(':
                    aplicar_operador()
                operadores.pop()  # Quitar '('
            elif token in '+-*/':
                while (operadores and operadores[-1] != '(' and
                       prioridad(operadores[-1]) >= prioridad(token)):
                    aplicar_operador()
                operadores.append(token)
            i += 1

        while operadores:
            aplicar_operador()

        return valores[0]

    def evaluar(self):
        def eval_rec(nodo):
            if nodo.izquierdo is None and nodo.derecho is None:
                return nodo.valor
            izq = eval_rec(nodo.izquierdo)
            der = eval_rec(nodo.derecho)
            if nodo.valor == '+':
                return izq + der
            elif nodo.valor == '-':
                return izq - der
            elif nodo.valor == '*':
                return izq * der
            elif nodo.valor == '/':
                return izq / der
        return eval_rec(self.raiz)

    def mostrar_prefija(self):
        def prefija(nodo):
            if nodo is None:
                return ''
            if nodo.izquierdo is None and nodo.derecho is None:
                return str(nodo.valor)
            return f"{nodo.valor} {prefija(nodo.izquierdo)} {prefija(nodo.derecho)}"
        return prefija(self.raiz).strip()
