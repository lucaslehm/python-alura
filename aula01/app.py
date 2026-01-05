print('Olá mundo! ' + "5")

valor1 = 5
valor2 = 6

soma = valor1 + valor2

print(soma)

nome = 'Lucas'
sobrenome = 'Lehm'

nome_completo = f'{nome} {sobrenome}'

print(nome_completo)

texto_bugado = '   LUCas Marques  LEhm    '

print(texto_bugado)

texto_arrummado = texto_bugado.strip().upper().replace('  ', ' ')

print(texto_arrummado)

idade = 20

if idade >= 18:
    print("Pode entrar na festa")
    print("Bem-vindo!")
else:
    print("Acesso negado")