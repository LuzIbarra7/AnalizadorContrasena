import re
import tkinter as tk
from tkinter import messagebox

# --- Función para analizar la contraseña ---
def analizar_contraseña():
    contraseña = entrada.get()
    longitud = len(contraseña)
    tiene_mayus = bool(re.search(r"[A-Z]", contraseña))
    tiene_minus = bool(re.search(r"[a-z]", contraseña))
    tiene_num = bool(re.search(r"[0-9]", contraseña))
    tiene_esp = bool(re.search(r"[@$!%*?&#._-]", contraseña))

    puntaje = 0
    razones = []

    if longitud >= 8:
        puntaje += 1
    else:
        razones.append("Muy corta (mínimo 8 caracteres).")

    if tiene_mayus:
        puntaje += 1
    else:
        razones.append("Falta una letra mayúscula.")

    if tiene_minus:
        puntaje += 1
    else:
        razones.append("Falta una letra minúscula.")

    if tiene_num:
        puntaje += 1
    else:
        razones.append("Falta un número.")

    if tiene_esp:
        puntaje += 1
    else:
        razones.append("Falta un carácter especial (@, $, %, etc.).")

    # Determinar nivel
    if puntaje <= 2:
        nivel = "Débil"
        color = "#e74c3c"
    elif puntaje == 3 or puntaje == 4:
        nivel = "Media"
        color = "#f1c40f"
    else:
        nivel = "🛡️ Fuerte"
        color = "#2ecc71"

    etiqueta_resultado.config(text=f"Nivel de seguridad: {nivel}", fg=color)

    # Mostrar razones
    if razones:
        texto_razones = "\n".join(razones)
        etiqueta_detalle.config(text=texto_razones)
    else:
        etiqueta_detalle.config(text="Excelente contraseña. ¡Cumple con todo!")

# --- Configuración de la ventana principal ---
ventana = tk.Tk()
ventana.title("Analizador de Contraseñas")
ventana.geometry("400x300")
ventana.config(bg="#1e1e2e")

# --- Widgets ---
titulo = tk.Label(ventana, text="Analizador de Contraseñas", font=("Segoe UI", 14, "bold"), bg="#1e1e2e", fg="#ffffff")
titulo.pack(pady=10)

entrada = tk.Entry(ventana, show="*", font=("Segoe UI", 12), width=25, justify="center", relief="flat", bd=2)
entrada.pack(pady=10)

boton = tk.Button(ventana, text="Analizar", font=("Segoe UI", 12, "bold"), bg="#3498db", fg="white", activebackground="#2980b9", relief="flat", command=analizar_contraseña)
boton.pack(pady=10)

etiqueta_resultado = tk.Label(ventana, text="", font=("Segoe UI", 12, "bold"), bg="#1e1e2e")
etiqueta_resultado.pack(pady=10)

etiqueta_detalle = tk.Label(ventana, text="", font=("Segoe UI", 10), bg="#1e1e2e", fg="#dddddd", justify="center")
etiqueta_detalle.pack(pady=10)

# --- Ejecutar ventana ---
ventana.mainloop()
