# 📄 Enterprise Document Q&A Assistant

An AI-powered document intelligence tool built with **Python**, **Streamlit**, and the **Google Gemini API**. Designed to help enterprise teams extract instant answers from internal SOPs, policy manuals, and PDF contracts.

## 🚀 Features
- **PDF Text Extraction:** Parses multi-page PDF documents cleanly using `pypdf`.
- **Context-Grounded Answers:** Uses Gemini 2.5 Flash with strict system prompting to prevent hallucinations and answer only from uploaded enterprise context.
- **Interactive Web UI:** Clean, lightweight frontend built with Streamlit.

## 🛠️ Tech Stack
- **Language:** Python 3.10+
- **LLM:** Google Gemini API (`google-genai`)
- **Frontend:** Streamlit
- **Document Parsing:** PyPDF

## 💻 How to Run Locally
1. Clone the repository:
   ```bash
   git clone https://github.com
   cd enterprise-doc-assistant
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   streamlit run app.py
   ```
