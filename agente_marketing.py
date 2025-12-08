import os
import sys
import getpass
from langchain_google_genai import ChatGoogleGenerativeAI

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def configurar_ia():
    limpar_tela()
    print("🔑 CONFIGURAÇÃO DE ACESSO - GOOGLE GEMINI")
    print("-" * 40)
    
    # --- COLE SUA CHAVE NOVA AQUI DENTRO DAS ASPAS ---
    api_key = "GOOGLE_API_KEY"
    
    os.environ["GOOGLE_API_KEY"] = api_key
    
    # Modelo atualizado e confirmado pelo Detetive
    llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash")
    return llm

def obter_plataforma():
    opcoes = ['Instagram', 'Facebook', 'LinkedIn', 'Blog do Site', 'Email Marketing (Newsletter)']
    while True:
        print("\n--- Onde essa divulgação será postada? ---")
        for i, opcao in enumerate(opcoes):
            print(f"[{i + 1}] {opcao}")
        escolha = input("\nDigite o número da plataforma: ").strip()
        if escolha.isdigit():
            indice = int(escolha) - 1
            if 0 <= indice < len(opcoes):
                return opcoes[indice]
        print("❌ Opção inválida.")

def main():
    # PASSO 1: Configurar a IA
    llm = configurar_ia()
    
    # PASSO 2: Menu da Orquestra
    limpar_tela()
    print("===========================================================")
    print("🎻  AGENTE CULTURAL - ORQUESTRA SINFÔNICA MUNICIPAL DE BOTUCATU  🎻")
    print("===========================================================")
    
    print("\nSugestões de pautas para a Orquestra:")
    print(" 1. Divulgação de Concerto")
    print(" 2. Curiosidades Didáticas")
    
    topic = input("\nSobre qual tema vamos criar conteúdo hoje?\n> ").strip()
    while not topic:
        topic = input("Sobre qual tema vamos criar conteúdo hoje?\n> ").strip()

    platform = obter_plataforma()
    
    # PASSO 3: Geração do Texto
    limpar_tela()
    print("✅ Configuração Definida!")
    print(f"📌 Tópico: {topic}")
    print(f"📱 Canal:  {platform}")
    print("-" * 40)
    
    print("\n🤖 A IA (Google Gemini 2.0) está pensando...")
    
    # Prompt melhorado para Marketing
    prompt = (
        f"Você é um especialista em Marketing Cultural da Orquestra Sinfônica de Botucatu. "
        f"Escreva um texto curto, elegante e engajador para o {platform} sobre o tema: '{topic}'. "
        f"Use emojis relacionados a música e orquestra. Inclua uma chamada para ação (CTA)."
    )
    
    try:
        resposta = llm.invoke(prompt)
        print("\n📢 RESPOSTA DA IA:")
        print(resposta.content)
    except Exception as e:
        print(f"\n❌ Erro ao gerar texto: {e}")

if __name__ == "__main__":
    main()
