from langchain_core.tools import tool


@tool
def buscar_documentacao(termo: str) -> str:
    """
    Busca simulada em uma base de conhecimento interna.
    """
    base = {
        "langgraph": "LangGraph é um framework para criar agentes com fluxo e estado.",
        "react": "ReAct combina raciocínio do LLM com execução de ferramentas.",
        "langchain": "LangChain é um framework para aplicações com LLMs.",
    }

    termo = termo.lower()

    for chave, valor in base.items():
        if chave in termo:
            return f"[resultado:{chave}] {valor}"

    return "Nenhum resultado encontrado."
