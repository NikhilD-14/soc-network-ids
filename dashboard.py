import streamlit as st
from datetime import datetime

st.set_page_config(page_title="SOC Dashboard", layout="wide")

st.title("🛡️ Mini SOC Dashboard")

# Read logs
try:
    with open("alerts.log", "r") as f:
        logs = f.readlines()
except:
    logs = []

# ---- Metrics ----
total_logs = len(logs)
alerts = len([l for l in logs if "ALERT" in l])

col1, col2, col3 = st.columns(3)

col1.metric("📄 Total Log Lines", total_logs)
col2.metric("🚨 Alerts Detected", alerts)
col3.metric("🕒 Last Update", datetime.now().strftime("%H:%M:%S"))

st.divider()

# ---- Devices Section ----
st.subheader("📡 Latest Scan Output")

devices = []
for line in logs:
    if "IP:" in line and "MAC:" in line:
        devices.append(line.strip())

if devices:
    for d in devices[-10:]:
        st.write("🔹", d)
else:
    st.info("No device data found")

st.divider()

# ---- Alerts Section ----
st.subheader("🚨 Security Alerts")

alert_logs = [l.strip() for l in logs if "ALERT" in l]

if alert_logs:
    for a in alert_logs:
        st.error(a)
else:
    st.success("No threats detected 😎")

st.divider()

# ---- Raw Logs ----
st.subheader("📝 Raw Logs")

st.text_area("Logs", "".join(logs), height=300)