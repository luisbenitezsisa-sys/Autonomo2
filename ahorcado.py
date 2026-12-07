import os
import random
import tkinter as tk
from tkinter import messagebox

# Ruta del archivo de palabras
CARPETA_ACTUAL = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_PALABRAS = os.path.join(CARPETA_ACTUAL, "palabras.txt")

# Número máximo de fallos permitidos antes de perder
MAX_FALLOS = 8

# CAPA 1: CAPA DE DATOS

# Encargada de leer y preparar las palabras desde el archivo de texto (.txt).
def limpiar_palabra(texto):
    """Elimina espacios, pasa a mayúsculas y quita tildes básicas."""
    palabra = texto.strip().upper()
    reemplazos = {
        "Á": "A",
        "É": "E",
        "Í": "I",
        "Ó": "O",
        "Ú": "U",
    }
    for con_tilde, sin_tilde in reemplazos.items():
        palabra = palabra.replace(con_tilde, sin_tilde)
    return palabra

# Lee las palabras desde un archivo .txt y devuelve una lista válida.
def cargar_palabras(ruta_archivo):
    """Lee las palabras desde un archivo .txt y devuelve una lista válida."""
    palabras = []

    # Verificamos si el archivo existe antes de intentar abrirlo
    if not os.path.exists(ruta_archivo):
        return palabras

    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        # Bucle for para recorrer cada línea del archivo de texto
        for linea in archivo:
            palabra = limpiar_palabra(linea)
            # Solo guardamos palabras que tengan letras y no estén vacías
            if palabra != "" and palabra.isalpha():
                palabras.append(palabra)

    return palabras

# CAPA 2: CAPA DE LÓGICA
# Contiene las reglas del juego, validaciones y control de fallos/victoria.

# Variables que guardan el estado de la partida actual
lista_palabras = []
palabra_secreta = ""
palabra_anterior = ""
fallos = 0
letras_probadas = []
juego_terminado = False

# elegimos una palabra aleatoria de la lista, evitando repetir la anterior
def elegir_palabra_nueva():
    """Selecciona una palabra aleatoria intentando no repetir la anterior."""
    nueva = random.choice(lista_palabras)

    # Bucle while para evitar que salga la misma palabra dos veces seguidas
    while nueva == palabra_anterior and len(lista_palabras) > 1:
        nueva = random.choice(lista_palabras)

    return nueva

# Reinicia las variables de lógica para comenzar una nueva partida
def iniciar_partida():
    """Reinicia las variables de lógica para comenzar una nueva partida."""
    global palabra_secreta, palabra_anterior, fallos
    global letras_probadas, juego_terminado

    palabra_secreta = elegir_palabra_nueva()
    palabra_anterior = palabra_secreta
    fallos = 0
    letras_probadas = []
    juego_terminado = False

# Función que construye la palabra oculta con guiones bajos y las letras acertadas
def obtener_palabra_oculta():
    """Construye la palabra con guiones bajos y las letras ya acertadas."""
    resultado = []

    # Bucle for para revisar cada letra de la palabra secreta
    for letra in palabra_secreta:
        if letra in letras_probadas:
            resultado.append(letra)
        else:
            resultado.append("_")

    return " ".join(resultado)

# Función que verifica si todas las letras de la palabra ya fueron adivinadas
def palabra_esta_completa():
    """Devuelve True si todas las letras de la palabra ya fueron adivinadas."""
    for letra in palabra_secreta:
        if letra not in letras_probadas:
            return False
    return True

# Función que evalúa la letra ingresada por el jugador y aplica las reglas del juego
def evaluar_letra(entrada):
    """
    Valida la letra ingresada y aplica las reglas del juego.
    Devuelve una tupla: (estado, mensaje)
      estado puede ser: 'invalida', 'repetida', 'acierto', 'fallo', 'gana', 'pierde'
    """
    global fallos, juego_terminado

    # Si la partida ya terminó, no procesamos más intentos
    if juego_terminado:
        return ("terminado", "")

    letra = limpiar_palabra(entrada)

    # Validación: debe ser exactamente una letra
    if len(letra) != 1 or not letra.isalpha():
        return ("invalida", "Ingresa solo una letra (A-Z).")

    # Validación: evitar repetir una letra ya probada
    if letra in letras_probadas:
        return ("repetida", f"Ya intentaste con la letra '{letra}'. Prueba otra.")

    # Guardamos la letra internamente para llevar el control
    letras_probadas.append(letra)

    # Verificamos si la letra está en la palabra secreta
    if letra in palabra_secreta:
        if palabra_esta_completa():
            juego_terminado = True
            return ("gana", "¡Felicidades! Adivinaste la palabra.")
        return ("acierto", f"¡Bien! La letra '{letra}' sí está.")
    else:
        fallos += 1
        # Si llega al máximo de 8 fallos, el jugador pierde y la partida termina
        if fallos >= MAX_FALLOS:
            fallos = MAX_FALLOS
            juego_terminado = True
            return ("pierde", f"¡Perdiste! La palabra era: {palabra_secreta}")
        return ("fallo", f"Incorrecto. La letra '{letra}' no está.")

