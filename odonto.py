# gestao de dentistas (CRUD): cadastrar, listar, buscar, atualizar e remover
import dados
import cores
import agenda
import validacao


def escolher_especialidade():
    # mostra as especialidades e devolve a escolhida, ou '' se for invalida
    print('Especialidades:')
    for i in range(len(dados.esp)):
        print(i + 1, '-', dados.esp[i])
    escolha = input('Escolha a especialidade: ')
    if not validacao.opcao_valida(escolha, len(dados.esp)):
        cores.erro('Especialidade invalida!')
        return ''
    return dados.esp[int(escolha) - 1]


def ler_id_dentista():
    # pede o ID e devolve ele como numero, ou 0 se o dentista nao existir
    texto = input('ID do dentista: ')
    if validacao.so_numeros(texto) and int(texto) in dados.dentistas:
        return int(texto)
    cores.erro('Dentista nao encontrado!')
    return 0


def mostrar_dentista(id_dentista):
    d = dados.dentistas[id_dentista]
    print('ID', id_dentista, '| Dr(a).', d['nome'], '| CRO', d['cro'], '|', d['especialidade'])


def listar_dentistas():
    if len(dados.dentistas) == 0:
        cores.aviso('Nenhum dentista cadastrado.')
    for id_dentista in dados.dentistas:
        mostrar_dentista(id_dentista)


def novo_id():
    # pega o maior ID que existe e soma 1, assim nunca repete
    maior = 0
    for id_dentista in dados.dentistas:
        if id_dentista > maior:
            maior = id_dentista
    return maior + 1


def ler_cro():
    cro = input('CRO (4 ou 5 numeros): ')
    while not validacao.so_numeros(cro) or len(cro) < 4 or len(cro) > 5:
        cores.erro('CRO invalido!')
        cro = input('CRO (4 ou 5 numeros): ')
    return cro


def cadastrar_dentista():
    nome = input('Nome do dentista: ')
    cro = ler_cro()

    for id_dentista in dados.dentistas:
        if dados.dentistas[id_dentista]['cro'] == cro:
            cores.erro('Ja existe dentista com esse CRO!')
            return

    especialidade = escolher_especialidade()
    if especialidade == '':
        return

    id_dentista = novo_id()
    dados.dentistas[id_dentista] = {'nome': nome, 'cro': cro, 'especialidade': especialidade}
    cores.sucesso('Dentista cadastrado!')
    print('ID do dentista:', id_dentista)


def buscar_dentista():
    termo = input('Digite o ID, nome ou especialidade: ').lower()
    achou = False
    for id_dentista in dados.dentistas:
        d = dados.dentistas[id_dentista]
        mesmo_id = validacao.so_numeros(termo) and int(termo) == id_dentista
        if mesmo_id or termo in d['nome'].lower() or termo in d['especialidade']:
            mostrar_dentista(id_dentista)
            achou = True
    if not achou:
        cores.aviso('Nenhum dentista encontrado.')


def atualizar_dentista():
    id_dentista = ler_id_dentista()
    if id_dentista == 0:
        return

    mostrar_dentista(id_dentista)
    print('1 - Nome')
    print('2 - CRO')
    print('3 - Especialidade')
    op = input('O que deseja atualizar: ')

    if op == '1':
        dados.dentistas[id_dentista]['nome'] = input('Novo nome: ')
    elif op == '2':
        dados.dentistas[id_dentista]['cro'] = ler_cro()
    elif op == '3':
        especialidade = escolher_especialidade()
        if especialidade == '':
            return
        dados.dentistas[id_dentista]['especialidade'] = especialidade
    else:
        cores.erro('Opcao invalida!')
        return
    cores.sucesso('Dentista atualizado!')


def remover_dentista():
    id_dentista = ler_id_dentista()
    if id_dentista == 0:
        return

    mostrar_dentista(id_dentista)
    certeza = input('Isso cancela as consultas futuras dele. Tem certeza? (s/n): ').lower()
    if certeza != 's':
        cores.aviso('Remocao cancelada.')
        return

    canceladas = agenda.cancelar_do_dentista(id_dentista)

    # tira o dentista das salas em que ele atendia
    for sala in dados.salas:
        if id_dentista in dados.salas[sala]:
            dados.salas[sala].remove(id_dentista)

    del dados.dentistas[id_dentista]
    cores.sucesso('Dentista removido!')
    print('Consultas canceladas:', canceladas)


def menu_dentistas():
    while True:
        cores.titulo('GESTAO DE DENTISTAS')
        print('1 - Cadastrar')
        print('2 - Listar')
        print('3 - Buscar')
        print('4 - Atualizar')
        print('5 - Remover')
        print('0 - Voltar')
        op = input('Escolha: ')

        if op == '1':
            cadastrar_dentista()
        elif op == '2':
            listar_dentistas()
        elif op == '3':
            buscar_dentista()
        elif op == '4':
            atualizar_dentista()
        elif op == '5':
            remover_dentista()
        elif op == '0':
            break
        else:
            cores.erro('Opcao invalida!')
