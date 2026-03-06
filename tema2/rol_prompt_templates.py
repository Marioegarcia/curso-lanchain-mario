from langchain_core.prompts import ChatPromptTemplate,SystemMessagePromptTemplate,HumanMessagePromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

modelo = ChatOpenAI(model="gpt-4o-mini")




plantilla_sistema = SystemMessagePromptTemplate.from_template("" \
  "Eres un {rol} especializado en {especialidad}. Responde de manera {tono}"
)

plantilla_humano = HumanMessagePromptTemplate.from_template(
  "Mi pregunta sobre {tema} es: {pregunta}"
)

chat_prompt = ChatPromptTemplate.from_messages([
  plantilla_sistema,
  plantilla_humano
])

mensajes = chat_prompt.format_messages(
  rol="nutricionista",
  especialidad="dietas veganas",
  tono="profesional pero accesible",
  tema="proteinas vegetales",
  pregunta="cuales son las mejores fuentes de proteina vegana?"
)

respuesta = modelo.invoke(mensajes)

print(respuesta.content)