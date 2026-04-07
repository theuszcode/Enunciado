#Par ou Impar?
numero = input('Digite um número: ')

if numero.isdigit():
    numero_int = int(numero)

    if numero_int % 2 == 0:
        par_impar_texto = 'par'
    else:
        par_impar_texto = 'ímpar'

    print(f'O número {numero_int} é {par_impar_texto}')
else:
    print('Você não digitou um número inteiro')
    
#Saudações	
queHoras = input('Que horas são?: ')

try:
    hora = int(queHoras)

    if 0 <= hora <= 11:
        print('Bom dia! ')
    elif 12 <= hora <= 17:
        print('Boa tarde! ')
    elif 18 <= hora <= 23:
        print('Boa noite! ')
    else:
        print('Não conheço essa hora')

except:
    print('Por favor, digite apenas números inteiros')
	
#Tamanho do Nome	
nome = input('Digite seu nome: ')
tamanho_nome = len(nome)

if tamanho_nome <= 1:
    print('Digite mais de uma letra.')
elif tamanho_nome <= 4:
    print('Seu nome é curto')
elif tamanho_nome <= 6:
    print('Seu nome é normal')
else:
    print('Seu nome é longo')