def soma(a, b):
    return a + b

def subtrair(a, b):
    return a - b


while True:
    num1 = 0
    num2 = 0

    mensagem = input("Digite sua pergunta (ou 'sair'): ").lower()

    palavras = mensagem.split()
    contador = 0

    for palavra in palavras:
        if palavra.isdigit():
            if contador == 0:
                num1 = int(palavra)
                contador += 1
            elif contador == 1:
                num2 = int(palavra)
                contador += 1

    if "some" in mensagem or "+" in mensagem or "mais" in mensagem:
        print(soma(num1, num2))

    elif "subtraia" in mensagem or "-" in mensagem or "menos" in mensagem:
        print(subtrair(num1, num2))

    else:
        print("Operação não reconhecida")

    if mensagem == "sair":
        break