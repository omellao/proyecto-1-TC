from typing import List, Tuple, Dict

class GrammarBuilder:
    """
    Construye una gramática inicial (no necesariamente libre de recursión por la izquierda)
    a partir de producciones tokenizadas.
    """

    def __init__(self, productions: List[Tuple[str,str]]):
        # productions: list of (lhs, rhs_string)
        self.productions = productions
        self.grammar = {}  # lhs -> list of rhs lists

    def build(self):
        for lhs, rhs in self.productions:
            rhs_tokens = rhs.split()
            self.grammar.setdefault(lhs, []).append(rhs_tokens)
        # agregar produccion inicial si no existe
        if 'S' not in self.grammar:
            # S -> stmt_list
            self.grammar['S'] = [['stmt_list']]
            if 'stmt_list' not in self.grammar:
                # stmt_list -> stmt stmt_list | epsilon
                self.grammar['stmt_list'] = [['stmt', 'stmt_list'], ['ε']]
        return self.grammar

    def to_text(self) -> str:
        lines = []
        for lhs, rhss in self.grammar.items():
            rhs_strs = [' '.join(rhs) for rhs in rhss]
            lines.append(f"{lhs} -> {' | '.join(rhs_strs)}")
        return '\n'.join(lines)
