"""
Module: Central CLI Controller (Menu Executivo)
Description: Interface de linha de comando para orquestração, testes
             e inicialização dos microsserviços do ecossistema.
Author: Alvaro Bandim
"""
import sys
import subprocess
import uvicorn  # Importação nativa para mitigar problemas de rotas no Windows

def exibir_menu():
    print("\n" + "="*50)
    print("      SISTEMA CENTRAL DE MICROSERVIÇOS V4.0")
    print("="*50)
    print("[1] Inicializar Servidor REST API (FastAPI)")
    print("[2] Executar Suite de Testes Unitários (Pytest)")
    print("[3] Simular Consumo Interno de API (Módulo Services)")
    print("[0] Encerrar Ecossistema")
    print("="*50)

def main():
    while True:
        exibir_menu()
        opcao = input("Selecione o módulo de execução técnica: ").strip()
        
        if opcao == "1":
            print("\n[INFO] Inicializando servidor HTTP Uvicorn nativamente...")
            print("[INFO] API disponível em: http://127.0.0.1:8000")
            print("[INFO] Documentação Swagger: http://127.0.0.1:8000/docs")
            print("[DICA] Pressione CTRL+C no terminal para derrubar o servidor e voltar ao menu.")
            
            # Execução programática direta sem depender de rotas externas do sistema operacional
            uvicorn.run("app.main_api:app", host="127.0.0.1", port=8000, reload=True)
                
        elif opcao == "2":
            print("\n[INFO] Executando suite de testes automatizados via Pytest...\n")
            # Chamamos o pytest através do módulo nativo do Python (-m), blindando contra erros de rota do Windows
            subprocess.run(["python", "-m", "pytest", "tests/", "-v"], shell=True)
            input("\nPressione Enter para retornar ao menu principal...")
            
        elif opcao == "3":
            username = input("\nDigite o username do GitHub para tracking de dados: ").strip()
            if not username:
                username = "alvarobandim"
            print(f"[FETCH] Ingerindo e filtrando payloads públicos de: {username}...")
            
            from app.services import buscar_repositorios_populares
            resultados = buscar_repositorios_populares(username)
            
            print(f"\n[DUMP] Registros processados com sucesso ({len(resultados)} encontrados):")
            for repo in resultados[:5]:
                print(f"  -> {repo['name']} | ⭐ Stars: {repo['stars']}")
            input("\nPressione Enter para retornar ao menu principal...")
            
        elif opcao == "0":
            print("\n[INFO] Desligando instâncias e desalocando memória. Até logo!")
            sys.exit(0)
        else:
            print("\n[ERROR] Opção inválida. Selecione um módulo operacional válido.")

if __name__ == "__main__":
    main()