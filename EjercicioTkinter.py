import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os

# ----------------- Funciones -----------------
def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def tabla_multiplicar(numero):
    resultado = ""
    for i in range(1, 11):
        resultado += f"{numero} x {i} = {numero * i}\n"
    return resultado

# ----------------- Helper de hover (compatible con ttk) -----------------
def crear_boton_hover(master, texto, style_name, command):
    btn = ttk.Button(master, text=texto, style=style_name, command=command)
    btn.pack(fill="x", pady=8, padx=10)
    # Simular ligero efecto hover cambiando el estado visual con bindings
    def on_enter(e):
        btn.state(["active"])
    def on_leave(e):
        btn.state(["!active"])
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    return btn

# ----------------- Ventanas de opción -----------------
def opcion_conversion():
    ventana = tk.Toplevel(root)
    ventana.title("Conversión Celsius → Fahrenheit")
    ventana.configure(bg=bg_color)
    ventana.geometry("420x220")
    ventana.resizable(False, False)

    ttk.Label(ventana, text="Introduce grados Celsius:", font=("Helvetica", 14, "bold"), background=bg_color).pack(pady=(18,6))

    entry = ttk.Entry(ventana, font=("Helvetica", 14), justify="center")
    entry.pack(ipady=6, padx=20)

    def convertir(event=None):
        try:
            celsius = float(entry.get())
            fahrenheit = celsius_a_fahrenheit(celsius)
            messagebox.showinfo("Resultado", f"{celsius:.2f} °C = {fahrenheit:.2f} °F")
        except ValueError:
            messagebox.showerror("Error", "Por favor, introduce un número válido.")

    crear_boton_hover(ventana, "Convertir", "Success.TButton", convertir)
    entry.bind("<Return>", convertir)

def opcion_tabla():
    ventana = tk.Toplevel(root)
    ventana.title("Tabla de multiplicar")
    ventana.configure(bg=bg_color)
    ventana.geometry("480x360")
    ventana.resizable(False, False)

    ttk.Label(ventana, text="Introduce un número entero:", font=("Helvetica", 14, "bold"), background=bg_color).pack(pady=(18,6))
    entry = ttk.Entry(ventana, font=("Helvetica", 14), justify="center")
    entry.pack(ipady=6, padx=20)

    frame_text = ttk.Frame(ventana)
    frame_text.pack(padx=20, pady=12, fill="both", expand=True)

    text_resultado = tk.Text(frame_text, height=10, width=40, font=("Courier", 12), state="disabled", bg="#f7f9fb", bd=1, relief="solid")
    text_resultado.pack(fill="both", expand=True)

    def mostrar_tabla(event=None):
        try:
            numero = int(entry.get())
            resultado = tabla_multiplicar(numero)
            text_resultado.config(state="normal")
            text_resultado.delete("1.0", tk.END)
            text_resultado.insert(tk.END, resultado)
            text_resultado.config(state="disabled")
        except ValueError:
            messagebox.showerror("Error", "Por favor, introduce un número entero válido.")

    crear_boton_hover(ventana, "Mostrar tabla", "Primary.TButton", mostrar_tabla)
    entry.bind("<Return>", mostrar_tabla)

def salir():
    root.destroy()

# ----------------- Ventana principal -----------------
root = tk.Tk()
root.title("Menú Principal")
bg_color = "#fafafa"
root.configure(bg=bg_color)
root.geometry("820x620")
root.minsize(720, 520)

# Centrar ventana en pantalla
root.update_idletasks()
w = root.winfo_width()
h = root.winfo_height()
ws = root.winfo_screenwidth()
hs = root.winfo_screenheight()
x = (ws // 2) - (w // 2)
y = (hs // 2) - (h // 2)
root.geometry(f'{w}x{h}+{x}+{y}')

# Salir con tecla Esc
root.bind("<Escape>", lambda e: root.destroy())

# ----------- Estilos ttk -----------
style = ttk.Style(root)
style.theme_use("clam")

# Colores y estilos de botón
style.configure("TFrame", background=bg_color)
style.configure("TLabel", background=bg_color, foreground="#2d2d2d")
style.configure("Title.TLabel", font=("Helvetica", 22, "bold"), foreground="#2d2d2d")
style.configure("Primary.TButton", font=("Helvetica", 12, "bold"), background="#0984e3", foreground="white")
style.map("Primary.TButton",
          background=[("active", "#74b9ff"), ("!disabled", "#0984e3")])
style.configure("Success.TButton", font=("Helvetica", 12, "bold"), background="#00b894", foreground="white")
style.map("Success.TButton",
          background=[("active", "#00d2a0"), ("!disabled", "#00b894")])
style.configure("Danger.TButton", font=("Helvetica", 12, "bold"), background="#d63031", foreground="white")
style.map("Danger.TButton",
          background=[("active", "#ff6b6b"), ("!disabled", "#d63031")])

# ----------- Layout principal -----------
container = ttk.Frame(root)
container.pack(fill="both", expand=True, padx=18, pady=18)

# Cabecera con título y subtítulo
header = ttk.Frame(container)
header.pack(fill="x", pady=(4,12))
ttk.Label(header, text="MENÚ PRINCIPAL", style="Title.TLabel").pack(anchor="center", pady=(6,0))
ttk.Label(header, text="Herramientas sencillas: conversión y tabla de multiplicar", font=("Helvetica", 11), foreground="#555").pack(anchor="center", pady=(4,8))

# Contenedor central con imagen y botones
center = ttk.Frame(container)
center.pack(fill="both", expand=True)

# Panel de imagen a la izquierda
img_panel = ttk.Frame(center)
img_panel.pack(side="left", fill="both", expand=True, padx=(0,8))

label_img = ttk.Label(img_panel, background=bg_color)
label_img.pack(padx=10, pady=10, expand=True)

# Cargar imagen si existe y adaptarla
img_path = "ies_alberti.png"
if os.path.exists(img_path):
    try:
        original = Image.open(img_path)
        # Ajustar tamaño para que quepa en el panel sin distorsionar
        max_w, max_h = 360, 360
        ratio = original.width / original.height
        if original.width > max_w or original.height > max_h:
            if ratio >= 1:
                new_w = max_w
                new_h = int(max_w / ratio)
            else:
                new_h = max_h
                new_w = int(max_h * ratio)
        else:
            new_w, new_h = original.width, original.height
        img = original.resize((new_w, new_h), Image.Resampling.LANCZOS)
        root.image_photo = ImageTk.PhotoImage(img)
        label_img.configure(image=root.image_photo)
    except Exception:
        label_img.configure(text="Imagen dañada o no compatible", foreground="red")
else:
    label_img.configure(text="Imagen no encontrada", foreground="#888")

# Panel de botones a la derecha
btn_panel = ttk.Frame(center)
btn_panel.pack(side="right", fill="y", padx=(8,0), pady=20)

# Botones principales
crear_boton_hover(btn_panel, "1) Conversión de temperatura", "Success.TButton", opcion_conversion)
crear_boton_hover(btn_panel, "2) Tabla de multiplicar", "Primary.TButton", opcion_tabla)
crear_boton_hover(btn_panel, "3) Salir", "Danger.TButton", salir)

# Pie con atajos
footer = ttk.Frame(container)
footer.pack(fill="x", pady=(12,0))
ttk.Label(footer, text="Atajo: Presiona Esc para salir", font=("Helvetica", 9), foreground="#666").pack(side="left", padx=8)

root.mainloop()
