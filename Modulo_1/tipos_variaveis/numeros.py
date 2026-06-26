# Inteiro
numero_inteiro = 10
print("Número inteiro: ", numero_inteiro)

# Real com ponto flutuante (float)
numero_real = 10.5
print("Número real (float): ", numero_real)

# type () - Essa função retorna o tipo da variável
print("Tipo da variável numero_inteiro: ", type(numero_inteiro))
print("Tipo da variável numero_real: ", type(numero_real))

# soma +
soma = 1 + 1
print("Soma 1 + 1 = ", soma)

# subtracao -
substracao = 1 - 1
print("Subtração 1 - 1 = ", substracao)

# multilicacao *
multiplicacao = 2 * 2
print("Multiplicação 2 x 2 = ", multiplicacao)

# divisao /
divisao = 10 / 2
print("Divisão 10 por 2 = ", divisao)
print("Tipo da variável divisao: ", type(divisao))

# int() - Converte o tipo da variável para inteiro
print("Divisão convertida para inteiro: ", int(divisao))

# float() - Converte o tipo da variável para float
print("Soma convertida para float: ", float(soma))

# modulo % - Retorna o resto da divisão
modulo = 10 % 3
print("Resto da divisão 10 por 3 = ", modulo)

# Usando modulo para verificar se um número é par ou ímpar
numero = 11
if numero % 2 == 0:
    print("O número", numero, "é par.")
else:
    print("O número", numero, "é ímpar.")

# Divisão inteira // - Retorna o quociente da divisão
divisao_inteira = 10 // 3
print("Quociente da divisão inteira 10 por 3 = ", divisao_inteira)
print("Tipo da variável divisao_inteira: ", type(divisao_inteira))