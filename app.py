import streamlit as st
from google import genai
from pypdf import PdfReader

st.set_page_config(page_title="Enterprise Document Assistant", page_icon="📄")
st.title("📄 Enterprise Document Q&A Assistant")
st.caption("Upload internal PDFs, SOPs, or contracts and query them using Gemini AI.")


with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter your Google Gemini API Key", type="password")
    st.markdown("[Get a free API key from Google AI Studio](https://google.com)")

def extract_text_from_pdf(uploaded_file):
    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

uploaded_file = st.file_uploader("Upload an Enterprise Document (PDF)", type=["pdf"])

if uploaded_file and api_key:
    with st.spinner("Processing document..."):
        document_text = extract_text_from_pdf(uploaded_file)
    
    st.success(f"Loaded '{uploaded_file.name}' ({len(document_text)} characters)")
    
    user_question = st.text_input("Ask a question about this document:")
    
    if user_question:
        with st.spinner("Analyzing document..."):
            try:
                client = genai.Client(api_key=api_key)
                prompt = f"""
                You are an enterprise AI assistant. Answer the user's question strictly based on the provided document context. 
                If the answer is not in the document, state that clearly.

                Document Context:
                {document_text[:30000]}

                Question: {user_question}
                """
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",

                    contents=prompt,
                )
                st.markdown("### Answer")
                st.write(response.text)
            except Exception as e:
                st.error(f"Error communicating with Gemini API: {e}")
elif uploaded_file and not api_key:
    st.warning("Please enter your Gemini API key in the sidebar to run queries.")
