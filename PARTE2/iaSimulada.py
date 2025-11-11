import json
import datetime
#Só para checar a hora do dia
def saudacao():
    hora = datetime.datetime.now().hour
    if hora < 12:
        return " Bom dia!"
    elif hora < 18:
        return " Boa tarde!"
    else:
        return " Boa noite!"

#Salva o historico de mensagens em um json
def salvar_historico(pergunta, resposta):
    try:
        with open("PARTE2\historico.json", "r", encoding="utf-8") as f:
            historico = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        historico = []

    historico.append({"pergunta": pergunta, "resposta": resposta})

    with open("PARTE2\historico.json", "w", encoding="utf-8") as f:
        json.dump(historico, f, ensure_ascii=False, indent=4)

def carregar_base(caminho):
    base = {}
    with open(caminho, "r", encoding="utf-8") as f:
        for linha in f:
            if ":" in linha:
                chave, valor = linha.strip().split(":", 1)
                base[chave.lower().strip()] = valor.strip()
    return base
#Função para adicionar novos conhecimentos a base sem precisar escrever diretamente no txt
def adicionar_conhecimento(base_path):
    pergunta = input("Nova pergunta (ou ENTER para cancelar): ").strip()
    if not pergunta:
        return
    resposta = input("Resposta para essa pergunta: ").strip()

    with open(base_path, "a", encoding="utf-8") as f:
        f.write(f"\n{pergunta.lower()}: {resposta}")
    print(" Conhecimento adicionado com sucesso!")
#Mostar quais perguntas estão disponiveis na base
def listar_opcoes(base):
    print("\n Posso te ajudar com:")
    for chave in base.keys():
        print(f" - {chave.capitalize()}")

#Procura cada palavra na pergunta e checa se elas estão na base de conhecimento
def responder(pergunta, base, base_path="PARTE2/base_conhecimento.txt"):
    
    pergunta = pergunta.lower()
    respostas = []

    # Verifica se há mais de uma correspondência e vai adicionando ao uma lista de reposta
    for chave in base:
        if chave in pergunta:
            respostas.append(f"- {base[chave]}")

    
    if respostas:
        return "\n".join(respostas)

    # Caso não encontre nenhuma resposta, sugere adicionar usando a função adicionar_conhecimento
    print("Desculpe, não encontrei essa informação na base.")
    opcao = input("Deseja adicionar essa informação agora? (sim/não): ").strip().lower()
    if opcao in ["sim", "s", "yes"]:
        adicionar_conhecimento(base_path)
        print("Informação adicionada! Atualizando base de conhecimento.")
        return "A base foi atualizada com o novo conhecimento."
    else:
        return "Tudo bem! Se quiser, posso aprender essa informação depois."


#main
print("Assistente interno 1BMG")
print(saudacao(), "Sou o assistente interno. Como posso te ajudar hoje? Temos uma lista de opções do que posso ajudar")
base = carregar_base("PARTE2/base_conhecimento.txt")

while True:
    pergunta = input("\nVocê: ")
    if pergunta.lower() in ["sair", "exit", "quit","terminar",""]:
        print("Até logo! Bons trabalhos!")
        break
    if pergunta.lower() == "adicionar":
        adicionar_conhecimento("PARTE2/base_conhecimento.txt")
        base = carregar_base("PARTE2/base_conhecimento.txt")
        
    if pergunta.lower() in ["ajuda", "opções", "listar", "lista"]:
        listar_opcoes(base)
        

    resposta = responder(pergunta, base)
    if resposta == "A base foi atualizada com o novo conhecimento.":
        base = carregar_base("PARTE2/base_conhecimento.txt")
    print(f"Assistente: {resposta}")
    salvar_historico(pergunta, resposta)



