"""
Mav-Wayfinder: A RAG-Powered Intelligent Navigator for UT Arlington Campus Life
Built by Felton Walton — Generative AI Project, Spring 2026
"""

import os
import streamlit as st
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# --- Config ---
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
KNOWLEDGE_FILE = os.path.join(DATA_DIR, "uta_knowledge.txt")
VECTORSTORE_DIR = os.path.join(DATA_DIR, "vectorstore")

# --- Page Config ---
st.set_page_config(
    page_title="Mav-Wayfinder 🏫",
    page_icon="🐴",
    layout="centered"
)

# --- Custom CSS with UTA Campus Background ---
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, rgba(10,22,40,0.92) 0%, rgba(10,22,40,0.97) 40%, #0a1628 70%),
                    url('https://cdn.prod.web.uta.edu/-/media/project/website/homepage/overhaul/footer-sunset.jpg');
        background-size: cover;
        background-position: center top;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }
    h1 { color: #0064B1 !important; }
    .stChatMessage { 
        border-radius: 10px; 
        backdrop-filter: blur(5px);
    }
    .source-box {
        background-color: #1a2a4a;
        border-left: 3px solid #0064B1;
        padding: 8px 12px;
        margin-top: 8px;
        border-radius: 4px;
        font-size: 0.85em;
        color: #a0b0c0;
    }
    /* Force dark on all elements for mobile */
    .stApp, .stApp * { color-scheme: dark; }
    .stSidebar { background-color: rgba(10,22,40,0.95) !important; }
    .stChatInput > div { background-color: #1a2a4a !important; }
    
    /* UTA branded header bar */
    .uta-header {
        background: linear-gradient(135deg, #0064B1 0%, #003a6b 100%);
        padding: 20px 30px;
        border-radius: 12px;
        margin-bottom: 20px;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0,100,177,0.3);
    }
    .uta-header h1 {
        color: white !important;
        margin: 0 !important;
        font-size: 2.2em !important;
    }
    .uta-header p {
        color: rgba(255,255,255,0.8);
        margin: 5px 0 0 0;
        font-size: 1.05em;
    }
</style>
""", unsafe_allow_html=True)

# --- Header ---
st.markdown("""
<div class="uta-header">
    <h1>🐴 Mav-Wayfinder</h1>
    <p>Your AI Campus Navigator for UT Arlington — Powered by RAG</p>
</div>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.header("⚙️ Settings")
    # Read API key from Streamlit secrets first, then env, then manual input
    default_key = ""
    if hasattr(st, "secrets") and "OPENAI_API_KEY" in st.secrets:
        default_key = st.secrets["OPENAI_API_KEY"]
    elif os.getenv("OPENAI_API_KEY"):
        default_key = os.getenv("OPENAI_API_KEY")
    
    if default_key:
        api_key = default_key
        st.success("✅ API Key loaded from secrets")
    else:
        api_key = st.text_input("OpenAI API Key", type="password")
    
    st.divider()
    st.header("📊 About")
    st.markdown("""
    **Mav-Wayfinder** is a Retrieval-Augmented Generation (RAG) system 
    trained on official UT Arlington resources including:
    - 🅿️ Parking Rules & Permits
    - 🏠 Housing & Residence Halls
    - 🚭 Smoking & Tobacco Policy
    - 🔫 Weapons & Campus Carry
    - 🏥 Health Services & Pharmacy
    - 🧠 Counseling (CAPS)
    - 🆘 Emergency & Safety
    - 💰 Tuition & Financial Aid
    - 📅 Academic Calendar
    - 📚 Library Services
    - 🏋️ Campus Rec & MAC Gym
    - 🏀 Athletics & Sports
    - 🎓 Admissions & Requirements
    - 📖 Degree Requirements
    - 💼 Career Services & Jobs
    - 📱 IT, Wi-Fi & Canvas
    - 🏛️ Schools & Colleges
    - 🤝 Student Orgs & Greek Life
    - ♿ Disability Services
    - 🍽️ Dining & Meal Plans
    - 🚌 Bus Routes
    - 🗺️ Campus Maps & Locations
    
    Built with: LangChain, OpenAI, FAISS, Streamlit
    """)
    
    st.divider()
    st.markdown("**Felton Walton** | Spring 2026")
    st.markdown("[UTA Website](https://www.uta.edu)")

# --- Build or load vector store ---
@st.cache_resource
def build_vectorstore(_api_key):
    """Load knowledge base, chunk it, embed it, store in FAISS."""
    embeddings = OpenAIEmbeddings(api_key=_api_key, model="text-embedding-3-small")
    
    # Check for cached vectorstore
    if os.path.exists(VECTORSTORE_DIR):
        return FAISS.load_local(VECTORSTORE_DIR, embeddings, allow_dangerous_deserialization=True)
    
    # Load and chunk the knowledge base
    with open(KNOWLEDGE_FILE, "r") as f:
        raw_text = f.read()
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        separators=["\n## ", "\n### ", "\n\n", "\n", " "]
    )
    chunks = splitter.create_documents([raw_text])
    
    # Build FAISS index
    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(VECTORSTORE_DIR)
    
    return vectorstore

# --- RAG Chain ---
def build_rag_chain(vectorstore, api_key):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
    
    llm = ChatOpenAI(
        api_key=api_key,
        model="gpt-4o-mini",
        temperature=0.3
    )
    
    template = """You are Mav-Wayfinder, the official AI campus navigator for UT Arlington (UTA).
Your job is to help students, faculty, and visitors with campus-related questions.

RULES:
1. ONLY answer based on the provided context from official UTA documents.
2. If the answer is NOT in the provided context, say: "I don't have that information in my UTA database. Please contact the UTA Help Desk at 817-272-2208 or visit https://www.uta.edu for more details."
3. Be friendly, concise, and helpful — like a knowledgeable campus guide.
4. When mentioning locations, include helpful details like nearby landmarks.
5. Always cite the type of source (e.g., "According to UTA Parking Rules..." or "Per the Housing website...").
6. Use Maverick spirit! 🐴

CONTEXT FROM UTA DOCUMENTS:
{context}

STUDENT QUESTION: {question}

HELPFUL ANSWER:"""

    prompt = ChatPromptTemplate.from_template(template)
    
    def format_docs(docs):
        return "\n\n---\n\n".join(doc.page_content for doc in docs)
    
    chain = (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    
    return chain, retriever

# --- Main App Logic ---
if not api_key:
    st.warning("⚠️ Please enter your OpenAI API key in the sidebar to get started.")
    st.stop()

try:
    vectorstore = build_vectorstore(api_key)
    chain, retriever = build_rag_chain(vectorstore, api_key)
except Exception as e:
    st.error(f"Error initializing: {e}")
    st.stop()

# --- Chat Interface ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hey there, Maverick! 🐴 I'm **Mav-Wayfinder**, your AI campus navigator for UT Arlington. I know about **22+ topics** — parking, housing, smoking policy, campus carry, health services, counseling, tuition, financial aid, the academic calendar, libraries, the gym, athletics, admissions, careers, Greek life, and more!\n\n**Try asking:**\n- Can I smoke or vape on campus?\n- What are the gun policies at UTA?\n- How much is tuition for in-state students?\n- When is spring break 2026?\n- Where is the counseling center?\n- What are the MAC gym hours?\n- Is there a food pantry on campus?\n- How do I find jobs or internships?\n- What sports teams does UTA have?"}
    ]

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if question := st.chat_input("Ask about UTA campus..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    
    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Searching UTA resources..."):
            try:
                response = chain.invoke(question)
                
                # Get source documents for transparency
                source_docs = retriever.invoke(question)
                sources_text = ""
                if source_docs:
                    sources_text = "\n\n---\n*📚 Sources retrieved from UTA knowledge base (" + str(len(source_docs)) + " chunks matched)*"
                
                full_response = response + sources_text
                st.markdown(full_response)
                st.session_state.messages.append({"role": "assistant", "content": full_response})
                
            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {e}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# --- Footer ---
st.divider()
st.markdown("""
<div style="text-align: center; padding: 10px; color: #607080; font-size: 0.85em;">
    🐴 Mav-Wayfinder v2.0 | Data sourced from official UTA websites | Not an official UTA product<br>
    Built by Felton Walton | Generative AI — Spring 2026 | UT Arlington
</div>
""", unsafe_allow_html=True)
