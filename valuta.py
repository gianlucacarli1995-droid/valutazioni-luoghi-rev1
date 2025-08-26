import streamlit as st
import pandas as pd

# --- Configurazione ---
luoghi = [
    "Tesina", "S.Pelagio", "Arino E.", "Arino W.", "TdQ", "Marosticana",
    "Villamorosini", "Garda E.", "Bovolone", "Cerea", "Oppeano", "Prosdocimi",
    "Campo Tures", "Oroboni", "Grado", "Trieste", "Bazzera", "Pepe",
    "Montegrotto", "Chioggia", "Marotta", "Masi", "Crespino"
]

categorie = {
    "Mole di lavoro [0 tanta fatica, 100 poca fatica]": 30,
    "Comodità piazzale-traffico": 20,
    "Hotel o Ristorazione": 15,
    "Delegato Lav.": 5,
    "Fattore ambientale [umidità-insetti-caldo-freddo-ombra-erba-rovi]": 10,
    "Impianto": 20
}

st.set_page_config(page_title="Valutazione Luoghi", layout="wide")
st.title("📊 Valutazione dei luoghi")

punteggi = []

# --- Funzione per pulsanti colorati ---
def collega_buttons(key):
    if key not in st.session_state:
        st.session_state[key] = "😐"   # default neutro

    cols = st.columns(3)
    with cols[0]:
        if st.button("🐶", key=key+"_Cane-Khan"):
            st.session_state[key] = "🐶"
    with cols[1]:
        if st.button("😐", key=key+"_neutro"):
            st.session_state[key] = "😐"
    with cols[2]:
        if st.button("🐱", key=key+"_gatto"):
            st.session_state[key] = "🐱"

    # Mostra lo stato selezionato con sfondo
    if st.session_state[key] == "🐶":
        st.markdown('<div style="background-color:lightgreen; padding:10px; border-radius:10px; text-align:center; font-size:24px;">🐶 Cane-Khan selezionato</div>', unsafe_allow_html=True)
    elif st.session_state[key] == "🐱":
        st.markdown('<div style="background-color:#ff7f7f; padding:10px; border-radius:10px; text-align:center; font-size:24px;">🐱 Gatto selezionato</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div style="background-color:lightgray; padding:10px; border-radius:10px; text-align:center; font-size:24px;">😐 Neutro selezionato</div>', unsafe_allow_html=True)

    return st.session_state[key]

# --- Ciclo sui luoghi ---
for luogo in luoghi:
    st.subheader(f"📍 {luogo}")
    valutazioni = {}

    # Slider valutazioni categorie
    for cat, peso in categorie.items():
        default_val = 80 if cat == "Impianto" else 50
        valutazioni[cat] = st.slider(
            f"{cat} ({peso}%)",
            min_value=0, max_value=100, value=default_val, step=1,
            key=f"{luogo}_{cat}"
        )
        if cat == "Impianto":
            st.caption("ℹ️ se non presente avrà un valore di 80")

    # --- Fattore collega atteso ---
    st.markdown("#### 👥 Fattore collega atteso")
    scelta = collega_buttons(f"collega_{luogo}")

    # Bonus/malus nascosto (non scritto accanto!)
    if scelta == "🐶":
        bonus = 2
    elif scelta == "🐱":
        bonus = -2
    else:
        bonus = 0

    # --- Calcolo punteggio medio ponderato ---
    peso_tot = sum(categorie.values())
    punteggio_ponderato = 0.0
    for cat, peso in categorie.items():
        val = valutazioni.get(cat, 0)
        punteggio_ponderato += val * peso
    punteggio_ponderato = punteggio_ponderato / peso_tot

    punteggio_finale = max(0, min(100, punteggio_ponderato + bonus))
    punteggi.append({"Luogo": luogo, "Punteggio": round(punteggio_finale, 2)})
    st.markdown("---")

# --- Classifica finale ---
if st.button("📈 Mostra Classifica finale"):
    df = pd.DataFrame(punteggi).sort_values(by="Punteggio", ascending=False).reset_index(drop=True)
    df.index += 1
    st.subheader("🏆 Classifica")
    st.dataframe(df, use_container_width=True)