# CAPA 3: CAPA DE PRESENTACIÓN
# Contiene la interfaz gráfica, los botones y el canvas donde se dibuja el muñeco.
def dibujar_ahorcado(canvas, num_fallos):
    """Dibuja la horca y el muñeco en 8 pasos según los fallos (0 a 8)."""
    canvas.delete("all")

    # Base fija de la horca (visible desde el inicio)
    canvas.create_line(35, 255, 195, 255, width=5, fill="#475569")

    # Paso 1: Poste vertical y viga superior
    if num_fallos >= 1:
        canvas.create_line(75, 255, 75, 35, width=5, fill="#475569")
        canvas.create_line(75, 35, 175, 35, width=5, fill="#475569")
        canvas.create_line(75, 65, 105, 35, width=4, fill="#475569")

    # Paso 2: Cuerda
    if num_fallos >= 2:
        canvas.create_line(175, 35, 175, 70, width=3, fill="#92400E")

    # Paso 3: Cabeza
    if num_fallos >= 3:
        canvas.create_oval(152, 70, 198, 116, width=3, outline="#0F172A")

    # Paso 4: Cuerpo
    if num_fallos >= 4:
        canvas.create_line(175, 116, 175, 176, width=3, fill="#0F172A")

    # Paso 5: Brazo izquierdo
    if num_fallos >= 5:
        canvas.create_line(175, 130, 145, 158, width=3, fill="#0F172A")

    # Paso 6: Brazo derecho
    if num_fallos >= 6:
        canvas.create_line(175, 130, 205, 158, width=3, fill="#0F172A")

    # Paso 7: Pierna izquierda
    if num_fallos >= 7:
        canvas.create_line(175, 176, 150, 222, width=3, fill="#0F172A")

    # Paso 8: Pierna derecha y expresión de derrota (fin del juego)
    if num_fallos >= 8:
        canvas.create_line(175, 176, 200, 222, width=3, fill="#0F172A")
        # Ojos en X
        canvas.create_line(163, 85, 170, 92, width=2, fill="#DC2626")
        canvas.create_line(170, 85, 163, 92, width=2, fill="#DC2626")
        canvas.create_line(180, 85, 187, 92, width=2, fill="#DC2626")
        canvas.create_line(187, 85, 180, 92, width=2, fill="#DC2626")
        # Boca triste
        canvas.create_arc(165, 98, 185, 112, start=0, extent=180, style=tk.ARC, width=2, outline="#DC2626")


def actualizar_pantalla(mensaje="", color_mensaje="#1E293B"):
    """Actualiza los textos, el contador de fallos y el dibujo del muñeco."""
    dibujar_ahorcado(canvas_ahorcado, fallos)

    lbl_palabra.config(text=obtener_palabra_oculta())
    lbl_fallos.config(text=f"Fallos: {fallos} de {MAX_FALLOS}")

    # Cambia el color del contador si le quedan pocos fallos
    if fallos >= MAX_FALLOS:
        lbl_fallos.config(fg="#B91C1C")
    elif fallos >= 5:
        lbl_fallos.config(fg="#B45309")
    else:
        lbl_fallos.config(fg="#334155")

    lbl_mensaje.config(text=mensaje, fg=color_mensaje)

    # Si el juego terminó, bloqueamos la entrada hasta que el jugador reinicie
    if juego_terminado:
        entrada_letra.config(state="disabled")
        btn_enviar.config(state="disabled")
    else:
        entrada_letra.config(state="normal")
        btn_enviar.config(state="normal")
        entrada_letra.focus_set()


def al_enviar_letra(evento=None):
    """Se ejecuta cuando el jugador presiona el botón 'Enviar' o la tecla Enter."""
    if juego_terminado:
        return

    texto = entrada_letra.get()
    entrada_letra.delete(0, tk.END)

    estado, mensaje = evaluar_letra(texto)

    # Elegimos el color del mensaje según el resultado del turno
    if estado in ("acierto", "gana"):
        color = "#15803D"  # Verde
    elif estado in ("fallo", "pierde"):
        color = "#B91C1C"  # Rojo
    else:
        color = "#B45309"  # Naranja para advertencias

    actualizar_pantalla(mensaje, color)

def al_reiniciar_juego():
    """Inicia una nueva partida y limpia la interfaz."""
    iniciar_partida()
    entrada_letra.config(state="normal")
    entrada_letra.delete(0, tk.END)
    actualizar_pantalla("¡Nueva partida! Adivina la palabra letra por letra.", "#1D4ED8")

