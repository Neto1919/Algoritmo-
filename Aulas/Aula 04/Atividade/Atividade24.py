Usuario = str(input("Qual e o nome da conta: "))
Senha = int(input("Qual e a senha: "))

UsuarioCorreto = "Neto"
SenhaCorreta = 19200615

if Usuario == UsuarioCorreto:
    print("Usuario verificado e valido")
else:
    print("Usuario Invalido")

if Senha == SenhaCorreta:
    print("Senha Verificada e valida")
else:
    print("Senha Invalida")