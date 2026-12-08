import streamlit as st
import pandas as pd
from modules.fraud_engine import FraudEngine
from modules.sql_copilot import SQLCopilot
st.set_page_config(page_title="FIN-COPILOT-FAANG", page_icon="???")
st.title("??? FIN-COPILOT-FAANG")
st.caption("By Mohammad Subhan Pasha | Fraud + SQL Copilot + Audit")
if 'fraud' not in st.session_state:
    st.session_state.fraud = FraudEngine()
    st.session_state.sql = SQLCopilot()
tab1, tab2 = st.tabs(["?? Fraud Detection", "?? SQL Copilot"])
with tab1:
    st.subheader("Bayesian Fraud Detection")
    amount = st.number_input("Amount Rs.", value=75000)
    hour = st.slider("Hour (0-23)", 0, 23, 2)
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
    if st.button("CHECK FRAUD RISK", type="primary"):
        score, label = st.session_state.fraud.predict_risk(amount, hour, velocity, is_new)
        st.metric("Fraud Chance", f"{score}%")
        st.warning(label)
        for r in st.session_state.fraud.explain(amount, hour, velocity, is_new):
            st.write(f"- {r}")
with tab2:
    st.subheader("SQL Copilot")
    q = st.text_input("Adugu:", placeholder="Ex: Show fraud transactions today")
    if st.button("Generate SQL"):
        sql, desc = st.session_state.sql.to_sql(q)
        st.info(desc)
        st.code(sql, language="sql")
        st.json(st.session_state.sql.audit_log(q, sql))
