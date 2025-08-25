#3. Escreva um programa que mostre a tabuada de um número escolhido pelo usuário, de 1 até 10, usando while.
numero = int(input("Digite um número para ver sua tabuada: "))
contador = 1
while contador <= 10:
    resultado = numero * contador
    print(f"{numero} x {contador} = {resultado}")
    contador += 1  