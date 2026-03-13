produtos = {
    "notebook": 4500,
    "mouse": 80,
    "teclado": 150
}

def buscar_produto(nome_produto):
    if nome_produto in produtos:
      print("O preço do", nome_produto, "é", produtos[nome_produto])
    else:
        print("Produto não encontrado") 

while True:
    mensagem = input("Digite o produto que você desejar (ou 'sair'): ").lower()

    if mensagem == "sair":
        break

    palavras = mensagem.split()

    for palavra in palavras:
        palavra = palavra.replace("?", "")

        if palavra in produtos:
            buscar_produto(palavra)
