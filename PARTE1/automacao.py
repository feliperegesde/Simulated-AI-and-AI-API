import datetime
import json
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") 
genai.configure(api_key=GEMINI_API_KEY)
#Validação basica do horário que será digitado
def validar_horario():
    while True:
        hora = input("Horário (HH:MM ou ENTER para padrão 00:00): ").strip()
        if not hora:
            return "00:00"
        try:
            datetime.datetime.strptime(hora, "%H:%M")
            return hora
        except ValueError:
            print("Formato inválido. Digite no formato HH:MM (ex: 14:30).")
#Simulação de um get da API (pegando de um json, se nao houver o json ele cria um)
def get_calendar_events():

    hoje = datetime.date.today()
    try:
        with open("PARTE1/eventos.json", "r", encoding="utf-8") as f:
            eventos = json.load(f)
            print("Eventos anteriores carregados com sucesso.")
    except (FileNotFoundError, json.JSONDecodeError):
        print("Nenhum arquivo encontrado. Criando um novo...")
        eventos = []
    #Adicionar novas tarefas ao json
    i=0
    pergunta= input("Deseja adicionar tarefas a sua agenda? ")
    if pergunta.lower() == "sim":
        print("\nDigite as tarefas do dia (deixe vazio para encerrar): ")
        while True:
            titulo = input(f"Título da nova tarefa {i}: ").strip()
            if not titulo or titulo =="Acabou":
                break
            hora = validar_horario()
            eventos.append({"titulo": titulo, "hora": hora})
            i+=1

    
        with open("PARTE1/eventos.json", "w", encoding="utf-8") as f:
            json.dump(eventos, f, ensure_ascii=False, indent=4)

        print(f"{len(eventos)} eventos salvos em 'eventos.json'.")

    
    return {"data": str(hoje), "eventos": eventos}

#Titulo e corpo do resumo
def gerar_resumo(eventos):
    
    resumo = []
    for ev in eventos:
        titulo_curto = ev['titulo'].split(',')[0]
        resumo.append(f"{titulo_curto} às {ev['hora']}")
    return "; ".join(resumo)

#Simulação da LLM, usei q quantidade de eventos como fator determinante
def gerar_insight(eventos):
   
    qtd = len(eventos)
    if qtd >=8: 
        return "Dia Cheio! Se possivel remarque algumas atividades e tente amenizar esse dia"
    elif qtd >= 6:
        return "Dia intenso! Priorize pausas e foco nas reuniões mais importantes."
    elif qtd >=4:
        return "Dia parcialmente intenso! Tente alocar ao menos um intevalo a cada tarefa"
    elif qtd >= 2:
        return "Agenda equilibrada. Aproveite para revisar tarefas entre reuniões."
    else:
        return "Dia leve! Use o tempo livre para planejamento estratégico."

#LLM usando o gemini pro, demora um pouco pois é o pro e é mais lento, mas gera de forma bem personalizada 
def gerar_insightAI(eventos):
    resumo_eventos = ", ".join([f"{e['titulo']} às {e['hora']}" for e in eventos])
    prompt = f"""
    Você é um assistente corporativo do Banco BMG.
    Gere um insight motivacional e breve sobre o dia de trabalho,
    considerando os seguintes eventos: {resumo_eventos}.
    Mantenha o tom profissional, objetivo e positivo.
    """

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        resposta = model.generate_content(prompt)
        return resposta.text.strip()
    except Exception as e:
        print(" Erro ao conectar ao Gemini:", e)
     


#Salvando o resumo/relátorio no json "relatorio_diario" simulando um envio de email
def enviar_relatorio(relatorio):
    """Salva o relatório final em um arquivo JSON local."""
    with open("PARTE1/relatorio_diario.json", "w", encoding="utf-8") as f:
        json.dump(relatorio, f, ensure_ascii=False, indent=4)
    print("Relatório diário salvo em 'relatorio_diario.json'.")

#main
print("Iniciando busca de eventos...")
dados = get_calendar_events()


resumo = gerar_resumo(dados["eventos"])
print("Resumo dos eventos criado.")


insight_simulado = gerar_insight(dados["eventos"])
#Separei os insight simulados e o por AI utilizei o Gemini PRO
insight_ai = gerar_insightAI(dados["eventos"])


#corpo do relatorio
relatorio = {
    "data": dados["data"],
    "resumo_eventos": resumo,
    "insight_do_dia_simulado": insight_simulado,
    "insight_do_dia_ia": insight_ai,
    "qtd_eventos": len(dados["eventos"])
}


enviar_relatorio(relatorio)
print("\n--- Relatório Final ---")
print(json.dumps(relatorio, indent=4, ensure_ascii=False))