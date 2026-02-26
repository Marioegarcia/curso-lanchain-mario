from dotenv import load_dotenv


load_dotenv() 
from langchain_openai import ChatOpenAI


llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

pregunta = "cuando llego el ser humano a la luna la primera vez?"

print("Pregunta: ", pregunta)

respuesta = llm.invoke(pregunta)

print("Respuesta del modelo",respuesta.content)