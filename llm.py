from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

# chat_model = ChatOpenAI(model='gpt-3.5-turbo', temperature=0.0)
chat_model = ChatGoogleGenerativeAI(model='gemini-1.5-flash', temperature=0.0)
