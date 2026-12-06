# funcoes pra conferir o que a pessoa digitou


def so_numeros(texto):
    # devolve True se o texto tiver so numeros (e nao estiver vazio)
    if len(texto) == 0:
        return False
    for letra in texto:
        if letra not in '0123456789':
            return False
    return True


def opcao_valida(texto, maximo):
    # confere se a pessoa digitou um numero entre 1 e o maximo
    if so_numeros(texto) and int(texto) >= 1 and int(texto) <= maximo:
        return True
    return False
