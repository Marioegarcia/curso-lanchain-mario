from langchain_core.prompts import PromptTemplate

template = "Eres un experto en marketing. Sugiere un eslogan creactivo para un producto {producto}"

prompt = PromptTemplate(
  template=template,
  input_variables=["producto"]
)

prompt_lleno = prompt.format(producto="cafe oragnico")
print(prompt_lleno)