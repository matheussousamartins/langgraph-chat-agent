from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from tools import buscar_documentacao
from graph import create_react_graph
from state import AppState


def main():
    # Modelo
    model = ChatOpenAI(model="gpt-5-nano")
    model = model.bind_tools([buscar_documentacao])

    # Grafo
    app = create_react_graph(model, [buscar_documentacao])

    # Memória por usuário
    config = {"configurable": {"thread_id": "usuario-1"}}

    # Primeira interação
    state: AppState = {
        "messages": [HumanMessage(content="O que é LangGraph?")],
        "steps": 0,
    }

    result = app.invoke(state, config=config)
    print(result["messages"][-1].content)

    # Segunda interação 
    state = {
        "messages": [HumanMessage(content="Qual foi minha primeira pergunta?")],
        "steps": 0,
    }

    result = app.invoke(state, config=config)
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
