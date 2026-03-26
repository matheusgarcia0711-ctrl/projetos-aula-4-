soma = 0
cont = 0

while True:
    n = int(input('Digite n: '))
    
    if n == 0:
        break
    
    soma += n
    cont += 1

print('Soma:', soma)
print('Quantidade:', cont)
