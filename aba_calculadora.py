"""Tela da calculadora: juros compostos, taxa real (Fisher) e tabelas PRICE e SAC."""

from __future__ import annotations

import streamlit as st

from modulo_matematica_financeira import MatematicaFinanceira


def mostrar():
    st.subheader("Ferramentas de Matemática Financeira")
    mf = MatematicaFinanceira()

    sub_tab1, sub_tab3 = st.tabs(["Juros & Taxa Real", "Sistemas de Amortização (SAC / Price)"])

    # Sub-Aba 1: Juros & Taxas
    with sub_tab1:
        st.markdown("### Juros Compostos e Taxa Real (Fisher)")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Simulador de Juros Compostos")
            pv = st.number_input("Valor Presente (Capital Inicial):", value=10000.0, step=1000.0)
            i_pct = st.number_input("Taxa de Juros por Período (%):", value=1.0, step=0.1)
            n_per = st.number_input("Número de Períodos:", value=12, step=1)
            
            fv = mf.juros_compostos_fv(pv, i_pct / 100.0, n_per)
            st.metric("Valor Futuro (FV)", f"R$ {fv:.2f}", delta=f"R$ {fv - pv:.2f} de rendimento")

        with col2:
            st.markdown("#### Taxa Real (Fórmula de Fisher)")
            tx_nom = st.number_input("Taxa Nominal (% a.a.):", value=11.75, step=0.25)
            infla = st.number_input("Inflação Estimada (% a.a.):", value=4.0, step=0.1)
            
            real = mf.formula_fisher_taxa_real(tx_nom / 100.0, infla / 100.0)
            st.metric("Taxa Real de Retorno", f"{real * 100:.2f}% a.a.")

    # Sub-Aba 3: SAC e Price
    with sub_tab3:
        st.markdown("### Simulação de Amortização (SAC vs PRICE)")
        col_am1, col_am2, col_am3 = st.columns(3)
        
        with col_am1:
            valor_emp = st.number_input("Valor Financiado:", value=100000.0, step=10000.0)
        with col_am2:
            taxa_juros_m = st.number_input("Taxa de Juros Mensal (%):", value=1.0, step=0.1) / 100.0
        with col_am3:
            prazo_m = int(st.number_input("Prazo (Meses):", min_value=1, value=12, step=1))

        df_price = mf.tabela_price(valor_emp, taxa_juros_m, prazo_m)
        df_sac = mf.tabela_sac(valor_emp, taxa_juros_m, prazo_m)

        col_p, col_s = st.columns(2)
        with col_p:
            st.markdown("#### Tabela Price (Prestação Fixa)")
            st.dataframe(df_price)
            st.caption(f"Total Pago: R$ {df_price['Parcela (PMT)'].sum():.2f}")

        with col_s:
            st.markdown("#### Tabela SAC (Amortização Constante)")
            st.dataframe(df_sac)
            st.caption(f"Total Pago: R$ {df_sac['Parcela (PMT)'].sum():.2f}")
