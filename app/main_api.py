"""
Module: Core REST API
Description: Inicialização do servidor FastAPI e exposição de endpoints estruturados.
"""
from fastapi import FastAPI
from app.services import buscar_repositorios_populares

app = FastAPI(
    title="Market & Dev Intelligence API",
    description="Microserviço unificado para exposição de dados internos e integrações.",
    version="1.0.0"
)

@app.get("/")
def health_check():
    """Endpoint de monitoramento de integridade do sistema (Health Check)."""
    return {"status": "operational", "code": 200}

@app.get("/integracao/github/{username}")
def get_github_metrics(username: str):
    """Endpoint que expõe os dados tratados do serviço de integração do GitHub."""
    dados_tratados = buscar_repositorios_populares(username)
    return {
        "target_user": username,
        "total_repos": len(dados_tratados),
        "data": dados_tratados
    }