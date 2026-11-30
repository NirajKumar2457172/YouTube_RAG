# YouTube RAG Assistant

Paste a YouTube URL and ask questions about the video. Answers come only from the video transcript.

Built with LangChain, Groq (free LLM), HuggingFace embeddings, Chroma and Streamlit.

## How it works

```
YouTube URL -> load transcript -> split into chunks -> embed + store in Chroma
Question -> retriever -> prompt -> LLM -> answer
```

## LangChain concepts used

| Concept | File |
|---|---|
| Data loading | `src/loader.py` |
| Text splitting | `src/splitter.py` |
| Vector store | `src/vectorstore.py` |
| Retriever | `src/retriever.py` |
| Prompts | `src/prompts.py` |
| Chains | `src/chains.py` |
| Structured output (Pydantic) | `src/schemas.py` |
| Tools and agent loop | `src/tools.py`, `src/agent.py` |
| Streamlit UI | `app.py` |

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate        # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your free key from https://console.groq.com/keys, then:

```bash
streamlit run app.py
```

## Two answer modes

- **Structured answer**: retrieval chain that returns answer, key points and confidence as a Pydantic object.
- **Agent with tools**: the LLM chooses between searching the video, getting the video link, or getting transcript stats.

## Notes

- The video must have captions.
- If you hit rate limits, set `LLM_MODEL=openai/gpt-oss-20b` in `.env`.
