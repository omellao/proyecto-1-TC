from typing import Dict, List, Set, Tuple
import csv
import json

class LL1TableBuilder:
    """
    Construye una tabla sintáctica LL(1) simple a partir de una gramática
    y de los FIRST sets. No implementa FOLLOW en detalle para todos los casos,
    pero incluye cálculo básico para generar la tabla.
    """

    def __init__(self, grammar, first_sets):
        self.grammar = grammar
        self.first = first_sets
        self.nonterminals = list(grammar.keys())
        self.terminals = self._collect_terminals()
        self.follow = {A: set() for A in self.nonterminals}
        # Por convención, S es inicial si existe
        if 'S' in self.nonterminals:
            self.follow['S'].add('$')

    def _collect_terminals(self):
        terms = set()
        for A, rhss in self.grammar.items():
            for rhs in rhss:
                for s in rhs:
                    if s not in self.grammar and s != 'ε':
                        terms.add(s)
        terms.add('$')
        return sorted(list(terms))

    def compute_follow(self):
        changed = True
        while changed:
            changed = False
            for A in self.nonterminals:
                for rhs in self.grammar[A]:
                    trailer = set(self.follow[A])
                    for i in range(len(rhs)-1, -1, -1):
                        B = rhs[i]
                        if B in self.grammar:
                            before = len(self.follow[B])
                            # add trailer - epsilon
                            self.follow[B].update(x for x in trailer if x != 'ε')
                            if 'ε' in self.first_of_sequence(rhs[i+1:]):
                                trailer.update(x for x in self.first_of_sequence(rhs[i+1:]) if x != 'ε')
                            else:
                                trailer = set(x for x in self.first_of_sequence(rhs[i+1:]) if x != 'ε')
                            if len(self.follow[B]) > before:
                                changed = True
                        else:
                            trailer = set([B])
        return self.follow

    def first_of_sequence(self, seq: List[str]) -> Set[str]:
        result = set()
        if not seq:
            result.add('ε')
            return result
        for symbol in seq:
            if symbol in self.grammar:
                result.update(x for x in self.first[symbol] if x != 'ε')
                if 'ε' in self.first[symbol]:
                    continue
                else:
                    break
            else:
                result.add(symbol)
                break
        else:
            result.add('ε')
        return result

    def build_table(self) -> Dict[Tuple[str,str], List[str]]:
        self.compute_follow()
        table = {}
        for A in self.nonterminals:
            for rhs in self.grammar[A]:
                first_seq = self.first_of_sequence(rhs)
                for terminal in first_seq:
                    if terminal != 'ε':
                        table[(A, terminal)] = rhs
                if 'ε' in first_seq:
                    for b in self.follow[A]:
                        table[(A, b)] = rhs
        return table

    def table_to_csv(self, table, path):
        # Filas: nonterminals, Columnas: terminals
        columns = ['Nonterminal'] + self.terminals
        rows = []
        for A in self.nonterminals:
            row = {t: '' for t in columns}
            row['Nonterminal'] = A
            for t in self.terminals:
                key = (A, t)
                if key in table:
                    row[t] = ' '.join(table[key])
            rows.append(row)
        with open(path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=columns)
            writer.writeheader()
            for r in rows:
                writer.writerow(r)

    def save_follow_sets(self, path):
        """
        Exporta los conjuntos FOLLOW a un archivo JSON.
        """
        follow = self.compute_follow()
        with open(path, 'w', encoding='utf-8') as f:
            json.dump({k: sorted(list(v)) for k, v in follow.items()}, 
                      f, indent=2, ensure_ascii=False)

    def check_ll1_conflicts(self, table) -> Dict:
        """
        Verifica si la gramática es LL(1) detectando conflictos en la tabla.
        Un conflicto ocurre cuando una celda (A, a) tiene múltiples producciones.
        
        Retorna un diccionario con:
        - is_ll1: bool indicando si es LL(1)
        - conflicts: lista de conflictos encontrados
        """
        conflicts = []
        cell_counts = {}
        
        # Contar cuántas producciones hay por celda
        for (A, terminal), production in table.items():
            key = (A, terminal)
            if key not in cell_counts:
                cell_counts[key] = []
            cell_counts[key].append(production)
        
        # Detectar conflictos (más de una producción por celda)
        for (A, terminal), productions in cell_counts.items():
            if len(productions) > 1:
                conflicts.append({
                    'nonterminal': A,
                    'terminal': terminal,
                    'productions': [' '.join(p) for p in productions]
                })
        
        return {
            'is_ll1': len(conflicts) == 0,
            'conflicts': conflicts,
            'message': 'La gramática es LL(1)' if len(conflicts) == 0 
                      else f'Se encontraron {len(conflicts)} conflicto(s)'
        }

    def save_ll1_verification(self, table, path):
        """
        Guarda el resultado de la verificación LL(1) en un archivo JSON.
        """
        result = self.check_ll1_conflicts(table)
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
