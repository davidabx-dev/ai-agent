import nest_asyncio
nest_asyncio.apply()

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent_brain import criar_agente_inteligente
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

class PedidoCriacao(BaseModel):
    url_site: str
    nome_usuario: str
    senha_desejada: str

@app.post("/auto-cadastro")
async def executar_cadastro(pedido: PedidoCriacao):
    print(f"🤖 Iniciando agente para o site: {pedido.url_site}")
    
    try:
        # Inicializa o agente
        agent_executor = await criar_agente_inteligente()
        
        prompt_texto = f"""
        OBJETIVO: Criar uma conta no site {pedido.url_site}.
        
        PASSOS:
        1. Gere um e-mail temporário.
        2. Navegue até {pedido.url_site}.
        3. Encontre os botões de cadastro.
        4. Preencha:
           - Nome: {pedido.nome_usuario}
           - E-mail: (O que você gerou)
           - Senha: {pedido.senha_desejada}
        5. Envie o formulário.
        6. Se pedir código, leia o email e insira.
        """
        
        # Chama o agente
        resultado = await agent_executor.ainvoke({"input": prompt_texto})
        
        return {"status": "concluido", "relatorio": resultado['output']}

    except Exception as e:
        print(f"ERRO CRÍTICO: {e}")
        return {"status": "erro", "detalhe": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)