"""
Module: Unified Test Suite
Description: Testes unitários para validação de regras de negócio e isolamento
             de chamadas de rede (Mocking) utilizando Pytest.
"""
from app.services import buscar_repositorios_populares

def test_buscar_repositorios_populares_com_sucesso(mocker):
    """Garante que o pipeline filtra, ordena e estrutura os dados corretamente."""
    # Simulação (Mock) de um payload bruto retornado pelo servidor do GitHub
    payload_mockado = [
        {"name": "repo-a", "stargazers_count": 5, "html_url": "http://link-a"},
        {"name": "repo-b", "stargazers_count": 12, "html_url": "http://link-b"},
        {"name": "repo-c", "stargazers_count": 0, "html_url": "http://link-c"}
    ]
    
    # Intercepta a requisição requests.get para retornar o nosso cenário controlado
    mock_response = mocker.Mock()
    mock_response.status_code = 200
    mock_response.json.return_column = mock_response.json.return_value = payload_mockado
    mocker.patch("requests.get", return_value=mock_response)
    
    # Executa a nossa regra de negócio interna
    resultado = buscar_repositorios_populares("username_teste")
    
    # Validações estruturais (Assertions)
    assert len(resultado) == 3
    assert resultado[0]["name"] == "repo-b"  # Valida ordenação por maior quantidade de stars
    assert resultado[0]["stars"] == 12
    assert "url" in resultado[0]

def test_buscar_repositorios_com_falha_na_api(mocker):
    """Garante resiliência e tratamento correto caso a API externa retorne erro HTTP."""
    mock_response = mocker.Mock()
    mock_response.status_code = 404  # Simulando usuário não encontrado
    mocker.patch("requests.get", return_value=mock_response)
    
    resultado = buscar_repositorios_populares("usuario_invalido")
    
    assert resultado == []  # O sistema deve retornar uma lista vazia, mitigando quebras catastróficas