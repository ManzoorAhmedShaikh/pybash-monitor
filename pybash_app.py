import subprocess
import streamlit as st
import pandas as pd
from streamlit_autorefresh import st_autorefresh
import gmail_helper
import pyautogui

def process_data(data_string: str):
    """
    Process the data from subprocess into DataFrames
    """
    try:
        content1 = [data.split() for data in data_string.split("===")[2].strip().split("\n")]
        content2 = [data.split() for data in data_string.split("===")[4].strip().split("\n")]
        content2.insert(0, ["Total RAM", "Used", "Available"])
        content3 = [data.split() for data in data_string.split("===")[6].strip().split("\n")]
        content3.insert(0, ["Partition name", "Size", "Used", "Available", 'Path ("/" is main)'])

        processed_data1 = pd.DataFrame(content1[1:], columns=content1[0])
        processed_data2 = pd.DataFrame(content2[1:], columns=content2[0])
        processed_data3 = pd.DataFrame(content3[1:], columns=content3[0])
        return processed_data1, processed_data2, processed_data3

    except Exception as err:
        st.error(f"Invalid data_string or failed to parse with error -> {err}")
        return []

# === Styling Functions ===
def cpu_color(val):
    try:
        val = float(val)
        if val >= 70:
            return 'background-color: red; color: white; font-weight: bold;'
        elif val >= 30:
            return 'background-color: orange; color: black; font-weight: bold;'
        else:
            return 'background-color: green; color: white; font-weight: bold;'
    except:
        return ''

def ram_color(val):
    try:
        # Strip unit suffix
        if val.endswith("Gi"):
            num = float(val[:-2]) * 1024
        elif val.endswith("Ti"):
            num = float(val[:-2]) * 1024 * 1024
        elif val.endswith("Mi"):
            num = float(val[:-2])
        elif val.endswith("Ki"):
            num = float(val[:-2]) / 1024
        else:
            num = float(val)  # fallback if no suffix

        # thresholds in MB
        if num < 2000:
            return 'background-color: red; color: white; font-weight: bold;'
        elif num < 4000:
            return 'background-color: orange; color: black; font-weight: bold;'
        else:
            return 'background-color: green; color: white; font-weight: bold;'
    except:
        return ''

def disk_color(val):
    try:
        num = float(val[:-1])
        unit = val[-1].upper()
        if unit == 'G':
            num *= 1024
        elif unit == 'T':
            num *= 1024 * 1024
        # thresholds in MB
        if num < 1024:
            return 'background-color: red; color: white; font-weight: bold;'
        elif num < 10240:
            return 'background-color: orange; color: black; font-weight: bold;'
        else:
            return 'background-color: green; color: white; font-weight: bold;'
    except:
        return ''

# === Page Config ===
st.set_page_config(
    page_title="Machine usage dashboard",
    page_icon=":chart_with_upwards_trend:",
    layout="wide",
)

# Inject CSS for bold/dark headers
st.markdown("""
    <style>
    thead tr th {
        font-weight: bold !important;
        background-color: #000000 !important;
        color: white !important;
    }
    tbody tr td {
        color: white !important;
    }
    </style>
""", unsafe_allow_html=True)

st.header("WELCOME TO MY :green[PYBASH] DASHBOARD", anchor=False, divider='green', text_alignment='center')
st_autorefresh(interval=5000, key="refresh_dashboard")

result = subprocess.run(['./usage_bash.sh'], capture_output=True, text=True)
if result.returncode != 0:
    st.error(f"Script failed: {result.stderr}")
    st.stop()

output = result.stdout
if not output.strip():
    st.warning("No data received from usage_bash.sh")
    st.stop()

processed_result = process_data(output)
if len(processed_result) == 0:
    st.stop()

# === Display Tables with Conditional Coloring ===
styled_cpu = processed_result[0].style.applymap(cpu_color, subset=['%CPU'])
st.subheader("CPU Usage", anchor=False, text_alignment='left')
st.dataframe(styled_cpu)

styled_ram = processed_result[1].style.applymap(ram_color, subset=['Available'])
st.subheader("Memory Usage", anchor=False, text_alignment='left')
st.dataframe(styled_ram)

styled_disk = processed_result[2].style.applymap(disk_color, subset=['Available'])
st.subheader("Disk Usage", anchor=False, text_alignment='left')
st.dataframe(styled_disk)

recipient = st.text_input("Enter recipient Gmail address")
if st.button("Send Screenshot to Gmail"):
    if not recipient.strip():
        st.warning("Please enter a valid Gmail address above.")
    else:
        screenshot_path = "extras/screenshot.png"
        pyautogui.screenshot(screenshot_path)
        success, msg = gmail_helper.send_email(
            recipient,
            "Dashboard Screenshot",
            "Here is your dashboard snapshot.",
            attachment_path=screenshot_path
        )
        if success:
            st.success(msg)
        else:
            st.warning(msg)