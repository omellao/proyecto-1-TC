# Manual de Usuario – Proyecto 1: Analizador de Gramáticas LL(1)

Este manual describe el propósito, instalación, uso detallado y extensión de la herramienta que procesa expresiones aritméticas en código Java para construir y analizar una gramática LL(1), generando artefactos formales y un AFD simplificado.

---
## 1. Introducción
El sistema automatiza un pipeline de análisis sintáctico predictivo:
1. Extracción de expresiones aritméticas desde un archivo `.java`.
2. Reconstrucción de la gramática asociada.
3. Eliminación de recursión por la izquierda.
4. Cálculo de conjuntos FIRST y FOLLOW.
5. Construcción y verificación de la tabla LL(1).
6. Generación de un AFD conceptual derivado de la tabla.
7. Exportación de todos los resultados en formatos legibles (TXT / JSON / CSV / PNG).

El objetivo principal es servir como herramienta académica para estudiar propiedades de gramáticas y parsing predictivo.

## 2. Conceptos clave (Resumen rápido)
- FIRST(A): Conjunto de terminales que pueden iniciar alguna derivación de A.
- FOLLOW(A): Terminales que pueden aparecer inmediatamente a la derecha de A en alguna derivación desde el símbolo inicial.
- Tabla LL(1): Matriz M[A,a] que indica qué producción usar al ver no-terminal A y terminal a.
- Conflicto LL(1): Dos o más producciones candidatas en la misma celda M[A,a].
- AFD simplificado: Visualización de flujos entre no-terminales y aceptación; no modela pila.

## 3. Estructura del Proyecto
```
Proyecto_1/
├── requirements.txt
├── README.md (este manual)
├── examples/
│   └── ejemplo.java
├── src/
│   ├── main.py              # Orquestación del pipeline
│   ├── ui.py                # Interfaz gráfica Tkinter
│   ├── java_reader.py       # Extracción de expresiones desde código Java
│   ├── grammar_builder.py   # Construcción de gramática inicial
│   ├── left_rec_remover.py  # Eliminación de recursión izquierda
│   ├── first_sets.py        # Cálculo FIRST
│   ├── ll1_table.py         # FOLLOW + tabla LL(1) + verificación
│   ├── afd_generator.py     # AFD y diagrama
├── outputs/ (tras ejecución)
│   ├── grammar.txt
│   ├── grammar_nolr.txt
│   ├── first_sets.json
│   ├── follow_sets.json
│   ├── parse_table.csv
│   ├── ll1_verification.json
│   ├── afd.json
│   ├── afd_diagram.json
│   ├── afd_diagram.png
│   ├── afd_transitions.csv
│   └── expressions.txt
```

## 4. Requisitos e Instalación
Requisitos mínimos:
- Python 3.10+
- Paquete `graphviz` (Python) y binarios del sistema (`dot`).
- Tkinter disponible (normal en Linux). 

