
eventos = []

def criar_evento(titulo, data):
    eventos.append({"titulo": titulo, "data": data})
    print("Evento criado:", titulo, "-", data)

def listar_eventos():
    if len(eventos) == 0:
        print("Nenhum evento cadastrado")
    else:
        for evento in eventos:
            print(evento["titulo"], "-", evento["data"])


while True:
    mensagem = input("Digite o que você deseja (ou 'sair'): ").lower()

    if mensagem == "sair":
        break

    if "criar" in mensagem and "evento" in mensagem:
        titulo = input("Digite o título do evento: ")
        data = input("Digite a data do evento: ")
        criar_evento(titulo, data)

    elif "mostrar" in mensagem or "eventos" in mensagem:
        listar_eventos()

    else:
        print("Não entendi o comando")