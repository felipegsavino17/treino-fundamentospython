soma = 1 + 1
multiplicacao = 4 * 4
divisao = 30 / 3
potencia = 7**2



print("soma,", soma)
print("multiplicacao", multiplicacao)
print("divisao", divisao)
print("potencia", potencia)


idade = int( input("informe sua idade:"))

if idade >=18:
    print("PERMITIDO!")
else:
    print("BLOQUEADO!")


salario = float(input("Informe o salário:"))

if salario <= 3000:
    print ("programador junior")
elif salario >3000 and salario <= 6000:
    print ("programador pleno")
elif salario >= 6000 and salario <= 15000:
    print ("programador senior")
else: print ("gerente de projetos") 


lista_numeros = [1, 2, 3]


lista_numeros[0] = 5 

print (lista_numeros[0])
print (lista_numeros[1])
print (lista_numeros[2])


lista_vazia = []

lista_vazia.append("Olá")
lista_vazia.append("mundo")

print(lista_vazia) 


numeros = [10, 9, 8, 7, 6, ]

print("total:", len(numeros))
print("menor valor:",min(numeros))
print("maior valor",max(numeros))


notas = []

for x in range(5):
    codigo_aluno = input("RM:")      #input é para ler um dado fornecido pelo usuário 
    nota = float(input("Nota:"))
    resultado = [codigo_aluno,nota]
    notas.append(resultado) 

print("quantidade de notas", len(notas))

for n in notas:
    codigo_aluno = n[0]
    nota = n[1]
    print("O RM",codigo_aluno, "tirou a nota:", nota)


notas = []

contador = 1

while contador <=5:
    codigo_aluno = input("RM: ")
    nota= float(input("Nota:" ))
    resultado = [codigo_aluno, nota]
    notas.append(resultado)

    # alternativa: contador+=1
    contador = contador + 1

print( "quantidade de notas", len(notas)) 







