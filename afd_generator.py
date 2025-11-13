from typing import Dict, List, Set, Tuple
import json

class AFDGenerator:
    """
    Genera una representación de AFD basada en la tabla de parsing LL(1).
    La tabla LL(1) puede interpretarse como un autómata de pila determinista,
    donde cada estado representa una configuración del parser.
    """
    
    def __init__(self, grammar, parse_table, first_sets, follow_sets):
        self.grammar = grammar
        self.parse_table = parse_table
        self.first = first_sets
        self.follow = follow_sets
        self.nonterminals = list(grammar.keys())
        self.terminals = self._collect_terminals()
        
    def _collect_terminals(self):
        terms = set()
        for A, rhss in self.grammar.items():
            for rhs in rhss:
                for s in rhs:
                    if s not in self.grammar and s != 'ε':
                        terms.add(s)
        return sorted(list(terms))
    
    def generate_afd_representation(self) -> Dict:
        """
        Genera una representación del AFD basado en la tabla LL(1).
        
        El AFD representa el comportamiento del parser:
        - Estados: Configuraciones del parser (símbolo actual + pila)
        - Transiciones: Basadas en la tabla de parsing
        - Estado inicial: Símbolo inicial de la gramática
        - Estados finales: Cuando se acepta la entrada
        """
        afd = {
            'descripcion': 'AFD generado desde tabla de parsing LL(1)',
            'tipo': 'Autómata Finito Determinista (Simplificado)',
            'estados': [],
            'transiciones': [],
            'estado_inicial': 'S',  # Símbolo inicial
            'estados_finales': ['ACCEPT'],
            'alfabeto_entrada': self.terminals,
            'simbolos_pila': self.nonterminals + self.terminals + ['$', 'ε']
        }
        
        # Generar estados basados en no-terminales
        for nt in self.nonterminals:
            afd['estados'].append({
                'nombre': nt,
                'tipo': 'no_terminal',
                'producciones': [' '.join(rhs) for rhs in self.grammar[nt]]
            })
        
        # Estado de aceptación
        afd['estados'].append({
            'nombre': 'ACCEPT',
            'tipo': 'final',
            'descripcion': 'Estado de aceptación'
        })
        
        # Generar transiciones basadas en la tabla de parsing
        for (nonterminal, terminal), production in self.parse_table.items():
            transition = {
                'desde': nonterminal,
                'simbolo_entrada': terminal,
                'produccion': ' '.join(production),
                'accion': f"Aplicar {nonterminal} → {' '.join(production)}"
            }
            afd['transiciones'].append(transition)
        
        # Información adicional del autómata
        afd['informacion'] = {
            'total_estados': len(afd['estados']),
            'total_transiciones': len(afd['transiciones']),
            'es_determinista': True,
            'descripcion_funcionamiento': [
                '1. Comienza en el estado inicial (S)',
                '2. Lee el símbolo de entrada',
                '3. Consulta la tabla de parsing M[A,a]',
                '4. Aplica la producción correspondiente',
                '5. Continúa hasta aceptar o rechazar'
            ]
        }
        
        return afd
    
    def generate_state_diagram_info(self) -> Dict:
        """
        Genera información para crear un diagrama de estados del AFD.
        """
        diagram = {
            'nodos': [],
            'aristas': []
        }
        
        # Crear nodos para cada no-terminal
        for nt in self.nonterminals:
            diagram['nodos'].append({
                'id': nt,
                'etiqueta': nt,
                'tipo': 'no_terminal',
                'first': sorted(list(self.first.get(nt, set()))),
                'follow': sorted(list(self.follow.get(nt, set())))
            })
        
        # Nodo de aceptación
        diagram['nodos'].append({
            'id': 'ACCEPT',
            'etiqueta': 'ACCEPT',
            'tipo': 'final'
        })
        
        # Crear aristas basadas en las transiciones
        for (nt, term), prod in self.parse_table.items():
            diagram['aristas'].append({
                'origen': nt,
                'destino': prod[0] if prod and prod[0] != 'ε' else 'ACCEPT',
                'etiqueta': f"{term} / {' '.join(prod)}",
                'simbolo': term
            })
        
        return diagram
    
    def save_afd(self, path: str):
        """
        Guarda la representación del AFD en un archivo JSON.
        """
        afd = self.generate_afd_representation()
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(afd, f, indent=2, ensure_ascii=False)
    
    def save_state_diagram(self, path: str):
        """
        Guarda la información del diagrama de estados en JSON.
        """
        diagram = self.generate_state_diagram_info()
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(diagram, f, indent=2, ensure_ascii=False)
    
    def generate_transition_table(self) -> List[List[str]]:
        """
        Genera una tabla de transiciones del AFD en formato de matriz.
        """
        # Cabecera: Estado actual + terminales
        header = ['Estado'] + self.terminals
        table = [header]
        
        # Filas: un estado (no-terminal) por fila
        for nt in self.nonterminals:
            row = [nt]
            for term in self.terminals:
                key = (nt, term)
                if key in self.parse_table:
                    prod = ' '.join(self.parse_table[key])
                    row.append(prod)
                else:
                    row.append('—')
            table.append(row)
        
        return table
    
    def save_transition_table_csv(self, path: str):
        """
        Guarda la tabla de transiciones en formato CSV.
        """
        import csv
        table = self.generate_transition_table()
        with open(path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerows(table)
    
    def generate_diagram_png(self, output_path: str):
        """
        Genera un diagrama visual SIMPLE del AFD basado en la gramática LL(1).
        Versión minimalista y clara.
        """
        try:
            from graphviz import Digraph
        except ImportError:
            print("Error: graphviz no está instalado. Instala con: pip install graphviz")
            return
        
        # Crear el grafo dirigido con configuración simple
        dot = Digraph(comment='AFD - Gramática LL(1)', engine='dot')
        dot.attr(rankdir='LR', size='10,6')
        
        # Configurar estilo minimalista
        dot.attr('graph', fontname='Arial', fontsize='10', splines='polyline', 
                 nodesep='0.7', ranksep='1.0', bgcolor='white')
        dot.attr('node', shape='circle', style='filled', fillcolor='#e8f4f8',
                 fontname='Arial', fontsize='11', width='0.7', height='0.7',
                 penwidth='1.5')
        dot.attr('edge', fontname='Courier', fontsize='9', arrowsize='0.7',
                 penwidth='1.2')
        
        # Punto de inicio
        dot.node('', shape='none', width='0')
        
        # Solo usar los no-terminales principales (sin estados auxiliares complejos)
        main_states = ['S', 'stmt', 'stmt_list']
        
        # Estado inicial
        dot.node('S', 'q0\n(S)', fillcolor='#90EE90', penwidth='2.0')
        dot.edge('', 'S', penwidth='2.0')
        
        # Agregar solo estados principales que existen
        state_counter = 1
        state_labels = {'S': 'q0'}
        for nt in self.nonterminals:
            if nt != 'S' and nt in main_states:
                state_id = f'q{state_counter}'
                state_labels[nt] = state_id
                dot.node(nt, f'{state_id}\n({nt})', fillcolor='#87CEEB')
                state_counter += 1
        
        # Estado de aceptación
        dot.node('ACCEPT', 'qf\n(Final)', shape='doublecircle', 
                fillcolor='#FFD700', penwidth='2.0')
        
        # Crear transiciones simplificadas
        transitions = {}  # (origen, destino) -> [terminales]
        
        for (nonterminal, terminal), production in self.parse_table.items():
            # Solo procesar estados principales
            if nonterminal not in main_states:
                continue
            
            # Determinar destino simple
            if production == ['ε']:
                next_state = 'ACCEPT'
            elif production and production[0] in main_states:
                next_state = production[0]
            else:
                # Si no hay siguiente estado claro, va a aceptación
                next_state = 'ACCEPT'
            
            key = (nonterminal, next_state)
            if key not in transitions:
                transitions[key] = []
            transitions[key].append(terminal)
        
        # Agregar las transiciones al diagrama
        for (origin, dest), terminals in transitions.items():
            # Limitar terminales mostrados
            term_list = sorted(set(terminals))[:4]
            if len(set(terminals)) > 4:
                label = ', '.join(term_list) + ', ...'
            else:
                label = ', '.join(term_list)
            
            # Color según destino
            if dest == 'ACCEPT':
                dot.edge(origin, dest, label=label, color='#27ae60', 
                        fontcolor='#229954')
            else:
                dot.edge(origin, dest, label=label, color='#3498db',
                        fontcolor='#2471a3')
        
        # Asegurar que todos los estados conecten a ACCEPT
        for state in main_states:
            if state in state_labels:
                # Si no tiene transición explícita a ACCEPT, agregar una
                has_accept = any(dest == 'ACCEPT' for (orig, dest) in transitions.keys() if orig == state)
                if not has_accept:
                    dot.edge(state, 'ACCEPT', label='$', style='dashed',
                            color='#95a5a6', fontcolor='#7f8c8d')
        
        # Renderizar el diagrama
        try:
            dot.render(output_path.replace('.png', ''), format='png', cleanup=True)
            print(f"Diagrama AFD generado: {output_path}")
        except Exception as e:
            print(f"Error al generar diagrama: {e}")
            print("Asegúrate de tener Graphviz instalado en tu sistema:")
