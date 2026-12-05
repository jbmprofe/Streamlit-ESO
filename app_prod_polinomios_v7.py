import random
import requests
import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Multiplicación de Polinomios por Cuadrícula (ESO)",
    layout="centered",
)

# Registro de visita en Google Sheets (mediante doGet)
WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbyfSY5MFOUImo15ketiKTAwMcuHc_pv0snYK_R7oda2l7CH8xeCG1apRLdSpohxDdgn/exec"
NOMBRE_APP = "Producto de polinomios"  # ⚠️ Usa el nombre exacto de la pestaña Resumen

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

st.markdown("![Visitas](https://visitor-badge.laobi.icu/badge?page_id=jbmprofe.app_prod_polinomios_v7.py)")
st.image("logo_newton-salas.jpg", width=180)


def titulo_nivel_1(texto: str) -> None:
    """Inserta un cambio de página antes de cada título de nivel 1."""
    st.markdown('<div class="salto-pagina-h1"></div>', unsafe_allow_html=True)
    st.title(texto)


def multiplicar_polinomios_cuadricula(
    fila_p: list[float], col_q: list[float]
) -> tuple[list[list[float]], list[float]]:
    q = [fila[0] for fila in col_q]
    p = fila_p

    num_filas = len(q)
    num_cols = len(p)

    tabla = [[q[i] * p[j] for j in range(num_cols)] for i in range(num_filas)]

    num_diagonales = num_filas + num_cols - 1
    resultado = [0.0] * num_diagonales

    for i in range(num_filas):
        for j in range(num_cols):
            resultado[i + j] += tabla[i][j]

    return tabla, resultado


def formatear_polinomio(coeffs: list[float]) -> str:
    grado_max = len(coeffs) - 1
    terminos = []

    for idx, c in enumerate(coeffs):
        if c == 0:
            continue
        exp = grado_max - idx
        signo = "-" if c < 0 else "+"
        valor = abs(c)

        parte_num = f"{valor:g}" if (exp == 0 or valor != 1) else ""
        if exp == 0:
            var = ""
        elif exp == 1:
            var = "x"
        else:
            var = f"x^{exp}"

        terminos.append((signo, f"{parte_num}{var}"))

    if not terminos:
        return "0"

    primer_signo, primer_termino = terminos[0]
    texto = f"-{primer_termino}" if primer_signo == "-" else primer_termino

    for signo, termino in terminos[1:]:
        texto += f" {signo} {termino}"

    return texto


def etiqueta_termino(grado: int) -> str:
    if grado == 0:
        return "1 (grado 0)"
    if grado == 1:
        return "x (grado 1)"
    return f"x^{grado}"


def etiqueta_coeficiente_grado(grado: int, es_mayor: bool) -> str:
    if es_mayor:
        if grado == 0:
            return "coeficiente del término independiente (grado 0, esquina superior)"
        if grado == 1:
            return "coeficiente de x (grado 1, esquina superior)"
        return f"coeficiente de x^{grado} (mayor grado, esquina superior)"
    if grado == 0:
        return "coeficiente del término independiente (grado 0)"
    if grado == 1:
        return "coeficiente de x"
    return f"coeficiente de x^{grado}"


def formatear_numero(num: float) -> str:
    if abs(num - round(num)) < 1e-9:
        return str(int(round(num)))
    return f"{num:g}"


def obtener_sumas_diagonales(
    tabla: list[list[float]],
) -> list[tuple[int, list[float], float]]:
    num_filas = len(tabla)
    num_cols = len(tabla[0])
    grado_max = (num_filas - 1) + (num_cols - 1)
    num_diagonales = num_filas + num_cols - 1

    diagonales: list[tuple[int, list[float], float]] = []
    for d in range(num_diagonales):
        valores = []
        for i in range(num_filas):
            j = d - i
            if 0 <= j < num_cols:
                valores.append(tabla[i][j])
        suma = sum(valores)
        grado_actual = grado_max - d
        diagonales.append((grado_actual, valores, suma))

    return diagonales


