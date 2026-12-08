# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
from modules.fraud_engine import FraudEngine
from modules.sql_copilot import SQLCopilot

st.set_page_config(page_title="FIN-COPILOT-MAANG - By Mohammad Subhan Pasha", layout="wide")

# NETFLIX STYLE - BLACK + RED + WHITE
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@400;600;700;800&display=swap');
.stApp { background-color: #141414 !important; font-family: 'Inter', sans-serif !important; }
h1, h2, h3 { font-family: 'Bebas Neue', sans-serif !important; color: white !important; letter-spacing: 1px; }
p, label, div, span { font-family: 'Inter', sans-serif !important; color: white !important; }
.stButton>button { background-color: #E50914 !important; color: white !important; border: none !important; border-radius: 6px !important; font-weight: 700 !important; padding: 10px 22px !important; font-size: 15px !important; }
.stButton>button:hover { background-color: #F6121D !important; }
input, select, textarea { background-color: #333333 !important; color: white !important; border: 1px solid #555 !important; }

/* TOP NAV - NETFLIX */
.top-nav { background-color: #000000; padding: 14px 22px; display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #E50914; }
.logo { font-family: 'Bebas Neue', sans-serif; color: #E50914; font-size: 42px; letter-spacing: 2px; line-height: 1; }
.logo span { color: white; font-size: 16px; font-family: 'Inter', sans-serif; font-weight: 700; letter-spacing: 0; }
.owner { text-align: right; font-size: 13px; color: #B3B3B3; }
.owner b { color: white; font-size: 14px; }

/* HERO BANNER - NETFLIX */
.hero { background: linear-gradient(90deg, #000000 0%, #2B0000 55%, #E50914 100%); padding: 32px 28px; border-radius: 12px; margin: 18px 0; }
.hero h1 { font-size: 54px !important; margin: 0 !important; line-height: 1; }
.hero h1 span { color: #E50914 !important; }
.hero p { color: #D2D2D2 !important; font-size: 16px; margin-top: 10px; }
.badge { display: inline-block; background: #E50914; color: white; padding: 5px 12px; border-radius: 20px; font-size: 12px; font-weight: 700; margin-right: 8px; }
.badge-dark { background: #333; }

/* CARDS */
.card { background: #1F1F1F; padding: 20px; border-radius: 12px; border-left: 4px solid #E50914; margin-bottom: 16px; }
.card h3 { margin-top: 0; }

/* FOOTER */
.footer { background: #000; padding: 18px; border-radius: 10px; text-align: center; margin-top: 30px; border-top: 2px solid #E50914; font-size: 13px; color: #B3B3B3 !important; }
.footer b { color: white; }
</style>
""", unsafe_allow_html=True)

# TOP NAV
st.markdown("""
<div class="top-nav">
<div class="logo">FIN-COPILOT <span>MAANG</span></div>
<div class="owner"><b>Mohammad Subhan Pasha</b><br>Patent Pending | Trademark | Copyright Protected</div>
</div>
""", unsafe_allow_html=True)

# HERO
st.markdown("""
<div class="hero">
<div><span class="badge">MAANG GRADE</span><span class="badge badge-dark">FINTECH AI</span><span class="badge badge-dark">RBI READY</span></div>
<h1>FIN-COPILOT <span>MAANG</span></h1>
<p><b>Fraud Detection + SQL Copilot + Audit Log.</b> Built for Banks, FinTech and Auditors. Fast. Explainable. Compliant.</p>
<p>By <b>Mohammad Subhan Pasha</b> | Patent Pending | Trademark FIN-COPILOT-MAANG | Copyright 2026</p>
</div>
""", unsafe_allow_html=True)

if 'fraud' not in st.session_state:
    st.session_state.fraud = FraudEngine()
    st.session_state.sql = SQLCopilot()

tab1, tab2, tab3 = st.tabs(["FRAUD DETECTION", "SQL COPILOT", "WHY MAANG GRADE"])

with tab1:
    st.markdown('<div class="card"><h3>BAYESIAN FRAUD DETECTION</h3><p>Enter transaction details. Get Fraud Chance in seconds with clear reason.</p></div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        amount = st.number_input("Amount Rs.", value=75000)
        hour = st.slider("Hour (0-23)", 0, 23, 2)
    with c2:
        velocity = st.number_input("Transactions in 1 Hour", value=7)
        is_new = st.selectbox("New Device?", [0, 1])
    if st.button("Train Demo Model - 1 Click"):
        import random
        data = []
        for i in range(100):
            data.append({'amount': random.randint(100, 100000), 'hour': random.randint(0, 23), 'velocity': random.randint(1, 10), 'is_new_device': random.randint(0, 1), 'is_fraud': 1 if random.random() > 0.7 else 0})
        df = pd.DataFrame(data)
        st.session_state.fraud.train(df)
        st.success("Model Trained!")
    if st.button("CHECK FRAUD RISK"):
        score, label = st.session_state.fraud.predict_risk(amount, hour, velocity, is_new)
        st.metric("Fraud Chance", f"{score}%")
        st.warning(label)
        for r in st.session_state.fraud.explain(amount, hour, velocity, is_new):
            st.write(f"- {r}")

with tab2:
    st.markdown('<div class="card"><h3>SQL COPILOT</h3><p>Type in English. Get safe, read-only SQL with audit log.</p></div>', unsafe_allow_html=True)
    q = st.text_input("Ask:", placeholder="Ex: Show fraud transactions today")
    if st.button("Generate SQL"):
        sql, desc = st.session_state.sql.to_sql(q)
        st.info(desc)
        st.code(sql, language="sql")
        st.json(st.session_state.sql.audit_log(q, sql))

with tab3:
    st.markdown("""
    <div class="card"><h3>WHY MORE THAN MAANG?</h3>
    <p><b>1. Fraud + SQL + Audit in 1 Tool</b> - MAANG tools do 1 thing. This does 3.</p>
    <p><b>2. Explainable AI</b> - Not just score. Shows WHY - Amount, Hour, Velocity, Device.</p>
    <p><b>3. RBI Compliant Audit</b> - Every query logged with time. Audit-ready.</p>
    <p><b>4. Safe by Design</b> - Only SELECT queries. No DELETE / DROP. No data loss.</p>
    <p><b>5. Built for India</b> - UPI, INR, RBI rules. MAANG tools are generic.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="footer">
<b>FIN-COPILOT-MAANG - By Mohammad Subhan Pasha</b><br>
Copyright (C) 2026 Mohammad Subhan Pasha. All Rights Reserved.<br>
Patent Pending | Trademark: FIN-COPILOT-MAANG (TM) | Unauthorized copying or use is prohibited.<br>
Owner: Mohammad Subhan Pasha | Kakinada, Andhra Pradesh, India
</div>
""", unsafe_allow_html=True)
