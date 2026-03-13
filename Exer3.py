def celsius_para_fahrenheit(a):
    return (a * 1.8) + 32

def fahrenheit_para_celsius(a):
    return (a - 32) / 1.8


while True:
    temp = 0

    mensagem = input("Digite sua pergunta (ou 'sair'): ").lower()

    if mensagem == "sair":
        break

    palavras = mensagem.split()

    for palavra in palavras:
        palavra = palavra.replace("?", "")
        
        if palavra.isdigit():
            temp = int(palavra)

    if "celsius" in mensagem and "fahrenheit" in mensagem:
        print(celsius_para_fahrenheit(temp))

    elif "fahrenheit" in mensagem and "celsius" in mensagem:
        print(fahrenheit_para_celsius(temp))

    else:
        print("Não entendi a conversão")