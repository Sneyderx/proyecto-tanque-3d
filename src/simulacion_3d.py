import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button
import tkinter as tk

def abrir_documentacion(volumen_analitico, R):
    """Crea la ventana flotante de Tkinter sin interferir con Matplotlib"""

    ventana_doc = tk.Toplevel()
    ventana_doc.title("Documentación Técnica y Planteamiento del Problema")
    ventana_doc.geometry("750x650")
    ventana_doc.configure(bg="#F4F6F9")
    ventana_doc.resizable(False, False)

    ventana_doc.attributes('-topmost', True)

    canvas = tk.Canvas(
        ventana_doc,
        bg="#F4F6F9",
        highlightthickness=0
    )

    scrollbar = tk.Scrollbar(
        ventana_doc,
        orient="vertical",
        command=canvas.yview
    )

    scrollable_frame = tk.Frame(canvas, bg="#F4F6F9")

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    canvas.create_window(
        (0, 0),
        window=scrollable_frame,
        anchor="nw"
    )

    canvas.configure(yscrollcommand=scrollbar.set)

    tk.Label(
        scrollable_frame,
        text="DOCUMENTACIÓN OFICIAL DEL SISTEMA",
        font=("Arial", 14, "bold"),
        fg="#0A2540",
        bg="#F4F6F9"
    ).pack(pady=10)

    def crear_seccion(titulo, contenido):

        frame = tk.LabelFrame(
            scrollable_frame,
            text=f" {titulo} ",
            font=("Arial", 11, "bold"),
            fg="#6000E6",
            bg="white",
            bd=1,
            relief="solid",
            padx=10,
            pady=10
        )

        frame.pack(fill="x", padx=20, pady=8)

        texto = tk.Label(
            frame,
            text=contenido,
            font=(
                "Courier New"
                if "1." in contenido or "import" in contenido
                else "Arial",
                10
            ),
            justify="left",
            bg="white",
            fg="#333333",
            wraplength=660
        )

        texto.pack(anchor="w")

    enunciado_txt = (
        "Se requiere diseñar y simular el comportamiento hidráulico de un tanque cilíndrico de "
        f"almacenamiento de agua con radio base R = {R} metros. Debido a la sedimentación y fallas en "
        "la fundición, la base real (fondo) presenta irregularidades topográficas descritas por la "
        "función multivariable z = 5 + 0.5*sin(x)*cos(y).\n\n"
        "El objetivo es determinar analíticamente el volumen útil total del contenedor y desarrollar "
        "una interfaz gráfica interactiva en 3D que modele el proceso dinámico de llenado, garantizando "
        "la precisión en el cálculo para calibrar sensores de nivel industriales."
    )

    crear_seccion(
        "1. ENUNCIADO DEL PROBLEMA",
        enunciado_txt
    )

    info_txt = (
        f"• Geometría del contenedor: Región cilíndrica acotada lateralmente por x² + y² = {R**2} (Radio = {R} m).\n"
        "• Límite Inferior (Fondo irregular): z_min = f(x,y) = 5 + 0.5*sin(x)*cos(y) m.\n"
        "• Límite Superior de Operación (Nivel Máximo Seguro): z_max = 5.8 m.\n"
        "• Área de la sección transversal (Base circular D): A = π * R² = 12.5664 m².\n"
        "• Altura nominal promedio de diseño del volumen útil analizado: h = 5.0 m."
    )

    crear_seccion(
        "2. INFORMACIÓN CRÍTICA DE INGENIERÍA",
        info_txt
    )

    librerias_txt = (
        "import numpy as np         -> Procesamiento numérico matricial y mallas discretas 3D.\n"
        "import matplotlib.pyplot  -> Motor gráfico principal para renderizado tridimensional.\n"
        "from matplotlib.animation -> Control del bucle dinámico del llenado de fluido.\n"
        "from matplotlib.widgets   -> Botones interactivos.\n"
        "import tkinter as tk      -> Interfaz gráfica de usuario."
    )

    crear_seccion(
        "3. ARQUITECTURA DE SOFTWARE (LIBRERÍAS)",
        librerias_txt
    )

    modelo_txt = (
        "Planteamiento formal mediante integrales dobles iteradas en coordenadas polares:\n"
        "V = Integral_D [ f(x, y) ] dA\n"
        "Pasando a coordenadas polares (dA = r dr dθ):\n"
        f"V = ∫₀²π ∫₀^{R} [ 5 + 0.5*sin(r*cos(θ))*cos(r*sin(θ)) ] * r dr dθ\n\n"
        "Solución Analítica por Principio de Simetría:\n"
        "Las oscilaciones periódicas del fondo irregular cancelan netamente su aporte sobre la región circular.\n"
        f"Volumen total aproximado = {volumen_analitico:.4f} m³"
    )

    crear_seccion(
        "4. MODELO MATEMÁTICO INTEGRAL",
        modelo_txt
    )

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    tk.Button(
        scrollable_frame,
        text="Entendido / Cerrar Documentación",
        font=("Arial", 10, "bold"),
        bg="#0A2540",
        fg="white",
        bd=0,
        padx=20,
        pady=8,
        cursor="hand2",
        command=ventana_doc.destroy
    ).pack(pady=15)


