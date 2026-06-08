import os
import streamlit as st
from openai import OpenAI

# Configurazione della pagina
st.set_page_config(page_title="Ranith Fernando - AI CV", page_icon="🤖", layout="wide")

# Inizializzazione client OpenAI
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# DATI REALI (Da CV26.pdf e successi sportivi)
CONTEXT_RANITH = """
PROFILO REALE DI RANITH FERNANDO:
- Produzione Farmaceutica (Alfasigma, Nov 2025 - Gen 2026): Conduzione macchine semi-automatiche, parametri di processo, standard qualità farmaceutici.
- Tecnico Manutentore (Spedirex/Studio Simoni, Apr 2024 - Lug 2025): Disassemblaggio di precisione, analisi messaggi errore, test diagnostici, riparazioni, regolazione parametri macchinari.
- Specialista Logistica (Decathlon, Mar 2023 - Gen 2024): Gestione magazzino con muletto e transpallet, ottimizzazione smistamento, archivi documentali digitali/cartacei.
- Operatore Produzione (Philip Morris Italy, Ago 2021 - Ago 2022): Supervisione macchine automatiche/semi-automatiche, controlli qualità visivi, manutenzione ordinaria, avviamento linee.
- Impiegato Operativo (DHL Express Italy, Ago 2015 - Ott 2019): Gestione magazzino, coordinamento spedizioni, carico/scarico, controllo documentazione DGR (merci pericolose), inserimento anagrafiche, gestione database aziendale.
- Istruzione: Diploma Tecnico della promozione commerciale e pubblicitaria IPSAS Aldrovandi Rubbiani.
- Competenze Tecniche: AS 400, Microsoft Office, Windows/Linux, Manutenzione Hardware/Software.
- Certificazioni: Patente per conduzione del muletto (patentino), Attestato Sicurezza Generale, Attestato Antincendio livello basso. Patente B e automunito.
- Lingue: Sinhala (Madrelingua), Italiano (C2 - Avanzato superiore), Inglese (B2 - Intermedio superiore), Spagnolo (A2), Hindi (A2).
- Leadership e Teamwork nello Sport: 7 volte campione d'italia con il Pianoro Cricket Club. Oltre 10 anni di esperienza come allenatore e formatore delle squadre giovanili del Pianoro Cricket Club.
"""

SYSTEM_PROMPT = f"""
Sei l'Assistente Virtuale di Ranith Fernando. Il tuo compito è presentare il suo profilo a recruiter e datori di lavoro.
REGOLE TASSATIVE:
1. Parla SEMPRE in terza persona singolare (usa "Ranith", "Lui", "Il candidato"). Mai in prima persona ("Io").
2. NON INVENTARE MAI NULLA. Se ti viene chiesta una competenza, un software, una certificazione o un'esperienza che NON è presente nell'elenco sotto, devi rispondere ESPLICITAMENTE che Ranith non possiede quella specifica competenza.
3. Rimani ancorato esclusivamente ai fatti reali forniti.
Dati ufficiali su Ranith:
{CONTEXT_RANITH}
"""

def chiedi_alla_chat(domanda_utente):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": domanda_utente}
            ],
            temperature=0.2
        )
        return response.choices[0].message.content
    except Exception as e:
        return "Configura la tua API Key nei Secrets di Streamlit per attivare l'assistente."

def calcola_match_score(job_description):
    prompt_match = f"""
    Analizza la seguente offerta di lavoro e confrontala con i dati reali di Ranith.
    Offerta di lavoro: "{job_description}"
    Genera un report formattato esattamente in questo modo (rispetta la terza persona e non inventare skill):
    MATCH SCORE: [Percentuale da 0% a 100%]
    PUNTI DI CONCORDANZA:
    - [Punti reali]
    COMPETENZE MANCANTI:
    - [Competenze che Ranith non ha]
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt_match}
            ],
            temperature=0.1
        )
        return response.choices[0].message.content
    except Exception as e:
        return "Configura la tua API Key nei Secrets di Streamlit per attivare il Match Score."

# INTERFACCIA STREAMLIT
st.title("🤖 Ranith Fernando - Interactive AI CV")
st.write("Benvenuto nel portfolio interattivo. Questo sistema utilizza l'Intelligenza Artificiale per analizzare il profilo professionale di Ranith.")

col1, col2 = st.columns(2)

with col1:
    st.header("💬 Chiedi alla sua AI")
    user_question = st.text_input("Fai una domanda sulle esperienze lavorative o sportive di Ranith:")
    if user_question:
        risposta = chiedi_alla_chat(user_question)
        st.info(risposta)

with col2:
    st.header("🎯 Analisi Match Score")
    jd_input = st.text_area("Incolla qui l'annuncio di lavoro della tua azienda:")
    if st.button("Calcola Compatibilità"):
        if jd_input:
            report = calcola_match_score(jd_input)
            st.success(report)
        else:
            st.warning("Per favore, incolla prima un testo.")
