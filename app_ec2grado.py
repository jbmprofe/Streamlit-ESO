import math
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
import base64

st.set_page_config(
    page_title="Ecuaciones de segundo grado",
    page_icon="📈",
    layout="centered"
)

st.markdown(
    """
    <style>
    /* ==========================================================================
       IMPORTAR FUENTES DE GOOGLE FONTS
       (Para usar Lexend, cambia Atkinson+Hyperlegible+Next por Lexend)
       ========================================================================== */
    @import url('https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible+Next:ital,wght@0,400..700;1,400..700&family=Roboto+Mono:wght@400;600&display=swap');

    /* Aplicar la fuente general sin tocar las fórmulas matemáticas de KaTeX */
    html, body, .stApp, .stMarkdown, button, input, label,
    [data-testid="stMetric"], [data-testid="stNumberInput"] {
        font-family: 'Atkinson Hyperlegible Next', sans-serif !important;
    }

    /* Fuente monoespaciada para código */
    code, pre, [data-testid="stCode"] code, [data-testid="stCode"] pre {
        font-family: 'Roboto Mono', monospace !important;
    }

    /* CSS para dejar un margen lateral cómodo y elegante */
    .block-container {
        max-width: 1150px;
        padding-top: 2rem;
    }

    /* Aumentar ligeramente el tamaño de los textos generales */
    .stMarkdown p {
        font-size: 1.15rem;
    }

    /* Etiquetas y campos de entrada a=, b=, c= */
    [data-testid="stNumberInput"] label p {
        font-size: 1.3rem !important;
        font-weight: 700 !important;
        color: #1e3a8a !important;
    }
    [data-testid="stNumberInput"] input {
        font-size: 1.25rem !important;
        font-weight: 600 !important;
    }

    /* Etiquetas de las métricas (Discriminante, Mínimo/Máximo, Soluciones) */
    [data-testid="stMetricLabel"] p {
        font-size: 1.15rem !important;
        font-weight: 700 !important;
        color: #1e293b !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 1.9rem !important;
        font-weight: 800 !important;
        color: #0f172a !important;
    }

    /* Contenedor de las pestañas */
    [data-testid="stTabs"] [data-baseweb="tab-list"] {
        gap: 10px;
        margin-bottom: 1rem;
        border-bottom: none;
    }

    /* Estilo base de cada pestaña */
    [data-testid="stTabs"] button[data-baseweb="tab"] {
        border-radius: 10px !important;
        padding: 10px 18px !important;
        border: 2px solid transparent !important;
        transition: all 0.2s ease-in-out;
    }
    [data-testid="stTabs"] button[data-baseweb="tab"] p {
        font-size: 1.12rem !important;
        font-weight: 700 !important;
    }

    /* Color pestaña 1: Demostración (Morado) */
    [data-testid="stTabs"] button[data-baseweb="tab"]:nth-child(1) {
        background-color: #f3e8ff;
        color: #6b21a8;
        border-color: #d8b4fe !important;
    }
    [data-testid="stTabs"] button[data-baseweb="tab"]:nth-child(1)[aria-selected="true"] {
        background-color: #7e22ce !important;
        color: #ffffff !important;
        border-color: #581c87 !important;
    }

    /* Color pestaña 2: Guía EduBlocks (Ámbar / Naranja) */
    [data-testid="stTabs"] button[data-baseweb="tab"]:nth-child(2) {
        background-color: #fef3c7;
        color: #92400e;
        border-color: #fcd34d !important;
    }
    [data-testid="stTabs"] button[data-baseweb="tab"]:nth-child(2)[aria-selected="true"] {
        background-color: #d97706 !important;
        color: #ffffff !important;
        border-color: #92400e !important;
    }

    /* Color pestaña 3: Parábola (Azul) */
    [data-testid="stTabs"] button[data-baseweb="tab"]:nth-child(3) {
        background-color: #dbeafe;
        color: #1e40af;
        border-color: #93c5fd !important;
    }
    [data-testid="stTabs"] button[data-baseweb="tab"]:nth-child(3)[aria-selected="true"] {
        background-color: #2563eb !important;
        color: #ffffff !important;
        border-color: #1e3a8a !important;
    }

    /* Color pestaña 4: Parábola y binomios (Verde) */
    [data-testid="stTabs"] button[data-baseweb="tab"]:nth-child(4) {
        background-color: #dcfce7;
        color: #166534;
        border-color: #86efac !important;
    }
    [data-testid="stTabs"] button[data-baseweb="tab"]:nth-child(4)[aria-selected="true"] {
        background-color: #16a34a !important;
        color: #ffffff !important;
        border-color: #14532d !important;
    }

    /* Ocultar la línea roja por defecto debajo de las pestañas */
    [data-testid="stTabs"] [data-baseweb="tab-highlight"] {
        background-color: transparent !important;
    }

    /* Recuadro grande y llamativo para la descomposición factorial */
    .caja-factorial {
        background-color: #dcfce7;
        border: 2px solid #22c55e;
        border-left: 8px solid #15803d;
        border-radius: 10px;
        padding: 16px 20px;
        margin: 14px 0 20px 0;
        color: #14532d;
        font-size: 1.35rem;
        font-weight: 600;
    }
    .caja-factorial strong {
        color: #052e16;
    }
    .caja-no-real {
        background-color: #fef3c7;
        border: 2px solid #f59e0b;
        border-left: 8px solid #b45309;
        border-radius: 10px;
        padding: 16px 20px;
        margin: 14px 0 20px 0;
        color: #78350f;
        font-size: 1.2rem;
        font-weight: 600;
    }
    /* Cambiar la fuente de letras y números dentro de KaTeX */
        .katex .mord,
        .katex .mbin,
        .katex .mrel,
        .katex .mpunct,
        .katex .text {
            font-family: 'Atkinson Hyperlegible Next', sans-serif !important;
        }

    /* Ajustar ligeramente el tamaño de las fórmulas para igualarlo al texto */
        .katex {
            font-size: 1.05em !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# CABECERA CON LOGO Y TÍTULO
# ==============================================================================
col_logo, col_titulo = st.columns([1.2, 3.8], vertical_alignment="center")
with col_logo:
    st.image("img/logo_newton-salas.jpg", width=160)
    st.markdown("![Visitas](https://visitor-badge.laobi.icu/badge?page_id=app_ec2grado)")
with col_titulo:
    st.markdown(
        '<h1 style="margin-bottom: 0; color: #1e3a8a; font-size: 2.35rem;">Ecuación de segundo grado</h1>',
        unsafe_allow_html=True,
    )
    st.markdown(
            '<p style="margin-top: 4px; color: #475569; font-size: 1.15rem;">'
            'Explora, comprende y resuelve paso a paso <i>ax</i><sup>2</sup> + <i>bx</i> + <i>c</i> = 0'
            '</p>',
            unsafe_allow_html=True,
        )

st.divider()

# ==============================================================================
# ENTRADA DE COEFICIENTES
# ==============================================================================
st.markdown("### 1. Escribe los coeficientes")
col1, col2, col3 = st.columns(3)
with col1, st.container(border=True):
    a = st.number_input("a =", value=1.0, step=0.5, format="%g")
with col2, st.container(border=True):
    b = st.number_input("b =", value=-4.0, step=0.5, format="%g")
with col3, st.container(border=True):
    c = st.number_input("c =", value=3.0, step=0.5, format="%g")

if a == 0:
    st.warning("⚠️ No es una ecuación de segundo grado (el coeficiente **a** no puede ser 0).")
    st.stop()

# Cálculo del discriminante y el vértice
radicando = b**2 - 4 * a * c
vertice_x = -b / (2 * a)
vertice_y = a * vertice_x**2 + b * vertice_x + c
# Clasificación de soluciones y cálculo del rango horizontal
if radicando < 0:
    x_min, x_max = vertice_x - 5, vertice_x + 5
    soluciones = []
elif radicando == 0:
    x1 = vertice_x
    x_min, x_max = x1 - 5, x1 + 5
    soluciones = [x1]
else:
    x1 = (-b - math.sqrt(radicando)) / (2 * a)
    x2 = (-b + math.sqrt(radicando)) / (2 * a)
    margen = max(abs(x2 - x1) * 0.5, 2)
    x_min, x_max = min(x1, x2) - margen, max(x1, x2) + margen
    soluciones = sorted([x1, x2])

ecuacion = f"y = {a:g}x² {'+' if b >= 0 else '-'} {abs(b):g}x {'+' if c >= 0 else '-'} {abs(c):g}"
ecuacion_latex = (
    f"{a:g}x^2 {'+' if b >= 0 else '-'} {abs(b):g}x {'+' if c >= 0 else '-'} {abs(c):g} = 0"
)

# Formato con paréntesis para números negativos en LaTeX
b_txt = f"({b:g})" if b < 0 else f"{b:g}"
a_txt = f"({a:g})" if a < 0 else f"{a:g}"
c_txt = f"({c:g})" if c < 0 else f"{c:g}"

with st.container(border=True):
    st.markdown(f"**Ecuación:** ${ecuacion_latex}$")
    st.markdown(
        f"**Calculamos el discriminante:** "
        f"$D = b^2 - 4ac = {b_txt}^2 - 4 \\cdot {a_txt} \\cdot {c_txt} = {radicando:.4g}$"
    )

    if a > 0:
        tipo_extremo = "Mínimo"
        st.markdown(
            f"Como $a = {a:g} > 0$, la curva tiene un **punto mínimo** y las ramas hacia arriba.\n\n"
            f"- Coordenada $x$ del mínimo: "
            f"$x = \\frac{{-b}}{{2a}} = \\frac{{-({b:g})}}{{2 \\cdot {a_txt}}} = {vertice_x:.2f}$\n"
            f"- Coordenada $y$ del mínimo: "
            f"$y = {vertice_y:.2f}$"
        )
    else:
        tipo_extremo = "Máximo"
        st.markdown(
            f"Como $a = {a:g} < 0$, la curva tiene un **punto máximo** y las ramas hacia abajo.\n\n"
            f"- Coordenada $x$ del máximo: "
            f"$x = \\frac{{-b}}{{2a}} = \\frac{{-({b:g})}}{{2 \\cdot {a_txt}}} = {vertice_x:.2f}$\n"
            f"- Coordenada $y$ del máximo: "
            f"$y = {vertice_y:.2f}$"
        )
# ==============================================================================
# RESUMEN DE RESULTADOS (ANÁLISIS ALGEBRAICO)
# ==============================================================================
st.markdown("### 2. Análisis algebraico")
m1, m2, m3 = st.columns(3)
with m1, st.container(border=True):
    st.metric("Discriminante (b² - 4ac)", f"{radicando:.4g}")
with m2, st.container(border=True):
    st.metric(tipo_extremo, f"({vertice_x:.2f}, {vertice_y:.2f})")
with m3, st.container(border=True):
    if len(soluciones) == 0:
        st.metric("Soluciones reales", "Ninguna")
    elif len(soluciones) == 1:
        st.metric("Solución doble", f"x = {soluciones[0]:.4g}")
    else:
        st.metric("Dos soluciones", f"x₁ = {soluciones[0]:.4g}, x₂ = {soluciones[1]:.4g}")

# Descomposición factorial con fuente grande y destacada
coef_a = f"{a:g} · " if a != 1 else ""
if len(soluciones) == 2:
    s1 = "-" if soluciones[0] >= 0 else "+"
    s2 = "-" if soluciones[1] >= 0 else "+"
    expresion = f"{coef_a}(x {s1} {abs(soluciones[0]):g})(x {s2} {abs(soluciones[1]):g})"
    st.markdown(
        f'<div class="caja-factorial">✅ <strong>Descomposición factorial:</strong> &nbsp; {expresion}</div>',
        unsafe_allow_html=True,
    )
elif len(soluciones) == 1:
    s1 = "-" if soluciones[0] >= 0 else "+"
    expresion = f"{coef_a}(x {s1} {abs(soluciones[0]):g})²"
    st.markdown(
        f'<div class="caja-factorial">✅ <strong>Descomposición factorial (solución doble):</strong> &nbsp; {expresion}</div>',
        unsafe_allow_html=True,
    )
else:
    st.markdown(
        '<div class="caja-no-real">ℹ️ No tiene soluciones reales, por lo que no se puede descomponer en binomios reales.</div>',
        unsafe_allow_html=True,
    )

# ==============================================================================
# PESTAÑAS EN EL NUEVO ORDEN
# ==============================================================================
tab_demo, tab_edublocks, tab_parabola, tab_binomios = st.tabs([
    "📘 Demostración",
    "🧩 Guía EduBlocks",
    "📈 Parábola",
    "✂️ Parábola y binomios lineales",
])

x_puntos = np.linspace(x_min, x_max, 400)
y_parabola = a * x_puntos**2 + b * x_puntos + c

# ==============================================================================
# PESTAÑA 1: DEMOSTRACIÓN (MÉTODO HINDÚ)
# ==============================================================================
with tab_demo:
    st.markdown(
        '<h3 style="white-space: nowrap; font-size: 1.45rem; color: #581c87;">¿De dónde sale la fórmula de la ecuación de segundo grado?</h3>',
        unsafe_allow_html=True,
    )
    st.markdown(
        "La fórmula para resolver una ecuación de segundo grado se puede demostrar de varias maneras. "
        "La demostración que se muestra aquí es más fácil que otras porque se **evita trabajar con fracciones hasta el último paso**."
    )

    st.markdown("Partimos de la ecuación general (con $a \\neq 0$):")
    st.latex(r"ax^2 + bx + c = 0")

    st.markdown("**1. Pasamos $c$ al otro miembro:**")
    st.latex(r"ax^2 + bx = -c")

    st.markdown("**2. Multiplicamos toda la ecuación por $4a$** *(para fabricar un cuadrado perfecto sin fracciones)*:")
    st.latex(r"4a^2x^2 + 4abx = -4ac")

    st.markdown("**3. Sumamos $b^2$ en ambos miembros:**")
    st.latex(r"4a^2x^2 + 4abx + b^2 = b^2 - 4ac")

    st.markdown("**4. Reconocemos el cuadrado de una suma en el lado izquierdo** $(2ax + b)^2 = 4a^2x^2 + 4abx + b^2$:")
    st.latex(r"(2ax + b)^2 = b^2 - 4ac")

    st.markdown("**5. Sacamos la raíz cuadrada en ambos lados** (recordando el signo $\\pm$):")
    st.latex(r"2ax + b = \pm\sqrt{b^2 - 4ac}")

    st.markdown("**6. Despejamos $x$** (restamos $b$ y dividimos entre $2a$):")
    st.latex(r"x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}")

    st.info(
        "💡 **Tip:** El número que queda dentro de la raíz, $b^2 - 4ac$, se llama **discriminante**, $D$.\n\n"
        "- Si $D$ es negativo ($D < 0$), la ecuación no tiene solución real.\n"
        "- Si $D = 0$, la ecuación tiene una solución doble.\n"
        "- Si $D > 0$, la ecuación tiene dos soluciones reales."
    )

    st.markdown("#### Ejemplos")
    c1, c2, c3 = st.columns(3)

    with c1, st.container(border=True):
        st.markdown("**$D < 0$** *(sin solución real)*")
        st.latex(r"x^2 + 2x + 3 = 0")
        st.caption("a = 1, b = 2, c = 3")
        st.markdown("**$D = b^2 - 4ac = -8$**")
        st.markdown("Sin soluciones reales")
        st.image(
            "img/ec2grad_Dnegativo.png",
            caption="D < 0: no corta al eje X",
            use_container_width=True,
        )

    with c2, st.container(border=True):
        st.markdown("**$D = 0$** *(solución doble)*")
        st.latex(r"x^2 - 4x + 4 = 0")
        st.caption("a = 1, b = -4, c = 4")
        st.markdown("**$D = b^2 - 4ac = 0$**")
        st.markdown("Solución doble: **x = 2**")
        st.image(
            "img/ec2grad_Dcero.png",
            caption="D = 0: toca en un punto",
            use_container_width=True,
        )

    with c3, st.container(border=True):
        st.markdown("**$D > 0$** *(dos soluciones)*")
        st.latex(r"2x^2 - 3x - 2 = 0")
        st.caption("a = 2, b = -3, c = -2")
        st.markdown("**$D = b^2 - 4ac = 25$**")
        st.markdown("Soluciones: **x₁ = -1/2, x₂ = 2**")
        st.image(
            "img/ec2grad_Dpositivo.png",
            caption="D > 0: corta en dos puntos",
            use_container_width=True,
        )

# ==============================================================================
# PESTAÑA 2: GUÍA EDUBLOCKS
# ==============================================================================
with tab_edublocks:
    st.markdown(
        '<h3 style="color: #92400e;">Estructura paso a paso en EduBlocks</h3>',
        unsafe_allow_html=True,
    )

    col_texto, col_img = st.columns([1.6, 1], vertical_alignment="top")

    with col_texto:
        st.markdown(
            "Sigue este orden para construir el programa en bloques y comprobar que "
            "produce los mismos resultados que la aplicación:"
        )

        st.markdown("#### 1. Importaciones y entrada de datos")
        st.code(
            "import math\n\n"
            "a = float(input('a = '))\n"
            "b = float(input('b = '))\n"
            "c = float(input('c = '))",
            language="python"
        )

        st.markdown("#### 2. Comprobar que es de segundo grado (`if / else`)")
        st.code(
            "if a == 0:\n"
            "    print('No es una ecuación de segundo grado')\n"
            "else:\n"
            "    radicando = b**2 - 4*a*c\n"
            "    vertice_x = -b / (2*a)\n"
            "    vertice_y = a*vertice_x**2 + b*vertice_x + c",
            language="python"
        )

        st.markdown("#### 3. Utilizar `if / elif / else` para clasificar las soluciones")
        st.code(
            "    if radicando < 0:\n"
            "        print('No tiene soluciones reales')\n"
            "    elif radicando == 0:\n"
            "        x1 = vertice_x\n"
            "        print('Solución doble: x =', x1)\n"
            "    else:\n"
            "        x1 = (-b - math.sqrt(radicando)) / (2*a)\n"
            "        x2 = (-b + math.sqrt(radicando)) / (2*a)\n"
            "        print('Dos soluciones:', x1, 'y', x2)",
            language="python"
        )

        st.markdown("#### 4. Comprobar con los valores actuales")
        st.info(
            f"Si introduces en EduBlocks `a = {a:g}`, `b = {b:g}` y `c = {c:g}`, "
            f"tu programa deberá calcular:\n\n"
            f"- **radicando** = `{radicando:.4g}`\n"
            f"- **vertice_x** = `{vertice_x:.2f}`, **vertice_y** = `{vertice_y:.2f}`"
        )

    with col_img:
        url_edublocks = "https://app.edublocks.org/project/new?name=Restless+Wood&mode=python&type=blocks" # enlace a la web de Edublocks
        url_proyecto = "https://app.edublocks.org/project/aMEwYxfISUM1M73ZEs6JEccEPs62/9gBrL5iuVvCGZKR1ZF1w" # el enlace real a app_ec2grado.py

        with open("img/ec2grad_edublocks_mini.png", "rb") as f:
            img_base64 = base64.b64encode(f.read()).decode("utf-8")

        st.link_button(
                "🧩 Abrir proyecto en EduBlocks",
                url_proyecto,
                use_container_width=True,
            )

        st.markdown(
                f'''
                <a href="{url_edublocks}" target="_blank" style="display: block; line-height: 0; margin-top: 8px;" title="Haz clic para abrir la web de EduBlocks">
                    <img src="data:image/png;base64,{img_base64}"
                         style="width: 100%; height: auto; display: block; object-fit: contain; object-position: top; border-radius: 8px; border: 1px solid #cbd5e1; cursor: pointer;" />
                </a>
                <p style="text-align: center; font-size: 0.9rem; color: #64748b; margin-top: 6px; margin-bottom: 10px;">
                    Haz clic en la imagen para abrir la web de EduBlocks
                </p>
                ''',
                unsafe_allow_html=True,
            )

        st.link_button(
            "🧩 Abrir proyecto en EduBlocks",
            url_proyecto,
            use_container_width=True,
        )

# ==============================================================================
# PESTAÑA 3: PARÁBOLA
# ==============================================================================
with tab_parabola:
    fig1, ax1 = plt.subplots(figsize=(8, 5.5))
    ax1.grid(True, linestyle="-", color="#e2e8f0", linewidth=0.8)
    ax1.set_axisbelow(True)
    ax1.plot(x_puntos, y_parabola, color="#2563eb", linewidth=2.5, label=ecuacion)
    ax1.axhline(0, color="#1e293b", linewidth=1.2)
    ax1.axvline(0, color="#1e293b", linewidth=1.2)
    ax1.axvline(
        vertice_x, color="#64748b", linestyle="--", linewidth=1, alpha=0.8,
        label=f"Eje de simetría (x = {vertice_x:.2f})"
    )
    ax1.scatter(
        [vertice_x], [vertice_y], color="#f59e0b", zorder=5, s=70,
        label=f"Vértice ({vertice_x:.2f}, {vertice_y:.2f})"
    )
    if soluciones:
        ax1.scatter(
            soluciones, [0] * len(soluciones), color="#dc2626", zorder=6, s=90,
            label="Soluciones reales"
        )
        for sol in soluciones:
            ax1.annotate(
                f"({sol:.2f}, 0)", xy=(sol, 0), xytext=(0, 12),
                textcoords="offset points", ha="center",
                fontsize=9.5, fontweight="bold", color="#b91c1c"
            )
    ax1.set_title(f"Representación gráfica de {ecuacion}", fontsize=13, fontweight="bold", pad=12)
    ax1.set_xlabel("x", fontsize=11)
    ax1.set_ylabel("y", fontsize=11)
    ax1.legend(loc="best", frameon=True)
    plt.tight_layout()
    st.pyplot(fig1)

# ==============================================================================
# PESTAÑA 4: PARÁBOLA Y BINOMIOS LINEALES
# ==============================================================================
with tab_binomios:
    if len(soluciones) == 0:
        st.info("La ecuación original no tiene raíces reales, por lo que no hay rectas reales que graficar.")
    else:
        fig2, ax2 = plt.subplots(figsize=(8.5, 6))
        ax2.grid(True, linestyle="-", color="#e2e8f0", linewidth=0.8)
        ax2.set_axisbelow(True)
        ax2.plot(x_puntos, y_parabola, color="#2563eb", linewidth=2.5, label=f"Parábola: {ecuacion}")

        if len(soluciones) == 2:
            x1, x2 = soluciones[0], soluciones[1]
            s1 = "-" if x1 >= 0 else "+"
            s2 = "-" if x2 >= 0 else "+"
            ax2.plot(
                x_puntos, x_puntos - x1, color="#10b981", linewidth=1.8, linestyle="--",
                label=f"Binomio 1: y = x {s1} {abs(x1):g}"
            )
            ax2.plot(
                x_puntos, x_puntos - x2, color="#8b5cf6", linewidth=1.8, linestyle="-.",
                label=f"Binomio 2: y = x {s2} {abs(x2):g}"
            )
        else:
            x1 = soluciones[0]
            s1 = "-" if x1 >= 0 else "+"
            ax2.plot(
                x_puntos, x_puntos - x1, color="#10b981", linewidth=1.8, linestyle="--",
                label=f"Binomio único: y = x {s1} {abs(x1):g}"
            )

        ax2.axhline(0, color="#1e293b", linewidth=1.2)
        ax2.axvline(0, color="#1e293b", linewidth=1.2)
        ax2.scatter(
            [vertice_x], [vertice_y], color="#f59e0b", zorder=5, s=70,
            label=f"Vértice ({vertice_x:.2f}, {vertice_y:.2f})"
        )
        ax2.scatter(
            soluciones, [0] * len(soluciones), color="#dc2626", zorder=6, s=90,
            label="Puntos de corte (Soluciones)"
        )
        for sol in soluciones:
            ax2.annotate(
                f"({sol:.2f}, 0)", xy=(sol, 0), xytext=(0, 10),
                textcoords="offset points", ha="center",
                fontsize=9, fontweight="bold", color="#b91c1c"
            )
        ax2.set_title("Parábola y las rectas de sus binomios lineales", fontsize=13, fontweight="bold", pad=12)
        ax2.set_xlabel("x", fontsize=11)
        ax2.set_ylabel("y", fontsize=11)
        ax2.legend(loc="best", frameon=True)
        plt.tight_layout()
        st.pyplot(fig2)
