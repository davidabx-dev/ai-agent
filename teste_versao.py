import langchain
import numpy
print(f"LangChain: {langchain.__version__}")
print(f"Numpy: {numpy.__version__}")
try:
    from langchain.agents import create_structured_chat_agent
    print("✅ Função encontrada! O agente vai funcionar.")
except ImportError:
    print("❌ Função AINDA não encontrada.")