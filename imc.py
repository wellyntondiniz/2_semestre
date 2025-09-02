nome = input('Informe seu nome:')
peso = float(input('Informe seu peso:'))
idade = int(input('Informe sua idade:'))
altura = float(input('informe sua altura:'))

imc = peso / (altura * altura)

print('%.2f' %imc)

if imc < 16:
    print('Baixo peso Grau I')
elif imc < 16.99:
    print('Baixo peso Grau II')
elif imc < 18.49:
    print('Baixo peso Grau III')
elif imc < 24.99:
    print('Peso adequado')
elif imc < 29.99:
    print('Sobrepeso')
elif imc < 34.99:
    print('Obesidade grau I')
elif imc < 39.99:
    print('Obesidade grau II')
else:
    print('Obesidade grau III')



