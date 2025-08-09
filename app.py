import streamlit as st

# --- CONFIGURACIÓN ---
st.set_page_config(page_title="Diagnóstico Escolar de Salud", page_icon="🩺", layout="centered")

st.title("🩺 Diagnóstico de Salud Escolar")
st.write("Responde las siguientes preguntas con **Sí** o **No** para recibir una evaluación aproximada y recomendaciones.")

# --- PREGUNTAS ---
preguntas = [
    "¿Has tenido fiebre en los últimos 3 días?",
    "¿Presentas tos frecuente?",
    "¿Sientes dolor de garganta?",
    "¿Tienes dificultad para respirar?",
    "¿Has tenido dolor de cabeza constante?",
    "¿Sientes cansancio extremo o debilidad?",
    "¿Has tenido dolor o presión en el pecho?",
    "¿Presentas secreción nasal o congestión?",
    "¿Has tenido dolor en los músculos o articulaciones?",
    "¿Has notado manchas o erupciones en la piel?",
    "¿Tienes dolor abdominal?",
    "¿Has tenido diarrea o vómitos?",
    "¿Has notado pérdida de apetito?",
    "¿Tienes dolor o ardor al orinar?",
    "¿Has tenido sangrado nasal frecuente?",
    "¿Has tenido cambios bruscos en la visión?",
    "¿Sufres mareos o desmayos?",
    "¿Has tenido dolor de oído o pérdida de audición?",
    "¿Has sentido picazón intensa en la piel o cuero cabelludo?",
    "¿Has tenido problemas para dormir?",
    "¿Has notado inflamación en la garganta o amígdalas?",
    "¿Has tenido tos con sangre?",
    "¿Has notado inflamación en alguna parte del cuerpo?"
]

respuestas = []
for pregunta in preguntas:
    respuesta = st.radio(pregunta, ["No", "Sí"], index=0, key=pregunta)
    respuestas.append(respuesta)

# --- BOTÓN DE RESULTADOS ---
if st.button("🔍 Analizar resultados"):
    puntaje = sum(1 for r in respuestas if r == "Sí")

    diagnosticos = []
    recomendaciones = []

    # Lógica básica (ejemplo educativo)
    if puntaje <= 3:
        diagnosticos.append("Tu salud general parece buena.")
        recomendaciones.append("Mantén una alimentación balanceada y buena higiene.")
    if 4 <= puntaje <= 7:
        diagnosticos.append("Podrías tener una infección leve (resfriado o gripe).")
        recomendaciones.append("Descansa, toma líquidos y considera consultar a un médico si los síntomas empeoran.")
    if 8 <= puntaje <= 12:
        diagnosticos.append("Es posible que tengas una enfermedad respiratoria o viral de mediana intensidad.")
        recomendaciones.append("Consulta con un médico, evita el contacto con otras personas y sigue un tratamiento adecuado.")
    if puntaje > 12:
        diagnosticos.append("Tus síntomas sugieren una posible enfermedad grave.")
        recomendaciones.append("Acude inmediatamente a un centro de salud para una evaluación médica.")

    # Ejemplos de detección específica
    if respuestas[0] == "Sí" and respuestas[3] == "Sí":
        diagnosticos.append("Podría tratarse de neumonía o bronquitis.")
        recomendaciones.append("Requiere atención médica inmediata y tratamiento antibiótico si es necesario.")
    if respuestas[9] == "Sí" and respuestas[18] == "Sí":
        diagnosticos.append("Podrías tener varicela, sarampión o una reacción alérgica.")
        recomendaciones.append("Consulta a un médico y evita rascarte para prevenir infecciones.")
    if respuestas[10] == "Sí" and respuestas[11] == "Sí":
        diagnosticos.append("Podrías tener una infección estomacal o gastroenteritis.")
        recomendaciones.append("Bebe líquidos, evita comidas pesadas y consulta si los síntomas persisten.")

    st.subheader("📋 Posibles Diagnósticos")
    for diag in diagnosticos:
        st.write(f"- {diag}")

    st.subheader("💡 Recomendaciones")
    for rec in recomendaciones:
        st.write(f"- {rec}")

    st.warning("⚠️ Este es un diagnóstico aproximado con fines educativos. No reemplaza la consulta médica profesional.")
