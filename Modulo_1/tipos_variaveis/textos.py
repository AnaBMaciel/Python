# Declarações de variáveis do tipo texto (string)
nome_completo = "João da Silva"

nome_completo_aspas = """João 
da Silva""" # Aspas triplas permitem quebras de linha

nome_completo_quebra = "João \
da Silva" # É como se fosse uma quebra de linha, mas não é. O \ indica que a string continua na linha seguinte

nome = "João"
sobrenome = "da Silva"

# Formas de concatenar strings
print("Nome completo(1a forma):", nome_completo) # existe uma vírgula entre as strings, que adiciona um espaço entre elas
print("Nome completo(2a forma):" + nome_completo) # existe um + entre as strings, que não adiciona um espaço entre elas
print("Nome completo(3a forma):", nome + sobrenome) 
print("Nome completo(4a forma):", nome, sobrenome)
print("Nome completo(5a forma):", nome_completo_aspas) 
print("Nome completo(6a forma):", nome_completo_quebra) 
print("Nome completo(7a forma): %s" % nome_completo) # %s é um placeholder para uma string
print("Nome completo(8a forma): %s %s" % (nome, sobrenome)) # %s é um placeholder para uma string, e podemos passar mais de uma variável para o print, é obrigatório colocar as variáveis entre parênteses
print(f"Nome completo(9a forma): {nome_completo}") # f-string é uma forma de formatar strings, e podemos colocar variáveis dentro das chaves
print("Nome completo(10a forma): {} {}".format(nome, sobrenome)) # .format é uma forma de formatar strings, e podemos colocar variáveis dentro das chaves





