from llama_cpp import Llama

# Load LLM once (IMPORTANT: do this only once)
llm = Llama(
    model_path="models/llm/Qwen2.5-3B-Instruct-Q5_K_M.gguf",
    n_ctx=4096,          # enough for RAG context
    n_threads=6,         # adjust if CPU has more cores
    n_batch=256,         # safe for 12 GB RAM
    temperature=0.2,     # factual, low hallucination
    top_p=0.9,
    repeat_penalty=1.1,
    verbose=False
)


def generate(prompt: str, max_tokens: int = 512) -> str:
    """
    Generates text from the LLM
    """
    output = llm(
        prompt,
        max_tokens=max_tokens,
        stop=[
            "<|endoftext|>",
            "### Instruction",
            "### Question",
            "### Answer"
        ]
    )

    return output["choices"][0]["text"].strip()


def answer_from_context(question: str, contexts: list, max_chunks: int = 3) -> str:
    """
    Uses top-N chunks to answer the question
    """

    context_text = ""
    for c in contexts[:max_chunks]:
        context_text += f"[Page {c['page']}]\n{c['text']}\n\n"

    prompt = f"""### Instruction
You are a helpful assistant answering questions strictly based on the provided document context.

Rules:
- Use ONLY the context below.
- Do NOT invent information.
- If the answer is not found, say:
  "Not found in the provided document."
- Be clear and concise.

### Context
{context_text}

### Question
{question}

### Answer
"""

    return generate(prompt)
    