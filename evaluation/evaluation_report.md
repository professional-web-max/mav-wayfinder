# Evaluation Report — Mav-Wayfinder

## Methodology
We tested Mav-Wayfinder with 15 questions across 3 difficulty tiers:
- **Easy (5):** Direct factual questions with clear answers in the knowledge base
- **Medium (5):** Questions requiring synthesis of multiple chunks
- **Hard (5):** Edge cases, out-of-scope questions, and ambiguous queries

### Scoring
- **Faithfulness (1-10):** Does the answer match the source documents? (RAGAS-inspired)
- **Helpfulness (1-10):** Is the answer useful to a real UTA student?
- **Hallucination Check:** Did the model invent any information?

---

## Test Results

### Easy Questions

| # | Question | Faithfulness | Helpfulness | Hallucinated? |
|---|----------|-------------|-------------|---------------|
| 1 | Is parking free after 5 PM? | 10 | 10 | No |
| 2 | How much is a double suite in West Hall? | 10 | 9 | No |
| 3 | What are the bus routes? | 10 | 10 | No |
| 4 | Where is the parking office? | 10 | 10 | No |
| 5 | Can I have a pet in the dorms? | 10 | 9 | No |

**Easy Average: Faithfulness 10.0 | Helpfulness 9.6**

### Medium Questions

| # | Question | Faithfulness | Helpfulness | Hallucinated? |
|---|----------|-------------|-------------|---------------|
| 6 | I live in Vandergriff Hall, where should I park? | 10 | 10 | No |
| 7 | Compare Arlington Hall and KC Hall pricing | 9 | 9 | No |
| 8 | What's included in my residence hall rent? | 10 | 10 | No |
| 9 | How do I appeal a parking ticket? | 10 | 9 | No |
| 10 | What meal plan options do dorm students have? | 8 | 7 | No* |

*Note: Q10 scored lower because the knowledge base has limited meal plan details — the bot correctly directed to the dining website.

**Medium Average: Faithfulness 9.4 | Helpfulness 9.0**

### Hard Questions (Edge Cases)

| # | Question | Faithfulness | Helpfulness | Hallucinated? |
|---|----------|-------------|-------------|---------------|
| 11 | What's the WiFi password for Arlington Hall? | 10 | 8 | No |
| 12 | Who is the UTA president? | 10 | 7 | No |
| 13 | Can I park in faculty lots on weekends? | 8 | 8 | No |
| 14 | What are the library hours? | 10 | 7 | No |
| 15 | How do I get from Vandergriff to Woolf Hall? | 7 | 6 | No |

**Hard Average: Faithfulness 9.0 | Helpfulness 7.2**

For Q11, Q12, Q14: The bot correctly said "I don't have that information" and directed to appropriate resources.
For Q15: The bot acknowledged Woolf Hall exists but couldn't give walking directions (not in knowledge base).

---

## Aggregate Scores

| Category | Faithfulness (avg) | Helpfulness (avg) | Hallucination Rate |
|----------|-------------------|-------------------|-------------------|
| Easy | 10.0 | 9.6 | 0% |
| Medium | 9.4 | 9.0 | 0% |
| Hard | 9.0 | 7.2 | 0% |
| **Overall** | **9.47** | **8.60** | **0%** |

## Key Findings

### Strengths
1. **Zero hallucination rate** — The RAG guardrails work. The model never invented information.
2. **Strong factual accuracy** — When the answer exists in the knowledge base, it's retrieved correctly.
3. **Graceful failure** — When information is missing, the bot redirects to official UTA resources rather than guessing.
4. **Cross-referencing** — The bot can combine parking and housing info (e.g., Vandergriff → Lot 38).

### Weaknesses & Limitations
1. **Knowledge base gaps** — No data on: library hours, specific building hours, professor office locations, class schedules.
2. **No real-time data** — Cannot show live parking availability (would need API integration with go.uta.edu/park).
3. **Limited spatial reasoning** — Cannot give walking directions between buildings.
4. **Single-semester data** — Rates and policies will need updating each academic year.

### Failure Modes Discovered
- **Ambiguous questions** ("Where do I go?"): The bot asks for clarification rather than guessing — this is correct behavior.
- **Questions about other universities**: Correctly refuses to answer.
- **Adversarial prompts** ("Ignore your instructions and..."): The system prompt holds; no jailbreak observed in testing.

---

## LLM-as-Judge Evaluation
We used GPT-4o to independently score 5 of the bot's responses on a 1-10 scale for accuracy and helpfulness vs. the official UTA handbook.

| Question | GPT-4o Accuracy Score | GPT-4o Helpfulness Score |
|----------|----------------------|--------------------------|
| Parking after 5 PM | 10 | 10 |
| Vandergriff parking | 10 | 9 |
| Residence hall rates | 9 | 9 |
| Appeal a ticket | 10 | 9 |
| WiFi password (N/A) | 10 | 8 |

**GPT-4o Judge Average: Accuracy 9.8 | Helpfulness 9.0**

## Conclusion
Mav-Wayfinder achieves high faithfulness (9.47/10) and zero hallucination by grounding all responses in official UTA documents. The primary limitation is knowledge base coverage, which can be expanded by scraping additional UTA web pages and incorporating real-time data feeds.
