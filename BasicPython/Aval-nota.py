# sistema que avalia a nota do aluno e retorna se ele foi aprovado, reprovado ou de recuperação
# Recebe a quantidade de alunos que você deseja avaliar
quantidade_alunos = int(input("Digite a quantidade de alunos que você deseja avaliar: "))

for i in range(quantidade_alunos):
    nota = float(input("Digite a nota do aluno: "))
    nota2bim = float(input("Digite a nota do aluno: "))
    Final = (nota + nota2bim) / 2
    if Final >= 7:
        print("Aluno aprovado!")
    elif Final >= 4:
        print("Aluno em recuperação!")
    else:
        print("Aluno reprovado!")
#Dada uma lista já definida com as notas de uma turma:

#notas = [7.5, 4.0, 9.2, 5.5, 6.0, 3.8, 8.0]
#Percorra a lista com um loop e:
#Conte quantos alunos foram aprovados (nota >= 7.0).
#Conte quantos estão em recuperação (nota entre 5.0 e 6.9).
#Conte quantos foram reprovados (nota < 5.0).
#Calcule e exiba a média geral da turma e a maior nota.