#funcão para converter celsius para fahrenheit
def celsius_para_fahrenheit(celsius):
    return(celsius * 9/5) + 32

#(celsius) não é uma variável comum, é um parâmetro da função.
#Ele recebe um valor quando a função é chamada e só existe dentro da função.
#Quando você chama a função, o valor passado entra no lugar de celsius.
#O return calcula o resultado e devolve esse valor para quem chamou a função.

#função para converter fahrenheit para celsius
def fahrenheit_para_celsius(fahrenheit):
    return(fahrenheit - 32) * 5/9

# menu para o usuario
def menu():
    print("escolha uma das opcoens:")
    print("1 - converter celsius para fahrenheit")
    print("2 - converter fahrenheit para celsius")
    print("3 - sair")

#programa inicial
opcao = None

while opcao != "3":
    menu()
    opcao = input("digite sua escolha")

    if opcao == "3":
        print("saindo do programa.")
        break
    if opcao in ["1","2"]:
        temperatura = float(input("digite a temperatura: "))

        if opcao =="1":
            resultado = celsius_para_fahrenheit(temperatura)
            print(f"{temperatura} °C é igual a {resultado} °F")
        elif opcao =="2":
            resultado = fahrenheit_para_celsius(temperatura)
            print(f"{temperatura} °F é igual a {resultado} °C")
        else:
            print("opcao invalida. tente novamente.")