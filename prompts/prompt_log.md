# Prompt Engineering Evolution Log — Mav-Wayfinder

## Iteration 1: Naive Prompt (No Guardrails)
```
You are a helpful assistant. Answer questions about UT Arlington.
```
**Problem:** The model "hallucinated" — it made up building hours, invented parking lot names, and gave wrong prices. No grounding in actual UTA data.

**Example Output:**
- Q: "Where should I park near the library?"
- A: "You can park in Lot 12 for free after 3 PM." ← WRONG. Parking is never free. Lot 12 doesn't exist by that name.

---

## Iteration 2: Adding Context Window (Basic RAG)
```
Answer the following question using only the provided context.

Context: {retrieved_chunks}

Question: {user_question}
```
**Improvement:** Answers now grounded in actual UTA documents. No more made-up lot names.
**Remaining Problem:** Answers were robotic, too long, and didn't acknowledge when info was missing — it would guess.

---

## Iteration 3: Adding Guardrails + Persona
```
You are Mav-Wayfinder, the AI campus navigator for UT Arlington.

RULES:
1. ONLY answer based on the provided context.
2. If the answer is NOT in the context, say "I don't have that information" and direct to UTA Help Desk.
3. Be friendly and concise.

Context: {context}
Question: {question}
```
**Improvement:** Model now refuses to answer when info isn't available. Much better tone.
**Remaining Problem:** Didn't cite sources. Didn't connect related info (e.g., housing + parking recommendations).

---

## Iteration 4: Chain-of-Thought + Source Citation
```
You are Mav-Wayfinder, the official AI campus navigator for UT Arlington (UTA).

RULES:
1. ONLY answer based on the provided context from official UTA documents.
2. If the answer is NOT in the provided context, say: "I don't have that information in my UTA database. Please contact the UTA Help Desk at 817-272-2208 or visit https://www.uta.edu"
3. Be friendly, concise, and helpful — like a knowledgeable campus guide.
4. When mentioning locations, include helpful details like nearby landmarks.
5. Always cite the type of source (e.g., "According to UTA Parking Rules...")
6. Use Maverick spirit! 🦅

CONTEXT FROM UTA DOCUMENTS:
{context}

STUDENT QUESTION: {question}

HELPFUL ANSWER:
```
**Improvement:** Now cites sources, connects related info, maintains personality. This is the production prompt.

---

## Iteration 5: Retrieval Tuning
Beyond prompt engineering, we also tuned the retrieval:
- **Chunk size:** Tested 250, 500, 1000 tokens. 500 tokens gave the best balance of specificity and context.
- **Chunk overlap:** 50 tokens to preserve context across chunk boundaries.
- **Top-K retrieval:** k=4 chunks gave sufficient context without overwhelming the model.
- **Embedding model:** text-embedding-3-small (cost-effective, good performance for domain-specific text).

## Key Lessons Learned
1. **RAG eliminates hallucination** — but only if the knowledge base is comprehensive.
2. **Persona in the prompt** dramatically improves user experience.
3. **Explicit refusal instructions** are critical — without Rule #2, the model guesses rather than admitting ignorance.
4. **Chunk size matters** — too small loses context, too large dilutes relevance.
5. **Source citation** builds user trust and enables verification.
