def validar(frase):
    return frase.strip() != ''  # Evita salvar frases vazias ou só espaços

with open('dados.txt', 'w', encoding='utf-8') as arq:
    while True:
        frase = input('Digite uma frase (ou sair): ')
        
        if frase.lower() == 'sair':
            print('Programa encerrado. As frases foram salvas em "dados.txt".')
            break
        
        if validar(frase):
            arq.write(frase + '\n')
            print('Frase salva!')
        else:
            print('Frase inválida, tente novamente.')
        