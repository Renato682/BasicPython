# Cadastro de Itens 
qtd = int(input("digite a quantidade de itens que deseja cadastrar: "))
for i in range(qtd):
    nome = input(f"Nome {i+1}: ")
    preco = float(input(f"Preço {i+1}: "))
    marca = input(f"Marca {i+1}: ")
    produto = {"nome": nome, "preco": preco, "marca": marca}
    print(f"Item {i+1} cadastrado: Nome: {nome}, Preço: R${preco:.2f}, Marca: {marca}")
    print(f"Produto {i+1} cadastrado: {produto}")
# Peça para o usuário digitar palavras uma por uma e adicione-as em uma lista. O loop deve parar quando o usuário digitar "fim". Em seguida, percorra a lista e exiba:
# Todas as palavras com mais de 5 letras.
# A quantidade total de palavras digitadas (sem contar a palavra "fim").