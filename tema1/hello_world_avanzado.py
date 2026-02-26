from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
# SE IMPORTA LA CLASE PARA DIFINIR PLANTILLAS
from langchain_core.prompts import PromptTemplate
#from langchain.chains import LLMChain

load_dotenv() 

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

plantilla = PromptTemplate(
    input_variables=["nombre"],
    template="Saluda al usuario con su nombre. \nNombre: {nombre}\nAsistente: "
)

# IMPLEMENTACION DE CADENAS CON |
chain = plantilla | llm
resultado = chain.invoke({"nombre":"Miguel"})
print(resultado.content)