def formatear_expresion_suma(valores: list[float], suma: float) -> str:
    partes_texto = []
    for idx, val in enumerate(valores):
        texto_val = formatear_numero(val)
        if idx == 0:
            partes_texto.append(texto_val)
        elif val < 0:
            partes_texto.append(f"({texto_val})")
        else:
            partes_texto.append(texto_val)

    expresion = " + ".join(partes_texto)
    texto_suma = formatear_numero(suma)

    if len(valores) == 1:
        return texto_suma
    return f"{expresion} = {texto_suma}"


def parsear_coeficientes(texto: str) -> list[float]:
    partes = [parte.strip() for parte in texto.split(",") if parte.strip() != ""]
    if not partes:
        raise ValueError("Introduce al menos un coeficiente.")
    return [float(x) for x in partes]


def generar_polinomios_aleatorios() -> tuple[str, str]:
    grado_p = random.randint(1, 5)
    grado_q = random.randint(1, 6)
    rango_coef = list(range(-5, 10))
    prob_cero = 0.2

    def crear_lista_coeffs(grado: int) -> list[int]:
        coef_lider = random.choice([c for c in rango_coef if c != 0])
        resto = [
            0 if random.random() < prob_cero else random.choice(rango_coef)
            for _ in range(grado)
        ]
        return [coef_lider] + resto

    p_aleatorio = crear_lista_coeffs(grado_p)
    q_aleatorio = crear_lista_coeffs(grado_q)

    return (
        ", ".join(str(x) for x in p_aleatorio),
        ", ".join(str(x) for x in q_aleatorio),
    )


def cargar_nuevo_ejercicio() -> None:
    nuevo_p, nuevo_q = generar_polinomios_aleatorios()
    st.session_state.p_texto = nuevo_p
    st.session_state.q_texto = nuevo_q
    st.session_state.comprobado = False
    st.session_state.solucion_revelada = False
    st.session_state.intento_texto = ""


def renderizar_cuadricula_html(
    p_coeffs: list[float],
    q_coeffs: list[float],
    tabla_qp: list[list[float]],
) -> str:
    grad_p_max = len(p_coeffs) - 1
    grad_q_max = len(q_coeffs) - 1

    fila_terminos_q = ['<th class="esquina-vacia" colspan="2"></th>']
    for j in range(len(q_coeffs)):
        term_q = etiqueta_termino(grad_q_max - j)
        fila_terminos_q.append(f'<th class="cab-termino">{term_q}</th>')

    fila_coef_q = ['<th class="esquina-vacia" colspan="2"></th>']
    for c_q in q_coeffs:
        val_q = formatear_numero(c_q)
        fila_coef_q.append(f'<th class="coef-q">{val_q}</th>')

    filas_html = []
    for i, c_p in enumerate(p_coeffs):
        term_p = etiqueta_termino(grad_p_max - i)
        val_p = formatear_numero(c_p)

        celdas_prod = []
        for j in range(len(q_coeffs)):
            prod_val = formatear_numero(tabla_qp[j][i])
            celdas_prod.append(f'<td class="celda-prod">{prod_val}</td>')

        filas_html.append(
            f"<tr>"
            f'<th class="cab-termino-izq">{term_p}</th>'
            f'<th class="coef-p">{val_p}</th>'
            f'{"".join(celdas_prod)}'
            f"</tr>"
        )

    return f"""
    <style>
        .contenedor-tabla {{
            overflow-x: auto;
            margin: 0.75rem 0 1.25rem 0;
        }}
        .tabla-polinomios {{
            width: auto;
            border-collapse: collapse;
            font-family: inherit;
        }}
        .tabla-polinomios th, .tabla-polinomios td {{
            border: 1px solid #cbd5e1;
            padding: 8px 10px;
            text-align: center;
            min-width: 58px;
        }}
        .tabla-polinomios .esquina-vacia {{
            border: none;
            background: transparent;
            min-width: 0;
            padding: 4px 6px;
        }}
        .tabla-polinomios .cab-termino {{
            background-color: #f8fafc;
            color: #334155;
            font-weight: 600;
            font-size: 1.05rem;
            white-space: nowrap;
        }}
        .tabla-polinomios .cab-termino-izq {{
            background-color: #f8fafc;
            color: #334155;
            font-weight: 600;
            font-size: 1.05rem;
            text-align: left;
            white-space: nowrap;
        }}
        .tabla-polinomios .coef-q {{
            background-color: #fef2f2;
            color: #dc2626;
            font-weight: 800;
            font-size: 1.35rem;
            border-bottom: 3px solid #dc2626;
        }}
        .tabla-polinomios .coef-p {{
            background-color: #eff6ff;
            color: #1d4ed8;
            font-weight: 800;
            font-size: 1.35rem;
            border-right: 3px solid #1d4ed8;
        }}
        .tabla-polinomios .celda-prod {{
            background-color: #ffffff;
            color: #0f172a;
            font-weight: 700;
            font-size: 1.3rem;
            font-variant-numeric: tabular-nums;
        }}
    </style>
    <div class="contenedor-tabla">
        <table class="tabla-polinomios">
            <thead>
                <tr>{"".join(fila_terminos_q)}</tr>
                <tr>{"".join(fila_coef_q)}</tr>
            </thead>
            <tbody>
                {"".join(filas_html)}
            </tbody>
        </table>
    </div>
    """


