n = input('Digite algo: ')

if n.isnumeric() == True:
    print('{} é um número'.format(n))
elif n.isalpha() == True:
    print('{} é uma letra'.format(n))
    if n.isupper() == True:
        print('{} está em maiúsculo'.format(n))
    else:
        print('{} está em minúsculo'.format(n))
elif n.isalnum() == True:
    print('{} é um alfanumérico'.format(n))