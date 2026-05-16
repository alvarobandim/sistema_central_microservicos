# 1. Define a imagem oficial do ecossistema Python estável como base
FROM python:3.11-slim

# 2. Define o diretório interno onde a aplicação vai rodar dentro do container
WORKDIR /workspace

# 3. Copia a lista de dependências para o ambiente isolado
COPY requirements.txt .

# 4. Executa a instalação dos pacotes de forma limpa (sem cache para otimizar espaço)
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copia todo o código-fonte do diretório atual para dentro do container
COPY . .

# 6. Expõe a porta lógica de comunicação do FastAPI
EXPOSE 8000

# 7. Define o comando definitivo de inicialização do microsserviço
CMD ["uvicorn", "app.main_api:app", "--host", "0.0.0.0", "--port", "8000"]