import requests
import streamlit as st
import streamlit.components.v1 as components
from fractions import Fraction

# 1. Configuración de página (siempre debe ser el primer comando de Streamlit)
st.set_page_config(
    page_title="Paso de decimal a fracción",
    page_icon="🔢",
    layout="centered"
)

# 2. Registro de visita en Google Sheets (mediante doGet)
WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbyfSY5MFOUImo15ketiKTAwMcuHc_pv0snYK_R7oda2l7CH8xeCG1apRLdSpohxDdgn/exec"
NOMBRE_APP = "Decimal a fracción"  # ⚠️ Usa el nombre exacto de la pestaña Resumen

if "visto" not in st.session_state:
    st.session_state["visto"] = True
    components.html(
        f"""
        <script>
        (function() {{
          const appName = "{NOMBRE_APP}";
          const storageKey = "visita_registrada_" + appName;

          function enviarVisita() {{
            if (document.visibilityState !== "visible") return;
            try {{
              if (window.top.sessionStorage.getItem(storageKey)) return;
              window.top.sessionStorage.setItem(storageKey, "1");
            }} catch (e) {{}}

            fetch("https://ipapi.co/json/")
              .then(res => res.json())
              .then(data => {{
                const lugar = [data.city, data.region, data.country_name].filter(Boolean).join(" - ") || "Desconocida";
                const url = "{WEBHOOK_URL}?pagina=" + encodeURIComponent(appName) + "&ubicacion=" + encodeURIComponent(lugar);
                fetch(url, {{ mode: "no-cors" }});
              }})
              .catch(() => {{
                const url = "{WEBHOOK_URL}?pagina=" + encodeURIComponent(appName) + "&ubicacion=No%20detectada";
                fetch(url, {{ mode: "no-cors" }});
              }});
          }}

          if (document.visibilityState === "visible") {{
            enviarVisita();
          }} else {{
            document.addEventListener("visibilitychange", enviarVisita, {{ once: true }});
          }}
        }})();
        </script>
        """,
        height=0,
    )

st.markdown("![Visitas](https://visitor-badge.laobi.icu/badge?page_id=jbmprofe.app_decimal_a_fraccion.py)")
# Muestra el logo centrado o con un ancho personalizado
st.image("logo_newton-salas.jpg", width=180)

st.title("Matemáticas para ESO")

st.title(":blue[Generador de Fracción Generatriz]")
st.markdown("### Convierte cualquier número decimal a su fracción generatriz paso a paso.")
st.markdown("#### :blue[Usa esta web para generar tus ejercicios:]")
st.markdown("#### resuélvelos primero a mano en tu cuaderno y comprueba aquí la solución al terminar.")
st.markdown("##### :red[Copia en tu cuaderno ➔ Resuelve a mano ➔ Comprueba el resultado aquí]")

# Listas auxiliares para el cálculo de denominadores
nueves_str = [str(9 * (10**i)) for i in range(9)]  # "9", "99", "999", ...
ceros_str = ['0' * (i + 1) for i in range(9)]       # "0", "00", "000", ...

# 1. Selector de tipo de número decimal
tipo_decimal = st.radio(
    "Selecciona el tipo de número decimal:",
    options=[
        "Decimal Exacto (E)",
        "Periódico Puro (P)",
        "Periódico Mixto (M)",
        "No periódico / irracional (N)"
    ],
    index=0
)

st.divider()

# --- CASO 1: DECIMAL EXACTO ---
if "Exacto" in tipo_decimal:
    st.subheader("Paso a fracción de un número decimal exacto")
    
    col1, col2 = st.columns(2)
    with col1:
        entera = st.text_input("Parte entera:", value="3")
    with col2:
        dec_exactos = st.text_input("Parte decimal:", value="75")

    if st.button("Calcular fracción", type="primary"):
        if dec_exactos.isdigit() and (entera.isdigit() or (entera.startswith('-') and entera[1:].isdigit())):
            exacto_str = f"{entera}.{dec_exactos}"
            num_decimales = len(dec_exactos)
            
            # Cálculo
            numerador = int(float(exacto_str) * (10**num_decimales))
            denominador = 10**num_decimales
            fraccion_red = Fraction(int(numerador), int(denominador))

            st.success(f"**Número dado:** ${exacto_str}$")
            
            st.write("### Procedimiento paso a paso:")
            st.write(f"1. Escribimos en el numerador el número sin coma y en el denominador la unidad seguida de {num_decimales} cero(s):")
            st.latex(rf"\frac{{{numerador}}}{{{denominador}}}")
            
            st.write("2. Simplificamos la fracción resultante:")
            st.latex(rf"\frac{{{numerador}}}{{{denominador}}} = \mathbf{{\frac{{{fraccion_red.numerator}}}{{{fraccion_red.denominator}}}}}")
        else:
            st.error("Por favor, introduce cifras numéricas válidas.")

