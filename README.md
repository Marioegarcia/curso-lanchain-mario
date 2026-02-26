# Notas: Setup Entorno Python + LangChain en Mac

## Herramientas que tengo instaladas

- **Python 3.14.2** — lenguaje principal
- **pyenv** — maneja versiones de Python
- **pipx** — instala herramientas globales de Python de forma aislada

---

## Crear entorno virtual

```bash
# Entrar a la carpeta del proyecto
cd /path/proyecto

# Crear el entorno virtual
python3 -m venv venv

# Activar el entorno virtual (Mac)
source venv/bin/activate
```

> **Nota:** En Windows la carpeta es `Scripts`, en Mac es `bin`. Son equivalentes.

### Verificar que el venv está activo

```bash
which python3
# Debe devolver la ruta dentro de tu proyecto:
# /path/proyecto/venv/bin/python3
```

> Warp terminal no muestra el `(venv)` visualmente, pero el entorno sí está activo si `which python3` apunta al venv.

### Desactivar el venv

```bash
deactivate
```

---

## Ver paquetes instalados

```bash
# Ver paquetes del entorno activo
pip list

# Ver paquetes del global (primero desactiva el venv)
deactivate
pip list
```

---

## Configurar pyenv global

```bash
# Ver versión global actual
pyenv global

# Establecer versión global
pyenv global 3.12.8  # recomendado por compatibilidad
# o
pyenv global 3.14.0
```

---

## Instalar paquetes para el curso de LangChain

Con el venv activo:

```bash
pip install langchain langchain-openai langchain-community openai python-dotenv
```

Guardar registro de paquetes instalados:

```bash
pip freeze > requirements.txt
```

Instalar desde requirements en otro equipo:

```bash
pip install -r requirements.txt
```

---

## Configurar API Key de OpenAI

Crear archivo `.env` en la raíz del proyecto:

```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxx
```

Cargarla en el script Python:

```python
from dotenv import load_dotenv

load_dotenv()  # LangChain toma OPENAI_API_KEY automáticamente
```

---

## Ejemplo básico con LangChain

```python
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)  # ojo: gpt-4o-mini, no gpt40-mini

pregunta = "cuando llego el ser humano a la luna la primera vez?"

print("Pregunta: ", pregunta)

respuesta = llm.invoke(pregunta)

print("Respuesta del modelo", respuesta.content)
```

---

## Arquitectura de paquetes de LangChain

LangChain está dividido en capas. Es importante entender de dónde importar cada cosa:

| Paquete                  | Qué contiene                                        | Ejemplo de import                                           |
| ------------------------ | --------------------------------------------------- | ----------------------------------------------------------- |
| `langchain-core`         | Abstracciones base, LCEL, interfaces                | `from langchain_core.prompts import PromptTemplate`         |
| `langchain-community`    | Integraciones de terceros (bases de datos, loaders) | `from langchain_community.vectorstores import FAISS`        |
| `langchain-openai`       | Integración oficial con OpenAI                      | `from langchain_openai import ChatOpenAI`                   |
| `langchain-google-genai` | Integración oficial con Google Gemini               | `from langchain_google_genai import ChatGoogleGenerativeAI` |
| `langchain`              | Cadenas y agentes de alto nivel (legacy)            | —                                                           |

> **Regla práctica:** Si un import de `langchain.algo` falla, búscalo en `langchain_core.algo`. LangChain está migrando todo lo fundamental hacia `langchain_core`.

---

## PromptTemplate — Plantillas de prompts

Sirve para crear prompts reutilizables con variables dinámicas.

```python
from langchain_core.prompts import PromptTemplate

plantilla = PromptTemplate(
    input_variables=["nombre"],
    template="Saluda al usuario con su nombre. \nNombre: {nombre}\nAsistente: "
)
```

---

## LCEL — LangChain Expression Language

Es la forma moderna de encadenar componentes usando el operador `|`. Reemplaza al antiguo `LLMChain` que está deprecado.

