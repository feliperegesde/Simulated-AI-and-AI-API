import os
from dotenv import load_dotenv
import google.generativeai as genai
from langchain_core.prompts import PromptTemplate
import json


load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") 
genai.configure(api_key=GEMINI_API_KEY)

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

def carregar_base(caminho="PARTE2/base_conhecimento.txt"):
    with open(caminho, "r", encoding="utf-8") as f:
        return f.read()
#Função para adicionar novos conhecimentos a base sem precisar escrever diretamente no txt
def adicionar_conhecimento(base_path):
    pergunta = input("Nova pergunta (ou ENTER para cancelar): ").strip()
    if not pergunta:
        return
    resposta = input("Resposta para essa pergunta: ").strip()

    with open(base_path, "a", encoding="utf-8") as f:
        f.write(f"\n{pergunta.lower()}: {resposta}")
    print(" Conhecimento adicionado com sucesso!")


template = """
Você é um assistente interno da empresa 1BMG. Use apenas as informações do texto abaixo para responder perguntas de funcionários. 
Se não encontrar a resposta, diga que não sabe, de forma educada.

Base de conhecimento:
{base}

Pergunta: {pergunta}
"""
prompt = PromptTemplate(input_variables=["base", "pergunta"], template=template)

#Resposta, não precisa ter aquela mesma verificação que há no IA simulado, pois essa consegue verificar se há mais de uma ocorrencia
def responder_gemini(base, pergunta):
    model = genai.GenerativeModel("gemini-2.5-pro")
    texto_prompt = prompt.format(base=base, pergunta=pergunta)
    resposta = model.generate_content(texto_prompt)
    return resposta.text.strip()


#main
base = carregar_base("PARTE2/base_conhecimento.txt")
print(" Assistente interno 1BMG – LangChain + Gemini")
print("Digite 'sair' para encerrar.\n")

while True:
    pergunta = input("Você: ")
    if pergunta.lower() in ["sair", "exit", "quit",""]:
        print("Até logo!")
        break
    if pergunta.lower() == "adicionar":
        adicionar_conhecimento("PARTE2/base_conhecimento.txt")
        base = carregar_base("PARTE2/base_conhecimento.txt")
        continue

    resposta = responder_gemini(base, pergunta)
    print(f"Assistente: {resposta}\n")
    salvar_historico(pergunta, resposta)






