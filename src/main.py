import os
import json
from src.java_reader import JavaReader
from src.grammar_builder import GrammarBuilder
from src.left_rec_remover import LeftRecursionRemover
from src.first_sets import FirstSets
from src.ll1_table import LL1TableBuilder
from src.afd_generator import AFDGenerator

def ensure_outputs():
    if not os.path.exists('outputs'):
        os.makedirs('outputs')

def process_file(java_path: str):
    ensure_outputs()
    jr = JavaReader(java_path)
    jr.read()
    exprs = jr.extract_arith_expressions()
    print(f"Expresiones detectadas: {len(exprs)}")
    terms, prods = jr.tokens_from_expressions()

    # Construir gramática inicial
    gb = GrammarBuilder(prods)
    grammar = gb.build()
    with open('outputs/grammar.txt', 'w', encoding='utf-8') as f:
        f.write(gb.to_text())

    # Eliminar recursión por la izquierda
    lrr = LeftRecursionRemover(grammar)
    grammar_nolr = lrr.remove_left_recursion()
    with open('outputs/grammar_nolr.txt', 'w', encoding='utf-8') as f:
        f.write(lrr.to_text())

    # Calcular FIRST
    fs = FirstSets(grammar_nolr)
    first_sets = fs.compute()
    with open('outputs/first_sets.json', 'w', encoding='utf-8') as f:
        json.dump({k: sorted(list(v)) for k,v in first_sets.items()}, f, indent=2, ensure_ascii=False)

    # Construir tabla LL(1)
    ll1 = LL1TableBuilder(grammar_nolr, first_sets)
    table = ll1.build_table()
    ll1.table_to_csv(table, 'outputs/parse_table.csv')

    # Guardar FOLLOW sets
    ll1.save_follow_sets('outputs/follow_sets.json')
    
    # Verificar si la gramática es LL(1)
    ll1_check = ll1.check_ll1_conflicts(table)
    ll1.save_ll1_verification(table, 'outputs/ll1_verification.json')
    print(f"Verificación LL(1): {ll1_check['message']}")
    if not ll1_check['is_ll1']:
        print(f"  Conflictos encontrados: {len(ll1_check['conflicts'])}")

    # Generar AFD desde la gramática y tabla de parsing
    afd_gen = AFDGenerator(grammar_nolr, table, first_sets, ll1.follow)
    afd_gen.save_afd('outputs/afd.json')
    afd_gen.save_state_diagram('outputs/afd_diagram.json')
    afd_gen.save_transition_table_csv('outputs/afd_transitions.csv')
    afd_gen.generate_diagram_png('outputs/afd_diagram.png')
    print("AFD generado desde la gramática")

    # Guardar algunas salidas adicionales
    with open('outputs/expressions.txt', 'w', encoding='utf-8') as f:
        for e in exprs:
            f.write(e + '\n')

    print("Archivos generados en outputs/:")
    print("  - grammar.txt")
    print("  - grammar_nolr.txt")
    print("  - first_sets.json")
    print("  - follow_sets.json")
    print("  - parse_table.csv")
    print("  - ll1_verification.json")
    print("  - afd.json")
    print("  - afd_diagram.json")
    print("  - afd_diagram.png")
    print("  - afd_transitions.csv")
    print("  - expressions.txt")
    return {
        'expressions': exprs,
        'grammar': grammar,
        'grammar_nolr': grammar_nolr,
        'first_sets': first_sets,
        'table': table
    }

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print("Uso: python -m src.main path/to/file.java")
        sys.exit(1)
    process_file(sys.argv[1])
