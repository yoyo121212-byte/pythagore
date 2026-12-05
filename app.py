import subprocess
import sys
import streamlit as st

st.title("Pythagore v2")

a = st.text_input("Length of a, if it's the missing length, write 0:", "0")
b = st.text_input("Length of b, if it's the missing length, write 0:", "4")
c = st.text_input("Length of c, if it's the missing length, write 0:", "5")

if st.button("Lancer mon code"):
    entrees = f"{a}\n{b}\n{c}\n"
    resultat = subprocess.run(
        [sys.executable, "pythagorev2.py"],
        input=entrees,
        text=True,
        capture_output=True
    )
    if resultat.stdout:
        reponse = resultat.stdout.split("The length")[-1]
        st.success(f"The length{reponse}")
    if resultat.stderr:
        st.error(resultat.stderr)