```python
# Forma antigua (deprecada, NO usar)
# from langchain.chains import LLMChain

# Forma moderna con LCEL
chain = plantilla | llm
resultado = chain.invoke({"nombre": "Miguel"})
print(resultado.content)
```

El operador `|` conecta pasos en secuencia: primero se procesa la plantilla y luego se le pasa el resultado al modelo. Por debajo crea un `RunnableSequence` automáticamente, no necesitas importarlo.

---

## Usar Google Gemini con LangChain

Instalar el paquete:

```bash
pip install langchain-google-genai
```

Agregar al `.env`:

```
GOOGLE_API_KEY=tu_api_key_aqui
```

Usarlo en código:

```python
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

# ⚠️ Ojo con el nombre del modelo: "gemini" no "gemeni"
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0.7)

respuesta = llm.invoke("¿Cuándo llegó el ser humano a la luna?")
print(respuesta.content)
```

---

## Tipos de mensajes en LangChain

LangChain usa clases específicas para representar mensajes en el historial de conversación:

```python
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

# SystemMessage — instrucciones al modelo (no se muestra al usuario)
SystemMessage(content="Eres un asistente útil llamado ChatBot Pro")

# HumanMessage — mensaje del usuario
HumanMessage(content="¿Cuál es la capital de Francia?")

# AIMessage — respuesta del modelo
AIMessage(content="La capital de Francia es París.")
```

---

## Ejemplo avanzado: Chatbot con historial

```python
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

load_dotenv()

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

plantilla = PromptTemplate(
    input_variables=["mensaje", "historial"],
    template="""Eres un asistente útil y amigable llamado ChatBot Pro.

Historial de conversación:
{historial}

Responde de manera clara y concisa a la siguiente pregunta: {mensaje}"""
)

chain = plantilla | llm

historial = []

while True:
    pregunta = input("Tú: ")
    if pregunta.lower() == "salir":
        break

    respuesta = chain.invoke({"mensaje": pregunta, "historial": historial})

    historial.append(HumanMessage(content=pregunta))
    historial.append(AIMessage(content=respuesta.content))

    print(f"Bot: {respuesta.content}\n")
```

---

## Chatbot con Streamlit

Instalar Streamlit:

```bash
pip install streamlit
```

Correr la app (Mac — usar `/` no `\`):

```bash
streamlit run nombre_archivo.py
```

Se abre automáticamente en `http://localhost:8501`.

Conceptos clave de Streamlit usados en el chatbot:

```python
import streamlit as st

# Guardar estado entre recargas (memoria de la sesión)
st.session_state.mensajes = []

# Mostrar burbuja de chat
with st.chat_message("user"):      # o "assistant"
    st.markdown("Hola")

# Input de texto para chat
pregunta = st.chat_input("Escribe tu mensaje:")

# Sidebar con controles
with st.sidebar:
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.5)
    model = st.selectbox("Modelo", ["gpt-4o-mini", "gpt-4"])

# Streaming de respuesta (efecto de escritura en tiempo real)
for chunk in chain.stream({"mensaje": pregunta, "historial": historial}):
    full_response += chunk.content
    placeholder.markdown(full_response + "▌")  # el ▌ simula el cursor
```

---

## Tips y errores comunes

**Nombres de archivos Python** — evitar espacios y caracteres especiales:

```
✅ hola_mundo.py
❌ print("Hola mundo").py
```

**Typos frecuentes en nombres de modelos:**

```
✅ gpt-4o-mini
❌ gpt40-mini

✅ gemini-2.0-flash
❌ gemeni-2.0-flash
```

**Silenciar el warning de Pydantic en Python 3.14:**

```python
import warnings
warnings.filterwarnings("ignore")
```

**Pylance marca error de import aunque el paquete esté instalado:**
Verificar que VSCode usa el intérprete del venv (esquina inferior derecha debe decir `3.x.x (venv)`). Si ya está correcto: `Cmd + Shift + P` → "Restart Pylance".

**El global de Python debe estar limpio** — solo instala paquetes dentro de entornos virtuales, nunca en el global.
