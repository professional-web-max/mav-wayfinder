# Ethical Reflection — Mav-Wayfinder

## Potential Biases

Mav-Wayfinder inherits biases from both its training data and its knowledge base. The underlying language model (GPT-4o-mini) was trained on internet text that may contain cultural, socioeconomic, and linguistic biases. While our RAG architecture constrains outputs to official UTA documents, the tone and framing of those documents themselves reflect institutional perspectives that may not equally represent all student experiences.

For example, the parking information assumes students have personal vehicles. International students, students from lower-income backgrounds, or students with disabilities may need different guidance entirely — such as accessible parking options, public transit connections to TRE stations, or ride-share resources. Our current knowledge base does not adequately address these alternative needs, which creates an accessibility gap in the system's usefulness.

Additionally, the system only operates in English. UT Arlington has a diverse international student population, and a monolingual system inherently excludes or disadvantages non-native English speakers who might benefit most from a campus navigation tool.

## Hallucination Risk

The most significant ethical concern with any AI campus assistant is the risk of providing incorrect information that students then act upon. A wrong answer about parking could result in a citation. Incorrect housing pricing could affect financial planning. Inaccurate policy information could lead to academic consequences.

We mitigated this through strict RAG guardrails: the system is instructed to only answer from retrieved context and to explicitly refuse when information is not available, directing users to official UTA resources. Our evaluation showed a 0% hallucination rate across 15 test questions. However, no AI system is perfectly reliable, and we clearly label Mav-Wayfinder as "Not an official UTA product" to ensure students verify critical information through official channels.

## Data Privacy Concerns

Mav-Wayfinder processes user queries through the OpenAI API, meaning student questions are transmitted to a third-party server. While OpenAI's API data usage policy states that API inputs are not used for training, students may unknowingly share personally identifiable information in their questions (e.g., "I live in Room 312 of Vandergriff Hall" or "My student ID is...").

A production deployment should implement: (1) input sanitization to strip potential PII before API calls, (2) clear privacy disclosures on the interface, (3) compliance with FERPA regulations regarding student educational records, and (4) ideally, a self-hosted model to keep all data on-campus infrastructure.

We do not store conversation logs or user data in the current prototype. However, any institutional deployment would need a formal data retention policy reviewed by UTA's legal and IT security teams.

## Environmental Impact

Running large language models has a measurable environmental cost. Each query to GPT-4o-mini requires computational resources in data centers that consume electricity and water for cooling. While GPT-4o-mini is more efficient than larger models, the cumulative impact scales with usage.

If Mav-Wayfinder were deployed campus-wide to UTA's approximately 44,000 students, even modest usage of 5 queries per student per week would generate roughly 220,000 API calls weekly. Using estimated figures from research on LLM energy consumption, this could consume approximately 50-100 kWh per week — equivalent to running about 2-3 average U.S. households.

To minimize environmental impact, we chose the smallest effective model (GPT-4o-mini rather than GPT-4o or GPT-4), implemented caching for the vector store to avoid redundant embedding computations, and designed the retrieval to use efficient similarity search (FAISS) rather than brute-force methods. A future optimization would be deploying a smaller, fine-tuned open-source model on local infrastructure powered by Iceland-style renewable energy — fitting given that UTA has its own sustainability initiatives.

## Conclusion

AI campus tools like Mav-Wayfinder offer genuine value in making institutional knowledge more accessible. However, responsible deployment requires ongoing attention to bias in source materials, robust safeguards against hallucination, strict privacy protections for student data, and honest accounting of environmental costs. The goal should be augmenting — not replacing — human campus advisors, ensuring students always have a path to verified, human-provided guidance.

*Word count: ~620*
