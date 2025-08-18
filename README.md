# Asimov Perplexity Local

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](./LICENSE)  
[![Made with LangGraph](https://img.shields.io/badge/Made%20with-LangGraph-blue.svg)](#)  
[![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-orange)](#)  
[![OpenAI](https://img.shields.io/badge/LLM-OpenAI-412991.svg)](#)  
[![Tavily](https://img.shields.io/badge/Search-Tavily-yellow)](#)

Um **assistente de pesquisa local** no estilo *Perplexity*, combinando busca na web com síntese por IA.  
Executa 100% no seu ambiente, com interface em **Streamlit**.

---

## 🎥 Demo

![Demo](assets/demo.gif)

---

## ✨ Features

- 🔍 **Query inteligente**: divide perguntas complexas em buscas específicas  
- ⚡ **Busca paralela**: múltiplos agentes consultando a web ao mesmo tempo  
- 🧠 **Síntese por IA**: respostas detalhadas e contextualizadas  
- 📚 **Fontes citadas**: referências automáticas no texto final  
- 💻 **Interface interativa**: fácil de usar com Streamlit  
- 🧾 **Modo explicativo**: visualize o raciocínio do sistema  

---

## 🚀 Quick Start

```bash
# Clone o repositório
git clone <repository-url>
cd asimov-perplexity-local

# Instale dependências
uv sync

# Configure suas chaves no .env
echo "OPENAI_API_KEY=xxxx" >> .env
echo "TAVILY_API_KEY=xxxx" >> .env

# Rode a aplicação
streamlit run graph.py
```


Acesse: http://localhost:8501
---

## 🛠️ Tech Stack
	•	LangGraph – orquestração multiagente
	•	OpenAI GPT – geração de queries e síntese
	•	Tavily – API de busca web
	•	Streamlit – interface web
	•	Pydantic – validação de dados


---
## Estrutura

```bash
asimov-perplexity-local/
├── graph.py         # Workflow principal (LangGraph + Streamlit)
├── schemas.py       # Modelos Pydantic
├── prompts.py       # Prompts e instruções dos agentes
├── pyproject.toml   # Configuração e dependências
├── .env             # Chaves de API (criado pelo usuário)
├── .gitignore
└── README.md
```

---
## ⚙️ Configuração

	•	OPENAI_API_KEY: chave da OpenAI
	•	TAVILY_API_KEY: chave da Tavily

Modelos usados:
	•	gpt-4.1-mini → geração de queries e síntese inicial
	•	o4-mini → resposta final

---
## 🧩 Roadmap

	•	Suporte a múltiplos buscadores
	•	Cache de resultados
	•	Exportação de relatórios
	•	Busca em documentos locais
	•	Suporte multilíngue

 ---
 ## Contribuindo
 	1.	Fork o repositório
	2.	Crie uma branch (git checkout -b feature/nova-feature)
	3.	Commit suas alterações (git commit -m 'Add nova feature')
	4.	Push (git push origin feature/nova-feature)
	5.	Abra um Pull Request

 ---
 ## 📜 Licença
 Este projeto é licenciado sob a MIT License.

