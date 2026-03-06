from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_openai import ChatOpenAI
import json
from dotenv import load_dotenv 

load_dotenv()

#Configuracion del modelo
llm = ChatOpenAI(model='gpt-4o-mini',temperature=0)

#Prepocesador: limpia y limita a 500 caracteres
def preprocess_text(text):
  """Limpia el texto eliminando espacios extras y limitando longitud"""
  return text.strip()[:500]

preprocessor = RunnableLambda(preprocess_text)

#Greneracion de resumen
def generate_summary(text):
  """Genera un resumen conciso del texto"""
  prompt = f"Resumen en una sola oracion: {text}"
  response = llm.invoke(prompt)
  return response.content

summary_branch = RunnableLambda(generate_summary)

#Analisis de sentimiento con formato JSON
def analyze_sentiment(text):
  """Analiza el sentimiento y devuelve resultado estructurado"""
  prompt = f"""analiza el sentimiento del siguiente texto.
  Resopnde UNICAMENTE en formato JSON valido:
  {{"sentimiento":"positivo|negativo|neutro", "razon": "justificacion breve"}}
  
  Texto: {text}"""
  response = llm.invoke(prompt)
  try:
    return json.loads(response.content)
  except json.JSONDecodeError:
    return {"sentimiento": "neutro", "razon":"Error en analisis"}


sentiment_branch = RunnableLambda(analyze_sentiment)


#Combinacion de resultados
def merge_results(data):
  """Combina los resultado de ambas ramas en un formato unificado"""
  return {
    "resumen": data["resumen"],
    "sentimiento": data["sentimiento_data"]["sentimiento"],
    "razon": data["sentimiento_data"]["razon"]
  }

merger = RunnableLambda(merge_results)


# def process_one(t):
#   resumen = generate_summary(t)
#   sentimiento_data = analyze_sentiment(t)
#   return merge_results(resumen,sentimiento_data)

# process = RunnableLambda(process_one)

parallel_analysis = RunnableParallel({
  "resumen": summary_branch,
  "sentimiento_data": sentiment_branch
})

chain = preprocessor | parallel_analysis | merger


# review = "Este producto es muy malo. No me ha gustado nada."
reviews_batch = [
  "Este producto es muy malo. No me ha gustado nada.",
  "Terrible calidad, no lo recomiendo para nada",
  "Esta bien, cumple su funcion basica pero nada especial"
]
# resultado = chain.invoke(review)
resultado = chain.batch(reviews_batch)

print(resultado)
