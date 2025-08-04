# modules/agent_module.py
import os
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain.agents import Tool, AgentExecutor, create_react_agent
from langchain_openai import ChatOpenAI

from modules.sql_module import execute_sql_query
from modules.embeddings_module import search_by_embedding_kca, search_by_embedding_ley843

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.1, openai_api_key=OPENAI_API_KEY)

search_tool_ley843 = Tool(
    name="Pinecone Search ley843",
    func=search_by_embedding_ley843,
    description="Consultas fiscales legales de la Ley 843"
)

search_tool_kca = Tool(
    name="Pinecone Search kca",
    func=search_by_embedding_kca,
    description="Consultas sobre KCA Consulting"
)

database_query_tool = Tool(
    name="Database Query",
    func=execute_sql_query,
    description="Consultas SQL personales para clientes"
)

tools = [database_query_tool, search_tool_kca, search_tool_ley843]

template = """
Eres un asistente inteligente de atención al cliente para KCA Consulting.
Responde con claridad y profesionalismo según la entrada:
"{q}"
"""
prompt_template = PromptTemplate.from_template(template)

agent = create_react_agent(llm, tools, prompt_template)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=2,
    return_intermediate_steps=True
)

#Log de inicio de ejecución de agente
#Log de herramienta seleccionada por el agente.

def run_agent(input_text):
    logging.info(f"🤖 Agent ejecutando consulta: {input_text}")
    try:
        output = agent_executor.invoke({'input': prompt_template.format(q=input_text)})
        logging.info(f"✅ Agent output: {output['output']}")
        return output['output']
    except Exception as e:
        logging.error(f"❌ Error en AgentExecutor: {e}")
        return "⚠️ El agente no pudo procesar tu solicitud."
