import streamlit as st

# Configuration
st.set_page_config(page_title="Logos Fit - L'Architecte", page_icon="🏛️")

# Design
st.markdown("""<style>
    .stApp { background-color: #0e1117; color: white; }
    .stHeader { color: #d4af37; }
    </style>""", unsafe_allow_html=True)

st.title("🏛️ LOGOS FIT")
st.write("### Plan de l'Architecte : 1m94 | 100kg")

# Calculateur intelligent
poids = 100.3
taille = 194
age = 37
# Formule pour homme actif de 100kg en prise de muscle
calories = int(((10 * poids) + (6.25 * taille) - (5 * age) + 5) * 1.6 + 400)

col1, col2 = st.columns(2)
with col1:
    st.metric("Calories Cibles", f"{calories} Kcal")
with col2:
    st.metric("Eau", "3.5 Litres")

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["🏋️ Entraînement", "🍎 Nutrition", "🙏 Discipline"])

with tab1:
    st.header("Séance : Dos & Jambes")
    st.info("💡 Focus : Longs leviers. Contrôle la descente (3 sec).")
    st.checkbox("Squat (Barre haute) : 4 x 8")
    st.checkbox("Rowing Barre (Prono) : 4 x 10")
    st.checkbox("Presse à Cuisses : 3 x 15")
    st.checkbox("Tirage Vertical : 3 x 12")
    st.checkbox("Gainage Planche : 3 x 1 min")

with tab2:
    st.header("Menu Bâtisseur (3400+ kcal)")
    st.subheader("🛒 Répartition Journalière")
    st.write("**Matin :** 120g Avoine + 3 œufs + 1 banane")
    st.write("**Midi :** 200g Poulet + 200g Riz + Brocolis")
    st.write("**Collation :** 250g Skyr + 30g Amandes")
    st.write("**Soir :** 200g Saumon + 350g Patate douce + Épinards")

with tab3:
    st.header("Le Temple de l'Esprit")
    st.warning("'Votre corps est le temple du Saint-Esprit' (1 Cor 6:19)")
    st.write("**Méditation :** 5 min de silence au réveil.")
    st.write("**Jeûne :** Mercredi matin (Jeûne partiel jusqu'à 12h).")

st.markdown("---")
st.success("Application Logos Fit active et prête pour le Jour 1.")