# 🌍 TransLingua: AI-Powered Multi-Language Translator

TransLingua is a modern, user-friendly web application built with **Streamlit** and powered by **Google Gemini AI** (`google-genai` SDK). It allows users to seamlessly translate text between a wide variety of global and regional languages with high accuracy and contextual understanding.

---

## ✨ Features

- **Multi-Language Support**: Supports 16+ major global and regional languages (English, Hindi, French, Spanish, German, Telugu, Tamil, Kannada, Malayalam, Marathi, Chinese, Japanese, Korean, Arabic, Portuguese, Russian).
- **Powered by Gemini AI**: Leverages Google's `gemini-flash-latest` model for fast, accurate, and contextually aware translations.
- **Clean & Intuitive Interface**: Simple Streamlit UI with source and target language selection.
- **Easy Setup**: Minimal dependencies with environment variable configuration for secure API key management.

---

## 🛠️ Tech Stack

- **Frontend / Framework**: [Streamlit](https://streamlit.io/)
- **AI Model & SDK**: [Google Gemini AI API](https://ai.google.dev/) (`google-genai` Python SDK)
- **Environment Management**: `python-dotenv`
- **Language**: Python 3.9+

---

## 📁 Project Structure

```text
TransLingua/
├── app.py              # Main Streamlit web application
├── list_models.py      # Utility script to list available Gemini models
├── .env                # Environment variables (API key - do not commit)
├── README.md           # Project documentation
└── venv/               # Python virtual environment
```

---

## 🚀 Getting Started

Follow these steps to set up and run TransLingua locally on your machine.

### 1. Prerequisites

Make sure you have Python installed (Python 3.9 or higher recommended).

### 2. Clone / Open the Project Directory

```bash
cd TransLingua
```

### 3. Create & Activate a Virtual Environment

On Windows (PowerShell):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

On macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

Install the required Python packages:

```bash
pip install streamlit google-genai python-dotenv
```

### 5. Configure Your Gemini API Key

1. Obtain an API key from [Google AI Studio](https://aistudio.google.com/).
2. Create a `.env` file in the root directory of the project:

```env
GOOGLE_API_KEY=your_actual_gemini_api_key_here
```

---

## 🏃 Running the Application

Launch the Streamlit app using the following command:

```bash
streamlit run app.py
```

The application will automatically open in your default browser at `http://localhost:8501`.

---

## 💡 Usage Guide

1. Enter or paste the text you want to translate into the text box.
2. Select the **Source Language** from the dropdown menu.
3. Select the **Target Language** from the dropdown menu.
4. Click the **Translate** button.
5. The translated result will be displayed on the screen instantly.

---

## 📜 License

This project is open-source and available under the [MIT License](LICENSE).

---

## 🤝 Acknowledgments

- [Google Gemini AI](https://ai.google.dev/) for providing LLM capabilities.
- [Streamlit](https://streamlit.io/) for the UI application framework.
