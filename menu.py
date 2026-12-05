import cores


def menu_inicial():
    cores.titulo('CLINDONTO')
    print('1 - SOU PACIENTE')
    print('2 - SOU DA ADMINISTRACAO')
    print('3 - SAIR')
    op = input('Digite sua opcao: ')
    return op
