"""Calculadora Financeira: app Streamlit.

Rode com:  streamlit run app.py
"""
import streamlit as st

import aba_calculadora
from pagina import bloquear_traducao_automatica, pagina_em_portugues_desde_o_inicio


def main():
    st.set_page_config(page_title="Calculadora Financeira", page_icon="🧮", layout="wide")
    pagina_em_portugues_desde_o_inicio()
    bloquear_traducao_automatica()
    aba_calculadora.mostrar()


if __name__ == "__main__":
    main()
