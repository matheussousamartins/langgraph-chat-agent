# LangGraph Chat Agent

Agente conversacional construído com **LangGraph**, utilizando **estado tipado**, **memória persistente** e **ferramentas** para interações dinâmicas. Este projeto segue o padrão **ReAct (Reason + Act)**, permitindo que o agente raciocine e execute ações de forma autônoma.

Desenvolvido como um **estudo prático**, este repositório visa aprofundar a compreensão sobre o funcionamento de agentes baseados em grafos, explorando suas capacidades além das cadeias lineares tradicionais.

## Índice

- [Objetivo do Projeto](#objetivo-do-projeto)
- [Arquitetura Geral](#arquitetura-geral)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Estado da Aplicação](#estado-da-aplicação)
- [Ferramentas](#ferramentas)
- [Grafo LangGraph](#grafo-langgraph)
- [Memória Persistente](#memória-persistente)
- [Como Executar](#como-executar)
- [Exemplo de Uso](#exemplo-de-uso)
- [O que Aprendi com Este Projeto](#o-que-aprendi-com-este-projeto)

## Objetivo do Projeto

Este projeto tem como objetivo demonstrar, de forma clara e didática, os seguintes conceitos:

- Criação de um agente conversacional utilizando o framework **LangGraph**.
- Modelagem de **estado explícito** para gerenciar o contexto da aplicação.
- Controle de fluxo de execução através de **grafos** dinâmicos.
- Integração e utilização de **ferramentas** externas pelo agente.
- Implementação de **memória persistente** para manter o histórico de conversas entre múltiplas execuções.

## Arquitetura Geral

A arquitetura do agente é baseada no padrão **ReAct (Reason + Act)**, que permite ao modelo alternar entre raciocínio e execução de ações. O fluxo lógico pode ser visualizado da seguinte forma: 

![Diagrama de Visão](docs/agent.png)
```

**Raciocínio (Reason):** O Large Language Model (LLM) toma decisões com base no contexto atual da conversa.

**Ação (Act):** O agente executa ferramentas externas conforme solicitado pelo LLM, integrando funcionalidades adicionais ao seu comportamento.

## Estrutura do Projeto

A organização do projeto segue a seguinte estrutura de diretórios e arquivos:

```
langgraph-chat-agent/
├── app.py            # Ponto de entrada principal da aplicação
├── graph.py          # Definição do grafo LangGraph e lógica de fluxo
├── state.py          # Definição do estado tipado da aplicação
├── tools.py          # Implementação das ferramentas utilizadas pelo agente
├── requirements.txt  # Lista de dependências do projeto
└── README.md         # Documentação do projeto
```

## Estado da Aplicação

O estado global da aplicação é definido no arquivo `state.py` e gerenciado por um `TypedDict`:

```python
from typing import Sequence, TypedDict, Annotated
from langchain_core.messages import BaseMessage
from langgraph.graph import add_messages

class AppState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    steps: int
```

-   `messages`: Armazena o histórico completo da conversa, sendo automaticamente acumulado a cada nó executado através do `add_messages`.
-   `steps`: Um contador que registra o número de execuções do agente, útil para depuração e controle de loops.

## Ferramentas

As ferramentas são funções Python decoradas com `@tool`, permitindo que o agente interaja com sistemas externos ou execute tarefas específicas. O modelo decide quando e qual ferramenta chamar, e o LangGraph gerencia a execução automática via `ToolNode`.

Exemplo de uma ferramenta:

```python
from langchain_core.tools import tool

@tool
def buscar_documentacao(termo: str) -> str:
    """Busca informações na documentação do projeto ou em fontes externas."""
    # Lógica de busca da documentação
    return f"Resultado da busca por: {termo}"
```

## Grafo LangGraph

O grafo do LangGraph é composto por dois nós principais que orquestram o fluxo de execução do agente:

-   **`agent`**: Responsável por invocar o modelo de linguagem (LLM) para processar a entrada e gerar uma resposta ou uma solicitação de ferramenta.
-   **`tools`**: Executa as ferramentas solicitadas pelo modelo de linguagem, processando os resultados e retornando-os ao agente.

O controle de fluxo entre esses nós é realizado por uma função condicional que verifica se a última mensagem gerada pelo LLM contém `tool_calls`, determinando se uma ferramenta deve ser executada ou se a resposta final deve ser retornada.

## Memória Persistente

Para manter o contexto da conversa entre múltiplas interações, o projeto utiliza um `checkpointer` em memória (`MemorySaver`). Este mecanismo permite que o agente:

-   Lembre-se de conversas anteriores.
-   Responda a perguntas que dependem do histórico da interação.
-   Compartilhe contexto e informações relevantes entre diferentes execuções.

A memória é associada a um `thread_id` configurável, garantindo que cada conversa seja isolada e persistida individualmente:

```python
config = {
    "configurable": {
        "thread_id": "usuario-1" # Pode ser dinamicamente gerado ou associado a um usuário
    }
}
```

## Como Executar

Siga os passos abaixo para configurar e executar o projeto localmente:

### 1. Instale as dependências

```bash
pip install -r requirements.txt
```

### 2. Configure a API Key

Crie um arquivo `.env` na raiz do projeto e adicione sua chave de API do OpenAI:

```dotenv
OPENAI_API_KEY=sua_chave_aqui
```

### 3. Execute o projeto

```bash
python app.py
```

## Exemplo de Uso

Veja um exemplo de interação com o agente, demonstrando a persistência da memória:

**Primeira interação:**

-   **Usuário:** `O que é LangGraph?`
-   **Assistente:** `LangGraph é um framework para criar agentes com fluxo e estado.`

**Segunda interação (sem reenviar histórico):**

-   **Usuário:** `Qual foi minha primeira pergunta?`
-   **Assistente:** `Sua primeira pergunta foi "O que é LangGraph?"`

## O que Aprendi com Este Projeto

Durante o desenvolvimento deste projeto, foram explorados e compreendidos os seguintes conceitos chave:

-   A distinção fundamental entre `state` (estado da aplicação) e `runtime config` (configuração de execução).
-   Como o LangGraph utiliza grafos para controlar de forma eficiente o fluxo de execução de agentes.
-   O funcionamento prático e as vantagens do padrão **ReAct** para agentes inteligentes.
-   A capacidade de chamada automática de ferramentas pelo agente, expandindo suas funcionalidades.
-   Métodos de persistência de memória utilizando `checkpoints` para manter o contexto da conversa.


