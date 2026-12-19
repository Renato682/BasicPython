#avaliador de saude do usuário de acordo com a altura e peso
dados = [peso, altura] = [float(input("Digite seu peso (kg): ")), float(input("Digite sua altura (cm): "))]
if altura <= 0 or peso <= 0:
    print("Altura e peso devem ser maiores que zero.")
else: 
    IMC = peso / (altura / 100) ** 2
    print(f"Seu IMC é: {IMC:.2f}")
    switch = {
        IMC < 18.5: "Abaixo do peso",
        18.5 <= IMC < 24.9: "Peso normal",
        25 <= IMC < 29.9: "Sobrepeso",
        IMC >= 30: "Obesidade"
    }
    print(f"Classificação: {switch.get(True, 'Classificação não encontrada')}")
#Crie um programa que peça ao usuário para digitar 6 números inteiros e os armazene em uma lista. 
#Depois, percorra essa lista e separe os números em duas novas listas: uma apenas com os pares e outra apenas com os ímpares.
# No final, exiba as três listas.