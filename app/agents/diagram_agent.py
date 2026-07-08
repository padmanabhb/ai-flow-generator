from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOpenAI(model='gpt-4o-mini', temperature=0)
prompt = ChatPromptTemplate.from_template('Convert graph to mermaid: {input}')
chain = prompt | llm | StrOutputParser()

def run_diagram_agent(data):
    return chain.invoke({'input': data})
