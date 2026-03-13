clima = {
    "sao paulo": "24°C e nublado",
    "bauru": "30°C e ensolarado",
    "curitiba": "18°C e chuvoso"
}

def buscar_clima(cidade):
    if cidade in clima:
        print("O clima em", cidade, "é", clima[cidade])
    else:
        print("Cidade não encontrada")


while True:
    mensagem = input("Digite sua pergunta (ou 'sair'): ").lower()

    if mensagem == "sair":
        break

    palavras = mensagem.split()

    cidade_encontrada = False

    for cidade in clima:
        if cidade in mensagem:
            buscar_clima(cidade)
            cidade_encontrada = True

    if cidade_encontrada == False:
        print("Não entendi a cidade")