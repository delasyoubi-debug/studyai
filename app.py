import streamlit as st

st.title("🎓 studyAI")

if "xp" not in st.session_state:
    st.session_state["xp"] = 0 

if st.button("gagner 5 XP"):
    st.session_state["xp"] += 5

question = st.text_input("pose ta question scolaire  :")

if st.button("Repondre"):
    if question.strip() != "":
        try:
            réponse = eval(q)
            st.success("reponse :", reponse)
        except:
            st.write("je ne comprends pas encore  cette question.")

st.write("XP total :", st.session_state["xp"])