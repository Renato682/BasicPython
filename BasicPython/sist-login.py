#cadastro de senha
print("Por questões de segurança, cadastre sua senha com 8 caracteres.\n Possuindo pelo menos 6 letras, 1 numero e 1 caracter especial.")
passw = input("Cadastre sua senha: ")

for caractere in passw:
    if len(passw) < 8:
        print("Senha inválida! A senha deve ter pelo menos 8 caracteres.")
        break
    elif not any(c.isalpha() for c in passw):
        print("Senha inválida! A senha deve conter pelo menos seis letras.")
        break
    elif not any(c.isdigit() for c in passw):
        print("Senha inválida! A senha deve conter pelo menos um número.")
        break
    elif not any(not c.isalnum() for c in passw):
        print("Senha inválida! A senha deve conter pelo menos um caractere especial.")
        break
    else:
        print("Senha cadastrada com sucesso!")
        break
# Defina um número secreto no código (por exemplo, numero_secreto = 42). Crie um loop while onde o usuário tem até 5 tentativas para acertar o número:
# A cada palpite, guarde o número em uma lista de tentativas.
# Diga se o palpite foi maior ou menor que o número secreto.
# Se acertar, dê os parabéns, encerre o loop (break) e mostre o histórico de tentativas.
# Se acabar as 5 tentativas sem acertar, informe que ele perdeu e revele o número secreto junto com a lista de palpites feitos.