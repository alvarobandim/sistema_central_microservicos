# Enterprise Core Architecture - API, Testing & Containerization

Gabarito técnico de arquitetura corporativa em Python desenvolvido para demonstrar conformidade com os padrões modernos de engenharia de software exigidos em processos seletivos de nível pleno. O sistema centraliza a exposição de serviços RESTful, validações via testes automatizados e infraestrutura ágil isolada em containers.

## Componentes Técnicos Implementados

1. **REST API (FastAPI):** Exposição de microsserviços escaláveis, roteamento de endpoints com tipagem estática estruturada e documentação viva OpenAPI via Swagger UI.
2. **Quality Assurance (Pytest & Mocking):** Cobertura de código por meio de testes unitários isolados de chamadas externas de rede, garantindo resiliência de dados através de injeção de dependências controladas.
3. **DevOps (Docker):** Containerização completa da aplicação para portabilidade e consistência absoluta de ambiente de produção.
4. **Controlador CLI (Orquestrador):** Interface de console unificada facilitando a execução e chaveamento ágil entre módulos.

## Stack Tecnológica

* **Core:** Python 3.11+, FastAPI, Uvicorn
* **Testing:** Pytest, Pytest-Mock
* **Network:** Requests
* **DevOps:** Docker (Debian/Slim base image)

---

## Instruções de Execução

### Opção A: Execução Nativa via CLI (Ambiente Local)

1. Instale as dependências contidas no manifesto:
```bash
pip install -r requirements.txt
```

2. Inicialize o menu corporativo central:
```bash
python run.py
```

### Opção B: Execução Isolada via Docker Container

1. Execute a compilação da imagem do container (Build):
```bash
docker build -t ecossistema-central .
```

2. Suba o container mapeando as portas de rede locais (Run):
```bash
docker run -p 8000:8000 ecossistema-central
```

A API estará imediatamente operacional em http://localhost:8000/docs.