def renderizar_fila_coeficientes_html(coeffs: list[float]) -> str:
    celdas = "".join(
        f'<td class="celda-coef-final">{formatear_numero(c)}</td>' for c in coeffs
    )
    return f"""
    <style>
        .tabla-fila-coef {{
            border-collapse: collapse;
            margin: 0.5rem 0 1rem 0;
        }}
        .tabla-fila-coef .celda-coef-final {{
            border: 1px solid #94a3b8;
            background-color: #f1f5f9;
            color: #0f172a;
            font-weight: 800;
            font-size: 1.3rem;
            padding: 8px 14px;
            min-width: 56px;
            text-align: center;
        }}
    </style>
    <table class="tabla-fila-coef">
        <tr>{celdas}</tr>
    </table>
    """


st.markdown(
    """
    <style>
        h1 {
            break-before: page !important;
            page-break-before: always !important;
        }
        .salto-pagina-h1 {
            break-before: page;
            page-break-before: always;
            border-top: 2px dashed #cbd5e1;
            margin: 1.5rem 0 0.5rem 0;
        }
        @media print {
            .salto-pagina-h1 {
                border-top: none;
                margin: 0;
            }
        }
        .stMarkdown p, .stMarkdown li, .stCaption {
            font-size: 1.08rem !important;
            line-height: 1.55 !important;
        }
        .etiqueta-p-azul {
            color: #1d4ed8;
            font-size: 1.2rem;
            font-weight: 700;
            margin-bottom: 0.25rem;
        }
        .etiqueta-q-rojo {
            color: #dc2626;
            font-size: 1.2rem;
            font-weight: 700;
            margin-bottom: 0.25rem;
        }
        .zona-generar button {
            background-color: #2563eb !important;
            color: #ffffff !important;
            border: none !important;
            font-weight: 700 !important;
            font-size: 1.05rem !important;
            padding: 0.55rem 1rem !important;
        }
        .zona-generar button:hover {
            background-color: #1d4ed8 !important;
            color: #ffffff !important;
        }
        .zona-nuevo-ejercicio button {
            background-color: #16a34a !important;
            color: #ffffff !important;
            border: none !important;
            font-weight: 700 !important;
            font-size: 1.05rem !important;
            padding: 0.55rem 1rem !important;
        }
        .zona-nuevo-ejercicio button:hover {
            background-color: #15803d !important;
            color: #ffffff !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

titulo_nivel_1("Multiplicación de polinomios mediante una tabla")
st.write(
    "Para hallar los exponentes de x, sumamos en diagonal, comenzando por la esquina "
    "superior izquierda: en la tabla, el producto del monomio de mayor grado de Q por "
    "el monomio de mayor grado de P está en la esquina superior izquierda, y al avanzar "
    "por las diagonales se obtienen los grados en orden decreciente (x^5, x^4, x^3, "
    "x^2, x, término independiente)."
)
st.write(
    "Introduce los coeficientes de mayor a menor grado (incluyendo ceros), separados por comas."
)

if "p_texto" not in st.session_state:
    st.session_state.p_texto = "1, 0, -4, -5"
if "q_texto" not in st.session_state:
    st.session_state.q_texto = "2, 1, -3"
if "comprobado" not in st.session_state:
    st.session_state.comprobado = False
if "solucion_revelada" not in st.session_state:
    st.session_state.solucion_revelada = False
if "intento_texto" not in st.session_state:
    st.session_state.intento_texto = ""

col_boton, col_modo = st.columns([1.6, 1.4])
with col_boton:
    st.markdown('<div class="zona-generar">', unsafe_allow_html=True)
    st.button(
        "Generar polinomios aleatorios",
        use_container_width=True,
        on_click=cargar_nuevo_ejercicio,
    )
    st.markdown("</div>", unsafe_allow_html=True)

with col_modo:
    modo_practica = st.toggle("Modo práctica (adivinar)", value=False)

col1, col2 = st.columns(2)
with col1:
    st.markdown(
        '<div class="etiqueta-p-azul">Coeficientes de P(x) (izquierda, azul)</div>',
        unsafe_allow_html=True,
    )
    p_texto = st.text_input(
        "Coeficientes de P(x) (izquierda, azul)",
        key="p_texto",
        label_visibility="collapsed",
        on_change=lambda: st.session_state.update(
            comprobado=False, solucion_revelada=False
        ),
    )
with col2:
    st.markdown(
        '<div class="etiqueta-q-rojo">Coeficientes de Q(x) (arriba, rojo)</div>',
        unsafe_allow_html=True,
    )
    q_texto = st.text_input(
        "Coeficientes de Q(x) (arriba, rojo)",
        key="q_texto",
        label_visibility="collapsed",
        on_change=lambda: st.session_state.update(
            comprobado=False, solucion_revelada=False
        ),
    )

try:
    p_fila = parsear_coeficientes(p_texto)
    q_vector = parsear_coeficientes(q_texto)
    q_col = [[c] for c in q_vector]

    tabla_qp, coef_finales = multiplicar_polinomios_cuadricula(p_fila, q_col)
    coef_limpios = [
        int(round(c)) if abs(c - round(c)) < 1e-9 else c for c in coef_finales
    ]

    st.subheader("Polinomios de entrada")
    st.markdown(
        f"<p style='font-size:1.2rem;'><strong><span style='color:#1d4ed8;'>P(x) (columna izquierda):</span></strong> <code>{formatear_polinomio(p_fila)}</code></p>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<p style='font-size:1.2rem;'><strong><span style='color:#dc2626;'>Q(x) (fila superior):</span></strong> <code>{formatear_polinomio(q_vector)}</code></p>",
        unsafe_allow_html=True,
    )

    st.subheader("Cuadrícula de productos")
    grad_p_max = len(p_fila) - 1
    grad_q_max = len(q_vector) - 1
    grado_producto = grad_p_max + grad_q_max

    st.markdown(
        renderizar_cuadricula_html(p_fila, q_vector, tabla_qp),
        unsafe_allow_html=True,
    )

    mostrar_solucion = True

    if modo_practica:
        mostrar_solucion = st.session_state.solucion_revelada
        st.subheader("Tu turno: calcula los coeficientes del producto")
        st.caption(
            f"El polinomio producto tiene grado {grado_producto}, así que necesita "
            f"{len(coef_limpios)} coeficientes (de mayor a menor grado, incluyendo ceros)."
        )
        st.text_input(
            "Escribe los coeficientes separados por comas (ej. 2, 1, -11, ...)",
            key="intento_texto",
        )

        col_comp, col_accion_der = st.columns([1, 1])
        with col_comp:
            if st.button("Comprobar solución", type="primary", use_container_width=True):
                st.session_state.comprobado = True
                st.session_state.solucion_revelada = True
                mostrar_solucion = True

        with col_accion_der:
            if not st.session_state.solucion_revelada:
                if st.button("Ver solución directamente", use_container_width=True):
                    st.session_state.comprobado = True
                    st.session_state.solucion_revelada = True
                    mostrar_solucion = True
                    st.rerun()
            else:
                st.markdown('<div class="zona-nuevo-ejercicio">', unsafe_allow_html=True)
                st.button(
                    "Ejercicio nuevo",
                    use_container_width=True,
                    on_click=cargar_nuevo_ejercicio,
                )
                st.markdown("</div>", unsafe_allow_html=True)

        if st.session_state.comprobado:
            try:
                intento_vals = parsear_coeficientes(st.session_state.intento_texto)
                if len(intento_vals) != len(coef_finales):
                    st.warning(
                        f"Has introducido {len(intento_vals)} coeficientes y se esperaban "
                        f"{len(coef_finales)} (uno por cada grado de x^{grado_producto} a 1)."
                    )
                else:
                    coincidencias = [
                        abs(a - b) < 1e-6 for a, b in zip(intento_vals, coef_finales)
                    ]
                    num_aciertos = sum(coincidencias)

                    if all(coincidencias):
                        st.success(
                            f"¡Excelente! Has acertado los {len(coef_finales)} coeficientes."
                        )
                    else:
                        st.error(
                            f"Has acertado {num_aciertos} de {len(coef_finales)} coeficientes. "
                            "Revisa el desglose de diagonales:"
                        )
                        for idx, (es_ok, est_val, real_val) in enumerate(
                            zip(coincidencias, intento_vals, coef_finales)
                        ):
                            grado_pos = grado_producto - idx
                            nombre_pos = (
                                "término independiente"
                                if grado_pos == 0
                                else f"x^{grado_pos}"
                            )
                            if es_ok:
                                st.write(
                                    f"- **{nombre_pos}:** correcto ({formatear_numero(real_val)})"
                                )
                            else:
                                st.write(
                                    f"- **{nombre_pos}:** pusiste `{formatear_numero(est_val)}` "
                                    f"y toca `{formatear_numero(real_val)}`"
                                )

                mostrar_solucion = True
            except ValueError as err_intento:
                st.warning(f"No he podido leer tu intento: {err_intento}")

    if mostrar_solucion:
        st.subheader("Suma en diagonal para hallar cada coeficiente")
        st.caption(
            "Cada diagonal agrupa los productos del mismo grado, empezando por el grado mayor y bajando hasta el término independiente."
        )

        diagonales = obtener_sumas_diagonales(tabla_qp)
        for idx_diag, (grado_actual, valores_diag, suma_diag) in enumerate(diagonales):
            etiqueta_coef = etiqueta_coeficiente_grado(
                grado_actual, es_mayor=(idx_diag == 0)
            )
            expresion_diag = formatear_expresion_suma(valores_diag, suma_diag)
            st.markdown(
                f"<p style='font-size:1.15rem;'><strong>{etiqueta_coef}:</strong> {expresion_diag}</p>",
                unsafe_allow_html=True,
            )

        st.subheader("Resultado")
        st.latex(f"P(x) \\cdot Q(x) = {formatear_polinomio(coef_finales)}")
        st.markdown(
            "<p style='font-size:1.15rem;'><strong>Coeficientes resultantes (de mayor a menor grado):</strong></p>",
            unsafe_allow_html=True,
        )
        st.markdown(
            renderizar_fila_coeficientes_html(coef_limpios),
            unsafe_allow_html=True,
        )

except ValueError as err:
    st.error(f"Revisa los coeficientes introducidos: {err}")
