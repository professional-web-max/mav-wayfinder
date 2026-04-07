# 🦅 Mav-Wayfinder

**A RAG-Powered Intelligent Navigator for UT Arlington Campus Life**

Felton Walton | Generative AI Project | Spring 2026

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

Enter your OpenAI API key in the sidebar and start asking questions!

## Project Structure

```
mav-wayfinder/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── data/
│   ├── uta_knowledge.txt     # Curated UTA knowledge base
│   ├── evaluation_dataset.csv # 550-row test dataset
│   └── vectorstore/         # FAISS index (auto-generated)
├── prompts/
│   └── prompt_log.md        # Prompt engineering evolution
└── evaluation/
    ├── evaluation_report.md  # Testing results & metrics
    └── ethical_reflection.md # 500-word ethical analysis
```

## Tech Stack
- **LLM:** GPT-4o-mini (via OpenAI API)
- **Embeddings:** text-embedding-3-small
- **Vector Store:** FAISS
- **Framework:** LangChain
- **Frontend:** Streamlit
- **Data:** Scraped from official UTA websites