def ejecutar_simulacion(X, Y, Z_fondo, volumen_analitico, R):

    root = tk.Tk()
    root.withdraw()
    root.update()

    fig = plt.figure(
        figsize=(15, 8),
        facecolor='#f5f5f5'
    )

    fig.suptitle(
        "UNIVERSIDAD SIMÓN BOLÍVAR - CÚCUTA\n"
        "Departamento de Ciencias Básicas • Proyecto de Ingeniería",
        fontsize=13,
        fontweight='bold',
        color='#0A2540',
        y=0.96
    )

    ax1 = fig.add_subplot(
        121,
        projection='3d',
        facecolor='#f5f5f5'
    )

    ax1.set_title(
        "Geometría Estática del Fondo Irregular",
        pad=15,
        fontsize=11,
        fontweight='bold',
        color='#333333'
    )

    ax1.plot_surface(
        X, Y, Z_fondo,
        cmap='terrain',
        edgecolor='none',
        alpha=0.85,
        rstride=2,
        cstride=2
    )

    ax1.set_xlim(-R, R)
    ax1.set_ylim(-R, R)
    ax1.set_zlim(0, 6)
    ax1.view_init(elev=25, azim=-45)

    ax2 = fig.add_subplot(
        122,
        projection='3d',
        facecolor='#f5f5f5'
    )

    ax2.set_title(
        "Simulación Hidráulica Dinámica en Tiempo Real",
        pad=15,
        fontsize=11,
        fontweight='bold',
        color='#333333'
    )

    ax2.plot_surface(
        X, Y, Z_fondo,
        cmap='bone',
        alpha=0.4,
        edgecolor='none',
        rstride=5,
        cstride=5
    )

    ax2.set_xlim(-R, R)
    ax2.set_ylim(-R, R)
    ax2.set_zlim(0, 6)
    ax2.view_init(elev=25, azim=-45)

    agua_surf = [
        ax2.plot_surface(
            X, Y, np.full_like(X, 3.5),
            color='#00A8E8',
            alpha=0.5,
            edgecolor='none',
            rstride=4,
            cstride=4
        )
    ]

    txt_estado = ax2.text2D(
        0.05, 0.95, "",
        transform=ax2.transAxes,
        fontsize=10,
        fontweight='bold',
        color='darkblue',
        bbox=dict(
            boxstyle='round,pad=0.3',
            facecolor='white',
            alpha=0.8,
            edgecolor='none'
        )
    )

    niveles = np.linspace(3.5, 5.8, 40)


    def actualizar(frame):
        nivel_agua = frame
        
        Z_agua = np.where(nivel_agua > Z_fondo, nivel_agua, Z_fondo)
        porcentaje = ((nivel_agua - 3.5) / (5.8 - 3.5)) * 100

        if agua_surf[0] is not None:
            try:
                agua_surf[0].remove()
            except Exception:
                pass

        agua_surf[0] = ax2.plot_surface(
            X, Y, Z_agua,
            color='#00A8E8',
            alpha=0.6,
            edgecolor='none',
            rstride=4,
            cstride=4
        )

        txt_estado.set_text(
            f"Nivel del agua: {nivel_agua:.2f} m\n"
            f"Capacidad: {porcentaje:.1f}%"
        )

        return agua_surf


    global ani

    ani = FuncAnimation(
        fig,
        actualizar,
        frames=niveles,
        interval=70,
        repeat=True,
        cache_frame_data=False
    )


    texto_rubrica = (
        r"$\bf{DESARROLLO\ MATEM\acute{A}TICO}$" + "\n\n"
        r"$V = \int_{0}^{2\pi} \int_{0}^{" + str(R) +
        r"} \left[ 5 + 0.5 \cdot \sin(r\cos\theta)\cos(r\sin\theta) \right] \, r \, dr \, d\theta$"
    )

    fig.text(
        0.04,
        0.08,
        texto_rubrica,
        fontsize=9.5,
        fontfamily='serif',
        color='#1A1A1A',
        bbox=dict(
            boxstyle='round,pad=0.6',
            facecolor='#FFFFE0',
            alpha=0.95,
            edgecolor="#6000E6",
            linewidth=1.2
        )
    )


    ax_boton = plt.axes([0.41, 0.015, 0.18, 0.04])

    btn_doc = Button(
        ax_boton,
        'Ver Enunciado y Documentación',
        color='#0A2540',
        hovercolor='#6000E6'
    )

    btn_doc.label.set_color('white')
    btn_doc.label.set_fontsize(9)
    btn_doc.label.set_weight('bold')

    btn_doc.on_clicked(
        lambda event: abrir_documentacion(
            volumen_analitico,
            R
        )
    )

    # =========================
    # ETIQUETAS
    # =========================
    for ax in [ax1, ax2]:
        ax.set_xlabel('Eje X (m)', fontsize=9, color='#555555')
        ax.set_ylabel('Eje Y (m)', fontsize=9, color='#555555')
        ax.set_zlabel('Altura Z (m)', fontsize=9, color='#555555')

    plt.tight_layout(rect=[0, 0.26, 1, 0.93])
    plt.show()