from typing import Dict, List, Set

class FirstSets:
    """
    Calcula FIRST sets para una gramática.
    Gramática representada como dict: nonterminal -> list of rhs (list of symbols)
    Se asume que terminals son tokens que no aparecen como claves.
    """

    def __init__(self, grammar):
        self.grammar = grammar
        self.nonterminals = set(grammar.keys())
        self.first = {nt: set() for nt in self.nonterminals}
        self.changed = True

    def compute(self):
        # repite hasta estabilidad
        while True:
            updated = False
            for A in self.nonterminals:
                for rhs in self.grammar[A]:
                    # rhs es lista
                    if len(rhs) == 0 or rhs == ['ε']:
                        if 'ε' not in self.first[A]:
                            self.first[A].add('ε')
                            updated = True
                        continue
                    for symbol in rhs:
                        if symbol in self.nonterminals:
                            before = len(self.first[A])
                            # agregar FIRST(symbol) - {ε}
                            self.first[A].update(x for x in self.first[symbol] if x != 'ε')
                            if 'ε' in self.first[symbol]:
                                # continuar al siguiente simbolo
                                pass
                            else:
                                break
                            after = len(self.first[A])
                            if after > before:
                                updated = True
                        else:
                            # terminal
                            if symbol not in self.first[A]:
                                self.first[A].add(symbol)
                                updated = True
                            break
            if not updated:
                break
        return self.first
