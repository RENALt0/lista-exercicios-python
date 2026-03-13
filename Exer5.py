estoque = {
    "notebook": 5,
    "mouse": 20,
    "teclado": 8
}

def buscar_produto(nome_produto):
    if nome_produto in estoque:
        print("Temos o produto", nome_produto)
    else:
        print("Produto não encontrado")

def verificar_estoque(nome_produto):
    print("Temos", estoque[nome_produto], nome_produto, "em estoque")


while True:
    mensagem = input("Digite sua pergunta (ou 'sair'): ").lower()

    if mensagem == "sair":
        break

    palavras = mensagem.split()

    for palavra in palavras:
        palavra = palavra.replace("?", "")

        if palavra == "mouses":
            palavra = "mouse"

        if palavra in estoque:

            if "quantos" in mensagem or "estoque" in mensagem or "tem" in mensagem:
                verificar_estoque(palavra)
            else:
                buscar_produto(palavra)