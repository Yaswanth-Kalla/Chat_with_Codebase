import requests

from vector_store import main
from hybrid_search import hybrid_search, build_bm25
from code_graph import build_code_graph
from file_loader import get_code_files
from context_expander import expand_context


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3"


def get_relevant_graph_info(graph, retrieved_files):
    """
    Only include graph info for relevant files
    """
    graph_info = ""

    for file in retrieved_files:
        if file in graph:
            info = graph[file]
            graph_info += f"\nFile: {file}\n"
            graph_info += f"Functions: {info['functions']}\n"
            graph_info += f"Imports: {info['imports']}\n"

    return graph_info


def generate_answer(query, context_chunks, chat_history, graph, retrieved_files):
    # 🔥 Limit context size
    context = "\n\n".join(context_chunks[:4])

    # 🔥 Limit history
    history_text = "\n".join(chat_history[-6:])

    # 🔥 Filtered graph info
    graph_info = get_relevant_graph_info(graph, retrieved_files)

    prompt = f"""
You are a helpful code assistant.

RULES:
- Use the provided code context as the primary source
- You MAY combine information across files
- Do NOT invent functions or endpoints not present
- If unsure, say "Not enough information"
- Keep answers clear and structured

Conversation:
{history_text}

Relevant Code Structure:
{graph_info}

Code context:
{context}

Question:
{query}

Answer:
"""

    try:
        response = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()

        if "response" in data:
            return data["response"]
        elif "error" in data:
            return f"❌ Ollama Error: {data['error']}"
        else:
            return f"⚠️ Unexpected response: {data}"

    except Exception as e:
        return f"❌ Request failed: {str(e)}"


if __name__ == "__main__":
    repo_path = "D:/Institute/ML/stock_predictor_fastapi" # 🔧 update this

    # Step 1: Build vector index
    index, chunks, metadata = main(repo_path)

    # Step 2: Build BM25
    bm25 = build_bm25(chunks)

    # Step 3: Build graph
    files = get_code_files(repo_path)
    graph = build_code_graph(files)

    # Step 4: Chat memory
    chat_history = []

    print("\n🤖 Chat with your Codebase (Step 9: Context Expansion)! (type 'exit' to quit)\n")

    while True:
        query = input("💬 Ask: ")

        if query.lower() == "exit":
            break

        # 🔍 Step 5: Hybrid search
        results = hybrid_search(query, index, chunks, metadata, bm25)

        # 🔥 Step 6: Context expansion (NEW)
        context_chunks, retrieved_files = expand_context(results, graph)

        # 🧠 Step 7: Generate answer
        answer = generate_answer(
            query,
            context_chunks,
            chat_history,
            graph,
            retrieved_files
        )

        print("\n🧠 Answer:\n")
        print(answer)
        print("\n" + "=" * 60 + "\n")

        # 💾 Step 8: Update memory
        chat_history.append(f"User: {query}")
        chat_history.append(f"Assistant: {answer}")

        if len(chat_history) > 10:
            chat_history = chat_history[-10:]