# Entrada de dados e exibição de informações do usuário
nome = input(str("Digite seu nome: "))
print(f"Olá, {nome}! Vamos começar as operações com números.")
#operações com numeros
Num1 = float(input("Digite o primeiro número: "))
Num2 = float(input("Digite o segundo número: "))
operacao = input(str("Escolha a operação desejada (adição, subtração, multiplicação, divisão): "))
if operacao == "adição":
    resultado = Num1 + Num2
    print(f"O resultado da adição é: {resultado}")
elif operacao == "subtração":
    resultado = Num1 - Num2
    print(f"O resultado da subtração é: {resultado}")
elif operacao == "multiplicação":
    resultado = Num1 * Num2
    print(f"O resultado da multiplicação é: {resultado}")
elif operacao == "divisão":
    resultado = Num1 / Num2
    print(f"O resultado da divisão é: {resultado}")
else:
    print("Operação inválida.")
# Crie um menu que fique se repetindo até o usuário escolher sair:

# Adicionar item à lista

# Remover item da lista (verifique antes com if se o item existe na lista para não dar erro!)

# Ver lista completa

# Sair

# Desafio extra: Não permita adicionar um item que já esteja na lista.