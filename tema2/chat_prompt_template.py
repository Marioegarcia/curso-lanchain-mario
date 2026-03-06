from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
load_dotenv() 

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

chat_prompt = ChatPromptTemplate.from_messages([
  ("system", "Eres un traductor del español al inglés muy preciso."),
  ("human", "{texto}")
])

mensajes = chat_prompt.format_messages(texto="Hola mundo, como estas?")

for m in mensajes:
  print(f"{type(m)} : {m.content}")

result = llm.invoke(mensajes)

print(result.content)