# INICIO DEL PROGRAMA PRINCIPAL
def main():
    global lista_palabras, canvas_ahorcado, lbl_palabra
    global lbl_fallos, lbl_mensaje, entrada_letra, btn_enviar

    # Cargamos las palabras desde la Capa de Datos
    lista_palabras = cargar_palabras(ARCHIVO_PALABRAS)

    # Creamos la ventana principal
    ventana = tk.Tk()
    ventana.title("Juego del Ahorcado")
    ventana.geometry("740x390")
    ventana.resizable(False, False)
    ventana.config(bg="#F1F5F9")

    # Si el archivo no existe o no tiene palabras válidas avisamos y cerramos
    if len(lista_palabras) == 0:
        ventana.withdraw()
        messagebox.showerror(
            "Error al cargar palabras",
            "No se encontraron palabras válidas en el archivo 'palabras.txt'.\n"
            "Asegúrate de que el archivo exista junto al programa y tenga al menos una palabra."
        )
        ventana.destroy()
        return

    # Contenedor principal con margen interno
    contenedor = tk.Frame(ventana, bg="#F1F5F9")
    contenedor.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

    # LADO IZQUIERDO: TÍTULO, PALABRA Y CONTROLES
    panel_izquierdo = tk.Frame(
        contenedor,
        bg="#FFFFFF",
        highlightthickness=1,
        highlightbackground="#CBD5E1",
        padx=22,
        pady=20
    )
    panel_izquierdo.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 16))

    lbl_titulo = tk.Label(
        panel_izquierdo,
        text="JUEGO DEL AHORCADO",
        font=("Arial", 16, "bold"),
        bg="#FFFFFF",
        fg="#0F172A"
    )
    lbl_titulo.pack(anchor="w", pady=(0, 6))

    lbl_fallos = tk.Label(
        panel_izquierdo,
        text="",
        font=("Arial", 11, "bold"),
        bg="#FFFFFF",
        fg="#334155"
    )
    lbl_fallos.pack(anchor="w", pady=(0, 18))

    # Palabra secreta oculta con guiones bajos
    lbl_palabra = tk.Label(
        panel_izquierdo,
        text="",
        font=("Courier", 18, "bold"),
        bg="#F8FAFC",
        fg="#0F172A",
        padx=10,
        pady=12,
        relief="groove",
        bd=1
    )
    lbl_palabra.pack(fill=tk.X, pady=(0, 18))

    # Fila para ingresar la letra y botón Enviar
    frame_entrada = tk.Frame(panel_izquierdo, bg="#FFFFFF")
    frame_entrada.pack(anchor="w", pady=(0, 12))

    lbl_pedir = tk.Label(
        frame_entrada,
        text="Ingresa una letra:",
        font=("Arial", 11),
        bg="#FFFFFF",
        fg="#1E293B"
    )
    lbl_pedir.pack(side=tk.LEFT, padx=(0, 8))

    entrada_letra = tk.Entry(
        frame_entrada,
        width=4,
        font=("Arial", 14, "bold"),
        justify="center",
        relief="solid",
        bd=1
    )
    entrada_letra.pack(side=tk.LEFT, padx=(0, 10))
    # Permite presionar la tecla Enter para enviar la letra
    entrada_letra.bind("<Return>", al_enviar_letra)

    btn_enviar = tk.Button(
        frame_entrada,
        text="Enviar",
        font=("Arial", 11, "bold"),
        bg="#2563EB",
        fg="#FFFFFF",
        activebackground="#1D4ED8",
        activeforeground="#FFFFFF",
        padx=16,
        pady=4,
        cursor="hand2",
        command=al_enviar_letra
    )
    btn_enviar.pack(side=tk.LEFT)

    # Mensaje de retroalimentación para el jugador
    lbl_mensaje = tk.Label(
        panel_izquierdo,
        text="",
        font=("Arial", 10, "bold"),
        bg="#FFFFFF",
        fg="#1D4ED8",
        wraplength=330,
        justify="left"
    )
    lbl_mensaje.pack(anchor="w", pady=(4, 16))

    # Botón para iniciar una nueva partida
    btn_reiniciar = tk.Button(
        panel_izquierdo,
        text="Jugar de nuevo",
        font=("Arial", 10, "bold"),
        bg="#E2E8F0",
        fg="#0F172A",
        activebackground="#CBD5E1",
        padx=14,
        pady=6,
        cursor="hand2",
        command=al_reiniciar_juego
    )
    btn_reiniciar.pack(anchor="w")

    # LADO DERECHO: DIBUJO DEL MUÑECO
    panel_derecho = tk.Frame(
        contenedor,
        bg="#FFFFFF",
        highlightthickness=1,
        highlightbackground="#CBD5E1",
        padx=12,
        pady=12
    )
    panel_derecho.pack(side=tk.RIGHT, fill=tk.Y)

    lbl_dibujo = tk.Label(
        panel_derecho,
        text="Estado del ahorcado",
        font=("Arial", 10, "bold"),
        bg="#FFFFFF",
        fg="#475569"
    )
    lbl_dibujo.pack(pady=(0, 8))

    canvas_ahorcado = tk.Canvas(
        panel_derecho,
        width=235,
        height=280,
        bg="#F8FAFC",
        highlightthickness=1,
        highlightbackground="#E2E8F0"
    )
    canvas_ahorcado.pack()

    # Iniciamos la primera partida y mostramos la ventana
    al_reiniciar_juego()
    ventana.mainloop()


if __name__ == "__main__":
    main()
