import re
from typing import List

JAVA_ARITH_OPS = ['+', '-', '*', '/', '%']

class JavaReader:
    """
    Lee un archivo .java y extrae sentencias con operaciones aritméticas,
    además devuelve una lista de tokens simples para construir gramática.
    """

    def __init__(self, path: str):
        self.path = path
        self.code = ""
        self.expressions = []

    def read(self):
        with open(self.path, 'r', encoding='utf-8') as f:
            self.code = f.read()

    def remove_comments(self, s: str) -> str:
        # elimina /* */ y //...
        s = re.sub(r'/\*.*?\*/', '', s, flags=re.DOTALL)
        s = re.sub(r'//.*', '', s)
        return s

    def extract_arith_expressions(self):
        """
        Busca expresiones aritméticas simples: asignaciones con operaciones
        Ejemplos: a = b + c; int r = x * (y + 2);
        """
        code = self.remove_comments(self.code)
        # buscaremos líneas que contengan operadores aritméticos y ;
        candidates = re.findall(r'[^;\n]*[+\-*/%][^;\n]*;', code)
        cleaned = [c.strip() for c in candidates]
        self.expressions = cleaned
        return self.expressions

    def tokens_from_expressions(self):
        """
        Tokenizador muy simple: reconoce id, number, operators, parentheses, semicolon, types, assignment.
        Devuelve set de terminals y producciones base para gramática inicial.
        """
        terminals = set()
        productions = []

        token_spec = [
            ('NUMBER', r'\d+(\.\d+)?'),
            ('ID', r'[A-Za-z_][A-Za-z0-9_]*'),
            ('OP', r'[\+\-\*/%]'),
            ('ASSIGN', r'='),
            ('LPAREN', r'\('),
            ('RPAREN', r'\)'),
            ('SEMICOLON', r';'),
            ('TYPE', r'\b(int|float|double|long|short|byte)\b'),
            ('WS', r'\s+'),
            ('OTHER', r'.')
        ]
        tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in token_spec)
        for expr in self.expressions:
            tokens = []
            for mo in re.finditer(tok_regex, expr):
                kind = mo.lastgroup
                value = mo.group()
                if kind == 'WS':
                    continue
                if kind == 'OTHER':
                    continue
                tokens.append((kind, value))
                if kind in ('NUMBER','ID','OP','ASSIGN','LPAREN','RPAREN','SEMICOLON','TYPE'):
                    terminals.add(value)
            # build a naive production: stmt -> [tokens...]
            prod_rhs = ' '.join(t for _, t in tokens)
            productions.append(('stmt', prod_rhs))
        return terminals, productions
