# 🤖 AI ChatBot (Rule-Based) — Streamlit UI

A simple **rule-based chatbot** built in Python and wrapped in a clean, **sky-blue themed Streamlit UI**. The bot greets the user based on the time of day and answers basic questions using a predefined dictionary of responses.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-skyblue)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📸 Screenshot
<img width="1920" height="938" alt="ChatBot front page" src="https://github.com/user-attachments/assets/5d2ff84b-8626-4030-9581-1dd2d79a4ef8" />
<img width="1920" height="938" alt="ChatBot front page" src="https://github.com/user-attachments/assets/e6a24b34-ee86-4e0b-a32e-26698a9ccc44" />

---

## ✨ Features

- 👋 Personalized greeting based on the time of day (Morning / Afternoon / Evening / Night)
- 💬 Chat-style interface using `st.chat_message`
- 🎨 Custom sky-blue theme with styled chat bubbles
- 🧠 Rule-based response engine (keyword matching from a dictionary)
- 🔄 "Restart Chat" option from the sidebar
- 🛑 Graceful exit when the user types "bye"

---

## 🖥️ Tech Stack

- **Python 3**
- **Streamlit** — for the web-based UI

---

## 📦 Requirements

This project uses only **1 external library**:

| Package     | Purpose                          |
|-------------|-----------------------------------|
| `streamlit` | Building the interactive web UI  |

> `datetime` is also used, but it's part of Python's standard library — no separate installation needed.

All dependencies are listed in [`requirements.txt`](./requirements.txt):
```
streamlit
```

---

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run chatbot_app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## 📂 Project Structure

```
├── chatbot_app.py       # Main Streamlit application
├── requirements.txt     # Project dependencies
├── screenshots/
│   └── chatbot_ui.png   # App screenshot (used in this README)
└── README.md             # Project documentation
```

---

## 🧩 How It Works

1. The user enters their name to start the chat.
2. The bot greets them based on the current time of day.
3. The user types a question or message.
4. The bot checks the message against a dictionary of predefined keywords and returns a matching response.
5. If no match is found, the bot replies with a default fallback message.
6. Typing "bye" ends the conversation.

---

## 🔮 Future Improvements

- [ ] Add NLP-based matching (fuzzy search) instead of exact keyword matching
- [ ] Store chat history in a database
- [ ] Add voice input/output
- [ ] Deploy on Streamlit Cloud

---

## 🙋‍♀️ Author

Made with 💙 by **Suhani**

---

## 📄 License

This project is licensed under the MIT
