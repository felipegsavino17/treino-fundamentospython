numeros = [5, 8, 2, 9, 0, 1, 3, 4]
for n in numeros:
    if n % 2 != 0:
        continue
    print ("O número", n, "é par")


dados = {"nome":"Lan Code", "inscritos":5000, "categoria":"programação"}

for c, v in dados.items():
    print(f"{c}: {v}")


for c in dados.keys():
    print(f"{c}")


#Exercício 1: exiba os números de 1 a 10 usando um loop while

contador = 1
while contador <=10:
    print(contador)
    contador+=1


#Exercício 2: crie um simulador de tabuada, onde o jogador digita um número, e a tabuada desse número será exibida.

numero = int(input("Digite um número para ver sua tabuada:"))

contador = 1

while contador <= 10:
    print(f"{numero} x {contador} = {numero * contador}")
    contador+=1
        

#Exercício 3: Escreva um programa que conta quantas vogais existem na string que o usuário digita 
# Usando for

texto = input("digite uma palavra ou frase:")

contador_vogais = 0
vogais = "aeiouAEIOU"

for letra in texto:
    if letra in vogais:
        contador_vogais +=1

print(f"Quantidade de vogais: {contador_vogais}")


# Usando While

texto = input("Digite uma palavra ou frase: ")

contador = 0   # guarda total de vogais 
i = 0   # posição atual
vogais = "aeiouAEIOU"

while i < len(texto):
    if texto[i] in vogais:
        contador += 1
    i += 1

print(f"Quantidade de vogais: {contador}")



#Exercício 4: Escreva um programa onde o sistema exiba uma tabuada de 1 a 100

numero = 1

while numero <= 100:
    contador = 1

    print(f"\nTabuada do {numero}")

    while contador <= 10:
        print(f"{numero} x {contador} = {numero * contador}")
        contador += 1
    
    numero += 1



