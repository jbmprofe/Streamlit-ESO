import requests
import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="Método de división rápida", layout="wide")

# Registro de visita en Google Sheets (mediante doGet)
WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbyfSY5MFOUImo15ketiKTAwMcuHc_pv0snYK_R7oda2l7CH8xeCG1apRLdSpohxDdgn/exec"
NOMBRE_APP = "División Trachtenberg"  # ⚠️ Usa el nombre exacto de la pestaña Resumen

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

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 3rem !important;
            padding-bottom: 1rem !important;
        }
        hr {
            margin-top: 0.45rem !important;
            margin-bottom: 0.65rem !important;
        }
        .paso-box {
            background-color: #f4f7fb;
            color: #0f172a !important;
            border-left: 5px solid #2b6cb0;
            padding: 13px 16px;
            border-radius: 8px;
            margin-bottom: 10px;
            font-size: 1.12rem;
            line-height: 1.5;
        }
        .cociente-panel {
            background-color: #e6fffa;
            border: 2px solid #2c7a7b;
            padding: 9px 12px;
            border-radius: 8px;
            margin-top: 10px;
            margin-bottom: 6px;
        }
        .cociente-titulo {
            font-size: 0.9rem;
            font-weight: 600;
            color: #234e52 !important;
            margin-bottom: 2px;
        }
        .cociente-valor {
            font-size: 1.5rem;
            font-weight: 700;
            color: #1d4044 !important;
            letter-spacing: 0.04em;
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
        }
        .tabla-mono-box {
            background-color: #ffffff;
            color: #0f172a !important;
            border: 2px solid #94a3b8;
            border-radius: 8px;
            padding: 10px 14px;
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace;
            font-size: 1.2rem;
            font-weight: 600;
            line-height: 1.5;
        }
        .tabla-fila {
            padding: 2px 6px;
            border-radius: 4px;
            border-bottom: 1px solid #e2e8f0;
            white-space: nowrap;
            color: #0f172a !important;
        }
        .tabla-fila:last-child {
            border-bottom: none;
        }
        .tabla-fila-elegida {
            background-color: #dcfce7;
            border-left: 4px solid #16a34a;
            font-weight: 800;
            color: #14532d !important;
        }
        .tabla-nota-cero {
            font-size: 0.88rem;
            color: #475569 !important;
            font-style: italic;
            font-weight: 400;
        }
        .guia-tabla-box {
            background-color: #f8fafc;
            color: #0f172a !important;
            border: 1px solid #cbd5e1;
            border-left: 5px solid #0f766e;
            border-radius: 10px;
            padding: 16px 20px;
            font-size: 1.08rem;
            line-height: 1.6;
        }
        label, .stTextInput label, .stSelectbox label {
            font-size: 1.02rem !important;
        }
        div[data-testid="stCodeBlock"] pre {
            padding: 10px 14px !important;
            margin-bottom: 0.4rem !important;
            font-size: 1.08rem !important;
            line-height: 1.38 !important;
        }

        /* --- Código de colores didáctico --- */
        .num-dividendo {
            color: #1d4ed8;
            font-weight: 800;
        }
        .num-cociente {
            color: #15803d;
            font-weight: 800;
        }
        .num-resto {
            color: #dc2626;
            font-weight: 800;
            font-size: 1.15em;
        }

        /* --- Pestañas más grandes y claras --- */
        button[data-baseweb="tab"] {
            font-size: 1.08rem !important;
            font-weight: 700 !important;
            padding: 0.55rem 1.1rem !important;
        }

        /* --- Botones más grandes y diferenciados por color --- */
        .stButton > button {
            font-size: 1.05rem !important;
            font-weight: 700 !important;
            padding: 0.45rem 0.95rem !important;
            border-radius: 9px !important;
            border-width: 2px !important;
            transition: transform 0.08s ease, filter 0.12s ease;
        }
        .stButton > button:hover:not(:disabled) {
            filter: brightness(0.97);
            transform: translateY(-1px);
        }

        /* 1. Paso anterior (azul suave) */
        .st-key-btn_paso_anterior button {
            background-color: #eff6ff !important;
            color: #1e40af !important;
            border-color: #3b82f6 !important;
        }

        /* 2. Paso siguiente (verde/turquesa destacado) */
        .st-key-btn_paso_siguiente button {
            background-color: #0f766e !important;
            color: #ffffff !important;
            border-color: #0f766e !important;
        }

        /* 3. Comprobar cifra (azul intenso) */
        .st-key-btn_comprobar button {
            background-color: #1d4ed8 !important;
            color: #ffffff !important;
            border-color: #1d4ed8 !important;
        }

        /* 4. Empezar de nuevo (ámbar/naranja) */
        .st-key-btn_reiniciar button {
            background-color: #fffbeb !important;
            color: #92400e !important;
            border-color: #d97706 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

EJERCICIOS_PREDEFINIDOS = {
    "Elige un ejemplo o escribe los tuyos": None,
    "Nivel 1 · Divisor de 1 cifra (486 ÷ 4)": (486, 4),
    "Nivel 2 · Divisor de 2 cifras (1350 ÷ 25)": (1350, 25),
    "Nivel 3 · Divisor de 2 cifras con resto (9472 ÷ 34)": (9472, 34),
    "Nivel 4 · División larga (27483624 ÷ 62)": (27483624, 62),
}


def calcular_pasos(dividendo: int, divisor: int):
    multiplos = [divisor * i for i in range(0, 11)]
    s_div = str(dividendo)
    len_div = len(str(divisor))

    if int(s_div[:len_div]) >= divisor:
        actual = int(s_div[:len_div])
        col_fin = len_div
    else:
        actual = int(s_div[: len_div + 1])
        col_fin = len_div + 1

    pasos = []
    cociente_digitos = []

    while True:
        max_mult = 0
        cifra_coc = 0
        for idx, mult in enumerate(multiplos):
            if mult <= actual:
                max_mult = mult
                cifra_coc = idx
            else:
                break

        diferencia = actual - max_mult
        cociente_digitos.append(str(cifra_coc))

        pasos.append(
            {
                "paso": len(pasos) + 1,
                "actual": actual,
                "max_mult": max_mult,
                "cifra_coc": cifra_coc,
                "diferencia": diferencia,
                "col_fin": col_fin,
                "cociente_parcial": "".join(cociente_digitos),
                "es_ultimo": col_fin >= len(s_div),
                "siguiente_digito": s_div[col_fin] if col_fin < len(s_div) else None,
            }
        )

        if col_fin >= len(s_div):
            break

        col_fin += 1
        actual = int(str(diferencia) + s_div[col_fin - 1])

    return multiplos, pasos, "".join(cociente_digitos), pasos[-1]["diferencia"]


def construir_escalera_texto(
    dividendo: int,
    pasos_anteriores: list[dict],
    paso_actual: dict | None = None,
    incluir_resta_actual: bool = False,
    mostrar_resto_final: bool = False,
) -> str:
    s_div = str(dividendo)
    total_cols = len(s_div)
    dividendo_espaciado = " ".join(s_div)

    cifras_coc = [p["cociente_parcial"][-1] for p in pasos_anteriores]
    if paso_actual is not None and incluir_resta_actual:
        cifras_coc.append(paso_actual["cociente_parcial"][-1])
    cociente_actual = " ".join(cifras_coc)

    def alinear(numero: int, col_1based: int) -> str:
        s_num = str(numero)
        pos_objetivo = (col_1based - 1) * 2
        inicio_str = pos_objetivo - (len(s_num) - 1)
        return (" " * max(0, inicio_str)) + s_num

    lineas = [f"Dividendo: {dividendo_espaciado}    |    Cociente: {cociente_actual}", ""]

    for i, p in enumerate(pasos_anteriores):
        col = p["col_fin"]
        if i > 0:
            lineas.append(alinear(p["actual"], col))
        lineas.append(alinear(p["max_mult"], col))

        ancho_sub = max(len(str(p["actual"])), len(str(p["max_mult"])))
        pos_fin_sub = (col - 1) * 2 + 1
        pos_ini_sub = pos_fin_sub - ancho_sub
        lineas.append((" " * max(0, pos_ini_sub)) + ("─" * ancho_sub))

    if paso_actual is not None:
        col = paso_actual["col_fin"]
        if len(pasos_anteriores) > 0:
            lineas.append(alinear(paso_actual["actual"], col))
        if incluir_resta_actual:
            lineas.append(alinear(paso_actual["max_mult"], col))
            ancho_sub = max(len(str(paso_actual["actual"])), len(str(paso_actual["max_mult"])))
            pos_fin_sub = (col - 1) * 2 + 1
            pos_ini_sub = pos_fin_sub - ancho_sub
            lineas.append((" " * max(0, pos_ini_sub)) + ("─" * ancho_sub))

    if mostrar_resto_final:
        if paso_actual is not None and incluir_resta_actual:
            resto = paso_actual["diferencia"]
            lineas.append(f"{alinear(resto, total_cols)}   <-- Resto final")
        elif pasos_anteriores:
            resto = pasos_anteriores[-1]["diferencia"]
            lineas.append(f"{alinear(resto, total_cols)}   <-- Resto final")

    return "\n".join(lineas)


def construir_tabla_html(divisor: int, multiplos: list[int], cifra_elegida: int | None) -> str:
    ancho_factor = 2
    ancho_mult = max(len(str(m)) for m in multiplos)
    filas_html = []

    for idx_m, mult in enumerate(multiplos):
        es_elegida = cifra_elegida is not None and idx_m == cifra_elegida
        clase_fila = "tabla-fila tabla-fila-elegida" if es_elegida else "tabla-fila"
        flecha = "  👈" if es_elegida else ""
        nota_cero = ' <span class="tabla-nota-cero">(no cabe)</span>' if idx_m == 0 else ""

        izq_txt = f"{str(idx_m).rjust(ancho_factor)} × {divisor}"
        der_txt = f"{str(mult).rjust(ancho_mult)}"
        filas_html.append(f'<div class="{clase_fila}">{izq_txt} = {der_txt}{flecha}{nota_cero}</div>')

    return f'<div class="tabla-mono-box">{"".join(filas_html)}</div>'


if "txt_dividendo" not in st.session_state:
    st.session_state.txt_dividendo = "1350"
if "txt_divisor" not in st.session_state:
    st.session_state.txt_divisor = "25"
if "seleccion_anterior" not in st.session_state:
    st.session_state.seleccion_anterior = "Elige un ejemplo o escribe los tuyos"

st.markdown("![Visitas](https://visitor-badge.laobi.icu/badge?page_id=app_trachtenberg_division_v10)")
st.image("logo_newton-salas.jpg", width=180)

st.markdown("### 🧮 Método sencillo de división")

with st.sidebar:
    st.header("1. Números de la división")
    seleccion = st.selectbox(
        "Ejemplos (opcional)",
        list(EJERCICIOS_PREDEFINIDOS.keys()),
        key="selector_ejemplo",
    )

    if seleccion != st.session_state.seleccion_anterior:
        st.session_state.seleccion_anterior = seleccion
        if EJERCICIOS_PREDEFINIDOS[seleccion] is not None:
            d_ej, s_ej = EJERCICIOS_PREDEFINIDOS[seleccion]
            st.session_state.txt_dividendo = str(d_ej)
            st.session_state.txt_divisor = str(s_ej)
            st.session_state.paso_actual = 1
            st.session_state.intento_comprobado = False

    txt_div = st.text_input(
        "Dividendo (número grande)",
        key="txt_dividendo",
        help="Escribe aquí el número que quieres dividir (por ejemplo: 1350).",
    )
    txt_dis = st.text_input(
        "Divisor (entre cuánto divides)",
        key="txt_divisor",
        help="Escribe aquí el divisor (por ejemplo: 25).",
    )

    st.divider()
    st.header("2. Ayuda")
    modo_practica = st.toggle("Probar antes de ver la solución", value=True)

    if st.button("Empezar de nuevo", use_container_width=True, key="btn_reiniciar"):
        st.session_state.paso_actual = 1
        st.session_state.intento_comprobado = False
        st.rerun()

tab_division, tab_como_tabla = st.tabs(["🧮 División paso a paso", "💡 Cómo calcular la tabla"])

with tab_como_tabla:
    st.markdown("#### ¿Cómo podemos calcular fácilmente la tabla de productos del divisor?")
    with st.container(border=True):
        st.markdown(
            """
Tomemos, por ejemplo, que el divisor sea **25**.

**1. Siempre es fácil calcular los tres primeros y el último de la tabla:**
- `25 × 0 = 0`
- `25 × 1 = 25`
- `25 × 2 = 50` *(el doble de 25)*
- `25 × 10 = 250` *(añadimos un 0 al final)*

**2. El siguiente paso es calcular los múltiplos de 2:**
- `25 × 4 = 100` *(el doble de `25 × 2`)*
- `25 × 8 = 200` *(el doble de `25 × 4`)*

**3. Ahora completamos con los múltiplos de 3:**
- `25 × 3 = 75` *(sumamos `25 × 2 + 25`)*
- `25 × 6 = 150` *(el doble de `25 × 3`)*
- `25 × 9 = 225` *(el triple de `25 × 3`, o `25 × 6 + 25 × 3`)*

**4. Ya solo nos falta calcular el producto por 5 y por 7:**
- `25 × 5 = 125` *(la mitad del producto por 10: la mitad de 250)*
- `25 × 7 = 175` *(lo puedes calcular sin multiplicar, porque es `25 × 6 + 25`)*

¡Y ya tenemos lista nuestra tabla del divisor!
            """
        )

with tab_division:
    limpio_div = txt_div.strip().replace(" ", "").replace(".", "")
    limpio_dis = txt_dis.strip().replace(" ", "").replace(".", "")

    if not (limpio_div.isdigit() and limpio_dis.isdigit()):
        st.warning("Escribe solo números enteros sin letras ni símbolos en **Dividendo** y **Divisor**.")
        st.stop()

    dividendo = int(limpio_div)
    divisor = int(limpio_dis)

    if dividendo < 10:
        st.warning("Escribe un **Dividendo** de al menos 2 cifras (10 o mayor).")
        st.stop()

    if divisor < 2 or divisor > 999:
        st.warning("Escribe un **Divisor** entre 2 y 999.")
        st.stop()

    multiplos, pasos, cociente_final, resto_final = calcular_pasos(dividendo, divisor)
    total_pasos = len(pasos)

    clave_ejercicio = f"{dividendo}-{divisor}"
    if st.session_state.get("clave_ejercicio") != clave_ejercicio:
        st.session_state.clave_ejercicio = clave_ejercicio
        st.session_state.paso_actual = 1
        st.session_state.intento_comprobado = False

    paso_idx = min(max(1, st.session_state.get("paso_actual", 1)), total_pasos)
    p_actual = pasos[paso_idx - 1]
    mostrando_explicacion_paso = (not modo_practica) or st.session_state.get("intento_comprobado", False)

    col_izq, col_der = st.columns([1.15, 2.25])

    if mostrando_explicacion_paso:
        cociente_visible_izq = p_actual["cociente_parcial"]
    elif paso_idx > 1:
        cociente_visible_izq = pasos[paso_idx - 2]["cociente_parcial"]
    else:
        cociente_visible_izq = "—"

    with col_izq:
        st.markdown(f"#### Tabla del {divisor}")
        st.caption("Busca el resultado mayor que **no se pase** (`0` si no cabe).")

        cifra_marcada = p_actual["cifra_coc"] if mostrando_explicacion_paso else None
        st.markdown(construir_tabla_html(divisor, multiplos, cifra_marcada), unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class="cociente-panel">
                <div class="cociente-titulo">Cociente hasta ahora</div>
                <div class="cociente-valor">{cociente_visible_izq}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_der:
        col_nav1, col_nav2, col_prog = st.columns([1.25, 1.25, 2.5])
        with col_nav1:
            if st.button("⬅️ Anterior", disabled=(paso_idx <= 1), use_container_width=True, key="btn_paso_anterior"):
                st.session_state.paso_actual = paso_idx - 1
                st.session_state.intento_comprobado = False
                st.rerun()
        with col_nav2:
            if st.button("Siguiente ➡️", disabled=(paso_idx >= total_pasos), use_container_width=True, key="btn_paso_siguiente"):
                st.session_state.paso_actual = paso_idx + 1
                st.session_state.intento_comprobado = False
                st.rerun()
        with col_prog:
            st.markdown(f"**Paso {paso_idx} de {total_pasos}**")
            st.progress(paso_idx / total_pasos)

        st.markdown(f"#### Paso {p_actual['paso']}")

        if not mostrando_explicacion_paso:
            with st.container(border=True):
                st.markdown(f"Toca dividir **{p_actual['actual']}** entre **{divisor}**.")
                st.markdown(
                    f"En la **tabla del {divisor}**, ¿qué número del 0 al 10 multiplicado por "
                    f"**{divisor}** se acerca más a **{p_actual['actual']}** sin pasarse?"
                )

            col_inp, col_chk, col_pista = st.columns([1.1, 1.2, 2.2])
            with col_inp:
                intento = st.number_input(
                    "Cifra del cociente",
                    min_value=0,
                    max_value=10,
                    value=0,
                    step=1,
                    key=f"intento_{p_actual['paso']}_{clave_ejercicio}",
                )
            with col_chk:
                st.markdown("<div style='height: 1.65rem;'></div>", unsafe_allow_html=True)
                if st.button("Comprobar", use_container_width=True, key="btn_comprobar"):
                    if intento == p_actual["cifra_coc"]:
                        st.session_state.intento_comprobado = True
                        st.toast("¡Bien hecho! Mira ahora cómo queda la resta.", icon="🎉")
                        st.rerun()
                    elif intento < p_actual["cifra_coc"]:
                        st.info(
                            f"Casi: `{intento}` × `{divisor}` = **`{intento * divisor}`** "
                            f"(menor que **{p_actual['actual']}**)."
                        )
                    else:
                        st.warning(
                            f"Te pasas: `{intento}` × `{divisor}` = **`{intento * divisor}`** "
                            f"(mayor que **{p_actual['actual']}**)."
                        )
            with col_pista:
                st.markdown("<div style='height: 1.65rem;'></div>", unsafe_allow_html=True)
                with st.expander("💡 Pista"):
                    st.markdown(
                        rf"Busca en la tabla del **{divisor}** el mayor resultado $\le$ **{p_actual['actual']}**."
                    )

            st.markdown("**División en marcha:**")
            escalera_txt = construir_escalera_texto(
                dividendo,
                pasos[: paso_idx - 1],
                p_actual,
                False,
                False,
            )
            st.code(escalera_txt, language="text")

        else:
            # 1. Explicación del paso actual (con HTML puro y código de colores)
            if p_actual["es_ultimo"]:
                texto_siguiente = (
                    f'Ya no quedan más cifras por bajar. El resto final es '
                    f'<span class="num-resto">{resto_final}</span>.'
                )
            else:
                siguiente_num = int(str(p_actual["diferencia"]) + p_actual["siguiente_digito"])
                texto_siguiente = (
                    f'Bajamos la siguiente cifra (<strong>{p_actual["siguiente_digito"]}</strong>) '
                    f'y formamos el <span class="num-dividendo">{siguiente_num}</span>.'
                )

            st.markdown(
                f"""
                <div class="paso-box">
                    <strong>1. Buscamos en la tabla del {divisor}:</strong> el mayor resultado que no pasa de 
                    <span class="num-dividendo">{p_actual['actual']}</span> es <strong>{p_actual['max_mult']}</strong> 
                    (<code>{p_actual['cifra_coc']} × {divisor}</code>). Escribimos <span class="num-cociente">{p_actual['cifra_coc']}</span> en el cociente.<br>
                    <strong>2. Restamos:</strong> <code>{p_actual['actual']} − {p_actual['max_mult']} = {p_actual['diferencia']}</code>.<br>
                    <strong>3. Siguiente paso:</strong> {texto_siguiente}
                </div>
                """,
                unsafe_allow_html=True,
            )

            # 2. Escalera actualizada con la resta y el resto si es el último paso
            st.markdown("**División en marcha:**")
            escalera_txt = construir_escalera_texto(
                dividendo,
                pasos[: paso_idx - 1],
                p_actual,
                True,
                p_actual["es_ultimo"],
            )
            st.code(escalera_txt, language="text")

            # 3. Resumen final al completar todos los pasos
            if p_actual["es_ultimo"]:
                st.success(
                    f"🎉 **¡División terminada!**  \n"
                    f"**{dividendo} ÷ {divisor}** da un cociente de **{cociente_final}** y un resto de **{resto_final}**  \n"
                    f"*(Comprobación: `{divisor} × {cociente_final} + {resto_final} = {dividendo}`)*"
                )
