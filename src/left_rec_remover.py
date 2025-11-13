from typing import Dict, List
import copy

class LeftRecursionRemover:
    """
    Implementa eliminación de recursión por la izquierda (algoritmo estándar).
    Soporta recursión directa e indirecta.
    """

    def __init__(self, grammar: Dict[str, List[List[str]]]):
        # grammar: nonterminal -> list of rhs lists
        self.grammar = copy.deepcopy(grammar)
        self.nonterminals = list(self.grammar.keys())

    def remove_left_recursion(self):
        A_list = self.nonterminals
        G = self.grammar
        for i, A in enumerate(A_list):
            # reemplazar producciones A -> A_j gamma donde j < i
            for j in range(i):
                Aj = A_list[j]
                new_rhs = []
                for rhs in G[A]:
                    if len(rhs) > 0 and rhs[0] == Aj:
                        # A -> Aj alpha  => reemplazar por Aj -> beta => A -> beta alpha
                        for beta in G[Aj]:
                            new_rhs.append(beta + rhs[1:])
                    else:
                        new_rhs.append(rhs)
                G[A] = new_rhs
            # eliminar recursión directa en A
            self._eliminate_direct_recursion(A)
        return G

    def _eliminate_direct_recursion(self, A):
        G = self.grammar
        prods = G[A]
        alpha = []  # A -> A alpha
        beta = []   # A -> beta (no A as first)
        for rhs in prods:
            if len(rhs) > 0 and rhs[0] == A:
                # A -> A alpha
                alpha.append(rhs[1:])
            else:
                beta.append(rhs)
        if alpha:
            A_prime = A + "_LR"
            new_beta = []
            for b in beta:
                # A -> b A'
                new_beta.append(b + [A_prime])
            new_alpha = []
            for a in alpha:
                # A' -> a A' | ε
                new_alpha.append(a + [A_prime])
            new_alpha.append(['ε'])
            G[A] = new_beta
            G[A_prime] = new_alpha

    def to_text(self):
        lines = []
        for lhs, rhss in self.grammar.items():
            rhs_strs = [' '.join(rhs) for rhs in rhss]
            lines.append(f"{lhs} -> {' | '.join(rhs_strs)}")
        return '\n'.join(lines)