Instalación recomendada con entorno virtual:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
dot -V   # Verificar instalación de Graphviz
```
Instalar Graphviz en Ubuntu/Debian si falta:
```bash
sudo apt-get update
sudo apt-get install -y graphviz
```

## 5. Flujo de Trabajo Interno
1. Lectura y extracción de expresiones (regex simplificada).
2. Generación de producciones: normaliza tokens y arma reglas.
3. Eliminación de recursión izquierda directa (creación no-terminal auxiliar A').
4. Cálculo FIRST iterativo hasta punto fijo.
5. Cálculo FOLLOW usando reglas estándar (incluyendo propagación por ε y símbolo inicial).
6. Construcción tabla LL(1) (par no-terminal, terminal → producción).
7. Verificación LL(1): detección de celdas con múltiples producciones.
8. AFD: mapeo conceptual estados = no-terminales + ACCEPT.
9. Exportación artefactos a `outputs/`.

## 6. Uso por Línea de Comandos (CLI)
Procesa un archivo Java y genera todos los artefactos:
```bash
python -m src.main examples/ejemplo.java
```
Salida esperada (lista en terminal): grammar.txt, grammar_nolr.txt, first_sets.json, follow_sets.json, parse_table.csv, ll1_verification.json, afd.json, afd_diagram.json, afd_diagram.png, afd_transitions.csv, expressions.txt.

## 7. Uso con Interfaz Gráfica (GUI)
Ejecuta la interfaz y muestra resultados tras procesar:
```bash
python -m src.ui examples/ejemplo.java
```
Elementos mostrados:
- Gramática original y transformada.
- Conjuntos FIRST y FOLLOW.
- Resultado verificación LL(1).
- Tabla LL(1) resumida.
- Datos del AFD (transiciones principales).
El diagrama PNG se abre externamente si lo visualizas con un visor de imágenes.

## 8. Interpretación de Artefactos
| Archivo | Uso | Cómo leer |
|---------|-----|-----------|
| grammar.txt | Gramática base | Cada línea: A -> α1 | α2 ... |
| grammar_nolr.txt | Gramática sin rec. izq. | Nuevos símbolos A' finales con ε |
| first_sets.json | FIRST por no-terminal | JSON: lista de terminales iniciales |
| follow_sets.json | FOLLOW por no-terminal | JSON: terminales que pueden seguir |
| parse_table.csv | Matriz LL(1) | Filas = no-terminal; columnas = terminal; celda = producción |
| ll1_verification.json | Verificación LL(1) | is_ll1 true/false; conflicts[] detalles |
| afd.json | Autómata conceptual | Estados, transiciones, descripción |
| afd_diagram.png | Visual del AFD | Estados principales y aceptación |
| afd_transitions.csv | Transiciones tabulares | Revisa qué producción se aplica por terminal |
| expressions.txt | Expresiones detectadas | Base para construir gramática |

## 9. Ejemplo Paso a Paso
1. Coloca tu archivo Java en `examples/` (ej: `mi_codigo.java`).
2. Ejecuta:
```bash
python -m src.main examples/mi_codigo.java
```
3. Abre `outputs/ll1_verification.json`:
```json
{
  "is_ll1": true,
  "conflicts": [],
  "message": "Gramática compatible LL(1)"
}
```
4. Observa `parse_table.csv` para correlacionar decisiones predictivas.
5. Visualiza `afd_diagram.png` para el flujo alto nivel.

## 10. Preguntas Frecuentes (FAQ)
**P: La gramática no es LL(1). ¿Qué hago?**  
R: Revisa conflictos en `ll1_verification.json`; normalmente requieren factorizar o eliminar ambigüedad.

**P: No se genera el PNG del AFD.**  
R: Falta Graphviz de sistema. Instala paquete OS y la librería Python.

**P: ¿Cómo añado nuevas clases de expresiones?**  
R: Extiende `java_reader.py` ajustando el regex de extracción.

**P: ¿Puedo simular el parser paso a paso?**  
R: No incluido aún; se sugiere módulo futuro de simulación de pila.

## 11. Troubleshooting Ampliado
| Síntoma | Causa probable | Acción |
|---------|----------------|--------|
| ImportError graphviz | Paquete Python ausente | `pip install graphviz` |
| "dot" no encontrado | Binario sistema ausente | `sudo apt-get install graphviz` |
| Archivo outputs vacío | Ruta incorrecta o sin expresiones | Revisa path y contenido; añade expresiones aritméticas |
| is_ll1 = false | Conflictos de predicción | Factoriza producciones o elimina recursión indirecta |
| AFD vacío o pobre | Pocas producciones | Añade más expresiones al Java para enriquecer gramática |

## 12. Extensión y Personalización
- Agregar simulador LL(1) (stack y entrada) para representar cada paso.
- Exportar DOT puro del AFD para edición manual.
- Integrar pruebas unitarias (PyTest) sobre funciones de cálculo FIRST/FOLLOW.
- Añadir métricas: cantidad de símbolos productivos/no-productivos.

## 13. Buenas Prácticas
- Mantén expresiones de entrada simples si estudias LL(1); evita ambigüedad excesiva.
- Verifica FIRST y FOLLOW antes de analizar conflictos.
- Usa control de versiones para comparar cambios en la gramática.

## 14. Limitaciones
- No soporta recursión izquierda indirecta compleja múltiple.
- El AFD es conceptual, no reemplaza un parser real con pila.
- Regex de extracción puede omitir construcciones aritméticas más avanzadas.

## 15. Licencia
Licencia MIT.


## 17. Contacto / Mejora
Para sugerencias: extender `ui.py` o crear `parser_simulator.py`.

---
Fin del manual.
