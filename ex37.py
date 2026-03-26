def faixa_etaria(idade):
    if idade < 12:
        return 'Criança'
    else:
        return 'Adulto'

while True:
    idade = input('Digite a idade ou SAIR: ')
    
    if idade.lower() == 'sair':
        break
    
    idade = int(idade)
    print(faixa_etaria(idade))