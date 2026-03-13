def soma(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def dividir(a,b):
    return a / b

def multiplicar(a,b):
    return a * b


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

    if "some" in mensagem or "+" in mensagem or "mais" in mensagem or "some por" in mensagem:
        print(soma(num1, num2))

    elif "subtraia" in mensagem or "-" in mensagem or "menos" in mensagem or "menos por" in mensagem:
        print(subtrair(num1, num2))

    elif "divida" in mensagem or "dividido por" in mensagem or "/" in mensagem:
      if num2 > num1:
          print("Operação não pode ser concluida")
      else:
        print(dividir(num1, num2))

    elif "multiplique" in mensagem or "x" in mensagem or "vezes" in mensagem  or "multiplicado por" in mensagem:
        print(multiplicar(num1,num2))

    else:
        print("Operação não reconhecida")