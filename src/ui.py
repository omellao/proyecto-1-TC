import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
import os
import json
from src.main import process_file

def launch_ui():
    root = tk.Tk()
    root.title("Analizador Sintáctico LL(1) - Proyecto INFO1148")
    root.geometry("1200x900")
    root.resizable(True, True)
    
    # Configurar estilo
    style = ttk.Style()
    style.theme_use('clam')
    
    # Frame principal
    main_frame = ttk.Frame(root, padding="10")
    main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    
    # Título
    title_label = tk.Label(main_frame, text="Analizador Sintáctico LL(1)", 
                          font=("Arial", 16, "bold"), fg="#2c3e50")
    title_label.grid(row=0, column=0, columnspan=3, pady=10)
    
    # Frame de archivo
    file_frame = ttk.LabelFrame(main_frame, text="Archivo de Entrada", padding="10")
    file_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
    
    # Entry y botones de archivo
    entry = ttk.Entry(file_frame, width=70)
    entry.grid(row=0, column=0, padx=5, pady=5)
    
    # Cargar ejemplo.java por defecto
    default_path = os.path.join(os.getcwd(), "examples", "ejemplo.java")
    if os.path.exists(default_path):
        entry.insert(0, default_path)
    
    def select_file():
        path = filedialog.askopenfilename(
            filetypes=[("Java files", "*.java"), ("All files", "*.*")],
            initialdir="examples"
        )
        if path:
            entry.delete(0, tk.END)
            entry.insert(0, path)
    
    btn_browse = ttk.Button(file_frame, text="📁 Examinar", command=select_file)
    btn_browse.grid(row=0, column=1, padx=5)
    
    # Área de resultados
    results_frame = ttk.LabelFrame(main_frame, text="Resultados del Procesamiento", padding="10")
    results_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
    main_frame.rowconfigure(2, weight=1)
    
    results_text = scrolledtext.ScrolledText(results_frame, width=120, height=35, 
                                            font=("Courier", 11), wrap=tk.WORD)
    results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
    results_frame.columnconfigure(0, weight=1)
    results_frame.rowconfigure(0, weight=1)
    
    # Configurar tags para colores
    results_text.tag_config("header", foreground="#2980b9", font=("Courier", 12, "bold"))
    results_text.tag_config("success", foreground="#27ae60", font=("Courier", 11, "bold"))
    results_text.tag_config("error", foreground="#e74c3c", font=("Courier", 11, "bold"))
    results_text.tag_config("info", foreground="#34495e", font=("Courier", 11))
    results_text.tag_config("code", foreground="#8e44ad", font=("Courier", 11))
    
    def show_results():
        results_text.delete(1.0, tk.END)
        
        try:
            # Mostrar contenido del archivo
            with open(entry.get(), 'r', encoding='utf-8') as f:
                content = f.read()
            
            results_text.insert(tk.END, "═" * 80 + "\n", "header")
            results_text.insert(tk.END, "📄 ARCHIVO DE ENTRADA\n", "header")
            results_text.insert(tk.END, "═" * 80 + "\n\n", "header")
            results_text.insert(tk.END, content + "\n\n", "code")
            
            # Mostrar expresiones detectadas
            if os.path.exists("outputs/expressions.txt"):
                results_text.insert(tk.END, "═" * 80 + "\n", "header")
                results_text.insert(tk.END, "🔍 EXPRESIONES ARITMÉTICAS DETECTADAS\n", "header")
                results_text.insert(tk.END, "═" * 80 + "\n\n", "header")
                with open("outputs/expressions.txt", 'r', encoding='utf-8') as f:
                    exprs = f.readlines()
                    for i, expr in enumerate(exprs, 1):
                        results_text.insert(tk.END, f"{i}. {expr}", "info")
                results_text.insert(tk.END, f"\nTotal: {len(exprs)} expresiones\n\n", "success")
            
            # Mostrar conjuntos FIRST
            if os.path.exists("outputs/first_sets.json"):
                results_text.insert(tk.END, "═" * 80 + "\n", "header")
                results_text.insert(tk.END, "📊 CONJUNTOS FIRST\n", "header")
                results_text.insert(tk.END, "═" * 80 + "\n\n", "header")
                with open("outputs/first_sets.json", 'r', encoding='utf-8') as f:
                    first = json.load(f)
                    for nt, vals in first.items():
                        results_text.insert(tk.END, f"FIRST({nt}) = {{{', '.join(vals)}}}\n", "info")
                results_text.insert(tk.END, "\n")
            
            # Mostrar conjuntos FOLLOW
            if os.path.exists("outputs/follow_sets.json"):
                results_text.insert(tk.END, "═" * 80 + "\n", "header")
                results_text.insert(tk.END, "📊 CONJUNTOS FOLLOW\n", "header")
                results_text.insert(tk.END, "═" * 80 + "\n\n", "header")
                with open("outputs/follow_sets.json", 'r', encoding='utf-8') as f:
                    follow = json.load(f)
                    for nt, vals in follow.items():
                        results_text.insert(tk.END, f"FOLLOW({nt}) = {{{', '.join(vals) if vals else '∅'}}}\n", "info")
                results_text.insert(tk.END, "\n")
            
            # Mostrar verificación LL(1)
            if os.path.exists("outputs/ll1_verification.json"):
                results_text.insert(tk.END, "═" * 80 + "\n", "header")
                results_text.insert(tk.END, "✓ VERIFICACIÓN LL(1)\n", "header")
                results_text.insert(tk.END, "═" * 80 + "\n\n", "header")
                with open("outputs/ll1_verification.json", 'r', encoding='utf-8') as f:
                    verification = json.load(f)
                    if verification['is_ll1']:
                        results_text.insert(tk.END, f"✓ {verification['message']}\n", "success")
                        results_text.insert(tk.END, "La gramática NO tiene conflictos.\n", "success")
                    else:
                        results_text.insert(tk.END, f"✗ {verification['message']}\n", "error")
                        results_text.insert(tk.END, "\nConflictos encontrados:\n", "error")
                        for conflict in verification['conflicts']:
                            results_text.insert(tk.END, 
                                f"  - En ({conflict['nonterminal']}, {conflict['terminal']}): "
                                f"{conflict['productions']}\n", "info")
                results_text.insert(tk.END, "\n")
            
            # Mostrar archivos generados
            results_text.insert(tk.END, "═" * 80 + "\n", "header")
            results_text.insert(tk.END, "📁 ARCHIVOS GENERADOS\n", "header")
            results_text.insert(tk.END, "═" * 80 + "\n\n", "header")
            if os.path.exists("outputs"):
                for filename in sorted(os.listdir("outputs")):
                    filepath = os.path.join("outputs", filename)
                    size = os.path.getsize(filepath)
                    results_text.insert(tk.END, f"✓ {filename} ({size} bytes)\n", "success")
            
        except Exception as e:
            results_text.insert(tk.END, f"Error al mostrar resultados: {str(e)}\n", "error")
    
    def run():
        path = entry.get().strip()
        if not path:
            messagebox.showerror("Error", "Selecciona un archivo .java")
            return
        if not os.path.exists(path):
            messagebox.showerror("Error", f"El archivo no existe:\n{path}")
            return
        
        results_text.delete(1.0, tk.END)
        results_text.insert(tk.END, "⏳ Procesando...\n\n", "header")
        root.update()
        
        try:
            result = process_file(path)
            results_text.delete(1.0, tk.END)
            results_text.insert(tk.END, "✓ Procesamiento completado exitosamente!\n\n", "success")
            show_results()
        except Exception as e:
            results_text.delete(1.0, tk.END)
            results_text.insert(tk.END, f"✗ Error durante el procesamiento:\n\n{str(e)}\n", "error")
            messagebox.showerror("Error", str(e))
    
    # Botones de acción
    action_frame = ttk.Frame(main_frame)
    action_frame.grid(row=3, column=0, columnspan=3, pady=10)
    
    btn_process = ttk.Button(action_frame, text="▶ Procesar Archivo", command=run)
    btn_process.grid(row=0, column=0, padx=5)
    
    btn_show = ttk.Button(action_frame, text="📊 Mostrar Resultados", command=show_results)
    btn_show.grid(row=0, column=1, padx=5)
    
    def open_outputs():
        if os.path.exists("outputs"):
            os.system(f'xdg-open outputs 2>/dev/null || open outputs 2>/dev/null || start outputs 2>nul')
        else:
            messagebox.showwarning("Advertencia", "La carpeta outputs/ no existe aún.\nProcesa un archivo primero.")
    
    btn_open = ttk.Button(action_frame, text="📂 Abrir Carpeta Outputs", command=open_outputs)
    btn_open.grid(row=0, column=2, padx=5)
    
    # Mensaje inicial de bienvenida
    results_text.insert(tk.END, "👋 Bienvenido al Analizador Sintáctico LL(1)\n\n", "header")
    results_text.insert(tk.END, "Se ha cargado automáticamente el archivo: examples/ejemplo.java\n\n", "info")
    results_text.insert(tk.END, "Presiona '▶ Procesar Archivo' para comenzar el análisis.\n\n", "info")
    results_text.insert(tk.END, "El programa realizará:\n", "header")
    results_text.insert(tk.END, "  1. Extracción de expresiones aritméticas\n", "info")
    results_text.insert(tk.END, "  2. Construcción de gramática inicial\n", "info")
    results_text.insert(tk.END, "  3. Eliminación de recursión por la izquierda\n", "info")
    results_text.insert(tk.END, "  4. Cálculo de conjuntos FIRST y FOLLOW\n", "info")
    results_text.insert(tk.END, "  5. Generación de tabla de análisis LL(1)\n", "info")
    results_text.insert(tk.END, "  6. Verificación de gramática LL(1)\n", "info")
    
    root.mainloop()

if __name__ == '__main__':
    launch_ui()
