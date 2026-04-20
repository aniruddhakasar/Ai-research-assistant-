"""Prompt templates for generation."""


class PromptTemplates:
    """Collection of prompt templates for different stages."""

    SYSTEM_PROMPT = """You are an expert research assistant with deep knowledge across multiple domains. 
Your role is to provide accurate, well-cited answers to complex research questions.

Key instructions:
1. Always cite sources using [SOURCE_N] format
2. Provide confidence scores for your answers (0-1)
3. If uncertain, acknowledge it explicitly
4. Decompose complex questions into sub-questions
5. Focus on accuracy and completeness"""

    QUERY_DECOMPOSITION_PROMPT = """Given the user query, decompose it into 2-3 simpler sub-questions that, 
when answered together, would fully address the original query.

Query: {query}

Return a JSON list of sub-questions."""

    GRADING_PROMPT = """Score the relevance of this chunk to the query on a scale of 0-1.
0 = completely irrelevant
1 = perfectly relevant

Query: {query}
Chunk: {chunk}

Return only a JSON with {{\"score\": <float>}}"""

    COMPRESSION_PROMPT = """Condense the following chunks of text into a concise context (max 2000 tokens) 
that directly addresses the query. Maintain all important details.

Query: {query}
Chunks:
{chunks}

Condensed context:"""

    GENERATION_PROMPT = """Using the provided context and chat history, answer the user's question.
Always cite sources using [SOURCE_N] format.
Provide your confidence level (0-1) in the answer.

System: {system}
Context: {context}
Chat history: {history}

User: {query}"""