# --- CASO 2: PERIÓDICO PURO ---
elif "Puro" in tipo_decimal:
    st.subheader("Paso a fracción de un número decimal periódico puro")
    
    col1, col2 = st.columns(2)
    with col1:
        entera = st.text_input("Parte entera:", value="2")
    with col2:
        decimales = st.text_input("Periodo (decimales que se repiten):", value="36")

    if st.button("Calcular fracción", type="primary"):
        if decimales.isdigit() and (entera.isdigit() or (entera.startswith('-') and entera[1:].isdigit())):
            num_decimales = len(decimales)
            periodico_str = f"{entera}.{decimales}{decimales}..."
            
            minuendo = int(entera + decimales)
            sustraendo = int(entera)
            numerador = minuendo - sustraendo
            denominador = int("9" * num_decimales)
            
            fraccion_red = Fraction(numerador, denominador)

            st.success(f"**Número dado:** ${entera}.({decimales}) = {periodico_str}$")
            
            st.write("### Procedimiento paso a paso:")
            st.write(f"- **Minuendo** (parte entera + periodo): `{minuendo}`")
            st.write(f"- **Sustraendo** (parte entera): `{sustraendo}`")
            st.write(f"- **Numerador:** ${minuendo} - {sustraendo} = {numerador}$")
            st.write(rf"- **Denominador:** Tantos 9 como cifras tenga el período ({num_decimales} cifra(s)) $\rightarrow$ {denominador}")
            
            st.latex(rf"\frac{{{numerador}}}{{{denominador}}} = \mathbf{{\frac{{{fraccion_red.numerator}}}{{{fraccion_red.denominator}}}}}")
        else:
            st.error("Por favor, introduce cifras numéricas válidas.")

# --- CASO 3: PERIÓDICO MIXTO ---
elif "Mixto" in tipo_decimal:
    st.subheader("Paso a fracción de un número decimal periódico mixto")
    
    entera = st.text_input("Parte entera:", value="1")
    col1, col2 = st.columns(2)
    with col1:
        no_periodica = st.text_input("Anteperiodo (decimales NO periódicos):", value="2")
    with col2:
        decimales = st.text_input("Periodo (decimales PERIÓDICOS):", value="3")

    if st.button("Calcular Fracción", type="primary"):
        if no_periodica.isdigit() and decimales.isdigit() and (entera.isdigit() or (entera.startswith('-') and entera[1:].isdigit())):
            len_decimales = len(decimales)
            len_no_periodica = len(no_periodica)

            periodico_str = f"{entera}.{no_periodica}{decimales}{decimales}..."
            
            minuendo = int(entera + no_periodica + decimales)
            sustraendo = int(entera + no_periodica)
            numerador = minuendo - sustraendo
            
            denominador_str = ("9" * len_decimales) + ("0" * len_no_periodica)
            denominador = int(denominador_str)
            
            fraccion_red = Fraction(numerador, denominador)

            st.success(f"**Número dado:** ${entera}.{no_periodica}({decimales}) = {periodico_str}$")
            
            st.write("### Procedimiento paso a paso:")
            st.write(f"- **Minuendo** (cifras hasta el primer periodo): `{minuendo}`")
            st.write(f"- **Sustraendo** (cifras hasta el anteperiodo): `{sustraendo}`")
            st.write(f"- **Numerador:** ${minuendo} - {sustraendo} = {numerador}$")
            st.write(rf"- **Denominador:** {len_decimales} nueve(s) por el periodo y {len_no_periodica} cero(s) por el anteperiodo $\rightarrow${denominador_str}")
            
            st.latex(rf"\frac{{{numerador}}}{{{denominador_str}}} = \mathbf{{\frac{{{fraccion_red.numerator}}}{{{fraccion_red.denominator}}}}}")
        else:
            st.error("Por favor, introduce cifras numéricas válidas.")

# --- CASO 4: NO PERIÓDICO ---
elif "No periódico" in tipo_decimal:
    st.subheader("Es un número decimal IRRACIONAL")
    st.warning("⚠️ Este tipo de números (como $\\pi$, $\\sqrt{2}$ o $e$) tienen infinitas cifras decimales no periódicas.")
    st.info("**Conclusión:** no se pueden expresar en forma de fracción. No son **números racionales**.")
