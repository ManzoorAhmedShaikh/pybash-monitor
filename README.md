# PyBash Dashboard

<p align="center">
  <img src="extras/Main.png" alt="PyBash Dashboard Screenshot" width="650"/>
</p>

A Streamlit dashboard that visualizes **CPU, RAM, and Disk usage** using a Bash script, with conditional coloring for quick health checks.  
It also supports **auto-refresh every 5 seconds** and optional **Gmail API integration** to send dashboard snapshots via email.

---

## 🚀 Features
- CPU, RAM, and Disk usage displayed in interactive tables.
- Conditional coloring for CPU, RAM and Disk.
- Auto-refresh every 5 seconds.
- Optional Gmail API integration for sending emails.

---

## 📂 Project Structure
```
├── usage_bash.sh         # Bash script for system stats
├── pybash_app.py         # Main Streamlit dashboard
├── gmail_helper.py       # Gmail API helper functions
├── credentials.json      # OAuth credentials (user-provided, not in repo)
├── token.json            # Generated after first Gmail login
└── README.md             # Overview file
```


---

## 🛠️ Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/ManzoorAhmedShaikh/pybash-monitor
cd pybash-monitor
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```
Minimal requirements:
```bash
streamlit
pandas
streamlit-autorefresh
google-api-python-client
google-auth-httplib2
google-auth-oauthlib
```

### 3. Make Bash Script Executable
```bash
chmod +x usage_bash.sh
```

### 4. Run the Dashboard
```bash
streamlit run pybash_app.py
```

## 📧 Gmail API Setup (Optional)
If you want to enable the Send to Gmail button:
- Go to Google Cloud Console (console.cloud.google.com in Bing).
- Create a new project.
- Enable Gmail API under API & Services → Library.
- Create credentials:
- Go to API & Services → Credentials → Create Credentials → OAuth Client ID.
- Choose Desktop App (Simplest).
- Download the `credentials.json` file.
- Place `credentials.json` in the project root.
- First time you run, you’ll be asked to log in via browser.
- A `token.json` file will be created automatically for future runs.


## 🔒 Security Notes
Never commit credentials.json or token.json to GitHub.\
All secrets stay outside your main app (gmail_helper.py handles them).\
If no credentials are present, the app still runs as Gmail features are simply disabled.

## ⭐ Star & Contribute
If you find this project useful, please star the repository on GitHub as it helps others discover **PyBash Dashboard**!

Contributions are welcome:
- Open issues for bugs or feature requests.
- Fork the repo and submit pull requests with improvements.
- Share ideas for new features (e.g., percentage-based disk usage, screenshot attachments, etc).