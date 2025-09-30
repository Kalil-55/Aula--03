contador = 0
soma = 0 

while contador < 5:
    num = int(input('Digite o numero que deseja somar: '))
    soma += num
    contador +=1

media = soma / 5
print(media)