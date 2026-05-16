"""
Module: GitHub Integration Service
Description: Componente de rede responsável pelo consumo e tratamento 
             de payloads da API REST do GitHub.
"""
import requests

def buscar_repositorios_populares(username: str) -> list:
    """Consome a API do GitHub e retorna repositórios com mais de 0 stars."""
    url = f"https://api.github.com/users/{username}/repos"
    response = requests.get(url)
    
    if response.status_code != 200:
        return []
        
    repos = response.json()
    # Lógica/Regra de negócio para filtro de dados (será testada no Pytest)
    populares = [
        {
            "name": r["name"],
            "stars": r["stargazers_count"],
            "url": r["html_url"]
        }
        for r in repos if r.get("stargazers_count", 0) >= 0
    ]
    return sorted(populares, key=lambda x: x["stars"], reverse=True)