# modulo da secretaria / administracao
import dados
import cores
import agenda
import odonto
import validacao


def login_adm():
    # devolve o usuario que entrou, ou '' se errar 3 vezes
    tentativas = 0
    while tentativas < 3:
        usuario = input('Usuario: ').lower()
        senha = input('Senha: ')
        if usuario in dados.secretarias and dados.secretarias[usuario]['senha'] == senha:
            cores.sucesso('Bem-vindo(a), ' + dados.secretarias[usuario]['nome'] + '!')
            return usuario
        tentativas = tentativas + 1
        cores.erro('Usuario ou senha incorretos!')
        print('Tentativas restantes:', 3 - tentativas)
    return ''


# ---------- consultorios ----------

def cadastrar_sala():
    nome = input('Nome da sala (ex: Sala 1): ')
    if nome in dados.salas:
        cores.erro('Essa sala ja existe!')
        return
    dados.salas[nome] = []
    cores.sucesso('Sala cadastrada!')


def escolher_sala():
    # devolve o nome da sala, ou '' se nao achar
    if len(dados.salas) == 0:
        cores.aviso('Nenhuma sala cadastrada.')
        return ''
    for nome in dados.salas:
        print('-', nome)
    nome = input('Nome da sala: ')
    if nome not in dados.salas:
        cores.erro('Sala nao encontrada!')
        return ''
    return nome


def vincular_dentista():
    sala = escolher_sala()
    if sala == '':
        return
    odonto.listar_dentistas()
    id_dentista = odonto.ler_id_dentista()
    if id_dentista == 0:
        return
    if id_dentista in dados.salas[sala]:
        cores.aviso('Esse dentista ja atende nessa sala.')
    else:
        dados.salas[sala].append(id_dentista)
        cores.sucesso('Dentista vinculado a ' + sala + '!')


def desvincular_dentista():
    sala = escolher_sala()
    if sala == '':
        return
    id_dentista = odonto.ler_id_dentista()
    if id_dentista == 0:
        return
    if id_dentista in dados.salas[sala]:
        dados.salas[sala].remove(id_dentista)
        cores.sucesso('Dentista desvinculado!')
    else:
        cores.erro('Esse dentista nao atende nessa sala.')


def listar_salas():
    if len(dados.salas) == 0:
        cores.aviso('Nenhuma sala cadastrada.')
    for nome in dados.salas:
        print(nome + ':')
        if len(dados.salas[nome]) == 0:
            print('   (nenhum dentista)')
        for id_dentista in dados.salas[nome]:
            print('   Dr(a).', dados.dentistas[id_dentista]['nome'], '-', dados.dentistas[id_dentista]['especialidade'])


def menu_salas():
    while True:
        cores.titulo('GESTAO DE CONSULTORIOS')
        print('1 - Cadastrar sala')
        print('2 - Vincular dentista a sala')
        print('3 - Desvincular dentista da sala')
        print('4 - Listar salas')
        print('0 - Voltar')
        op = input('Escolha: ')

        if op == '1':
            cadastrar_sala()
        elif op == '2':
            vincular_dentista()
        elif op == '3':
            desvincular_dentista()
        elif op == '4':
            listar_salas()
        elif op == '0':
            break
        else:
            cores.erro('Opcao invalida!')


# ---------- pacientes ----------

def mostrar_paciente(cpf):
    p = dados.pacientes[cpf]
    print('CPF', cpf, '|', p['nome'], '| idade', p['idade'], '| tel', p['telefone'], '| obs:', p['obs'])


def listar_pacientes():
    if len(dados.pacientes) == 0:
        cores.aviso('Nenhum paciente cadastrado.')
    for cpf in dados.pacientes:
        mostrar_paciente(cpf)


def buscar_paciente():
    termo = input('Digite o nome ou o CPF: ').lower()
    achou = False
    for cpf in dados.pacientes:
        if termo == cpf or termo in dados.pacientes[cpf]['nome']:
            mostrar_paciente(cpf)
            achou = True
    if not achou:
        cores.aviso('Nenhum paciente encontrado.')


def atualizar_paciente():
    cpf = input('CPF do paciente: ')
    if cpf not in dados.pacientes:
        cores.erro('Paciente nao encontrado!')
        return

    p = dados.pacientes[cpf]
    mostrar_paciente(cpf)
    print('1 - Nome')
    print('2 - Idade')
    print('3 - Telefone')
    op = input('O que deseja atualizar: ')

    if op == '1':
        p['nome'] = input('Novo nome: ').lower()
    elif op == '2':
        idade = input('Nova idade: ')
        if not validacao.so_numeros(idade):
            cores.erro('Idade invalida!')
            return
        p['idade'] = idade
    elif op == '3':
        telefone = input('Novo telefone: ')
        if len(telefone) != 11:
            cores.erro('Telefone invalido!')
            return
        p['telefone'] = telefone
    else:
        cores.erro('Opcao invalida!')
        return
    cores.sucesso('Paciente atualizado!')


def adicionar_observacao():
    cpf = input('CPF do paciente: ')
    if cpf not in dados.pacientes:
        cores.erro('Paciente nao encontrado!')
        return
    obs = input('Observacao/alergia: ')
    if dados.pacientes[cpf]['obs'] == '':
        dados.pacientes[cpf]['obs'] = obs
    else:
        # junta com o que ja tinha, sem apagar
        dados.pacientes[cpf]['obs'] = dados.pacientes[cpf]['obs'] + '; ' + obs
    cores.sucesso('Observacao adicionada!')


def pacientes_com_observacao():
    # funcionalidade nova: lista so quem tem alergia ou observacao
    achou = False
    for cpf in dados.pacientes:
        if dados.pacientes[cpf]['obs'] != '':
            mostrar_paciente(cpf)
            achou = True
    if not achou:
        cores.aviso('Nenhum paciente com observacao.')


def remover_paciente():
    cpf = input('CPF do paciente: ')
    if cpf not in dados.pacientes:
        cores.erro('Paciente nao encontrado!')
        return
    mostrar_paciente(cpf)
    certeza = input('Isso cancela as consultas futuras dele. Tem certeza? (s/n): ').lower()
    if certeza == 's':
        agenda.cancelar_do_paciente(cpf)
        del dados.pacientes[cpf]
        cores.sucesso('Paciente removido!')


def menu_pacientes():
    while True:
        cores.titulo('GESTAO DE PACIENTES')
        print('1 - Listar todos')
        print('2 - Buscar por nome/CPF')
        print('3 - Atualizar dados')
        print('4 - Adicionar observacao/alergia')
        print('5 - Ver pacientes com observacao/alergia')
        print('6 - Remover paciente')
        print('0 - Voltar')
        op = input('Escolha: ')

        if op == '1':
            listar_pacientes()
        elif op == '2':
            buscar_paciente()
        elif op == '3':
            atualizar_paciente()
        elif op == '4':
            adicionar_observacao()
        elif op == '5':
            pacientes_com_observacao()
        elif op == '6':
            remover_paciente()
        elif op == '0':
            break
        else:
            cores.erro('Opcao invalida!')


# ---------- agenda geral ----------

def mostrar_lista(lista):
    if len(lista) == 0:
        cores.aviso('Nenhuma consulta encontrada.')
    for c in lista:
        agenda.mostrar(c)


def ver_agenda_completa():
    mostrar_lista(dados.consultas)


def filtrar_por_dentista():
    odonto.listar_dentistas()
    id_dentista = odonto.ler_id_dentista()
    if id_dentista == 0:
        return
    lista = []
    for c in dados.consultas:
        if c['dentista'] == id_dentista:
            lista.append(c)
    mostrar_lista(lista)


def filtrar_por_data():
    data = agenda.ler_data('Data (DD/MM/AAAA): ')
    lista = []
    for c in dados.consultas:
        if c['data'] == data:
            lista.append(c)
    mostrar_lista(lista)


def cancelar_qualquer():
    # so da pra cancelar consulta marcada que ainda vai acontecer
    lista = []
    for c in dados.consultas:
        if c['status'] == 'marcada' and agenda.eh_futura(c['data'], c['hora']):
            lista.append(c)
    mostrar_lista(lista)
    if len(lista) == 0:
        return

    numero = input('Numero da consulta para cancelar: ')
    consulta = agenda.buscar(numero, lista)
    if consulta == {}:
        cores.erro('Consulta nao encontrada!')
        return
    consulta['status'] = 'cancelada'
    cores.sucesso('Consulta cancelada!')


def menu_agenda():
    while True:
        cores.titulo('AGENDA GERAL')
        print('1 - Ver agenda completa')
        print('2 - Filtrar por dentista')
        print('3 - Filtrar por data')
        print('4 - Cancelar consulta de um paciente')
        print('0 - Voltar')
        op = input('Escolha: ')

        if op == '1':
            ver_agenda_completa()
        elif op == '2':
            filtrar_por_dentista()
        elif op == '3':
            filtrar_por_data()
        elif op == '4':
            cancelar_qualquer()
        elif op == '0':
            break
        else:
            cores.erro('Opcao invalida!')


# ---------- funcionalidade nova: relatorio ----------

def relatorio():
    cores.titulo('RELATORIO DA CLINICA')
    marcadas = 0
    canceladas = 0
    for c in dados.consultas:
        if c['status'] == 'marcada':
            marcadas = marcadas + 1
        else:
            canceladas = canceladas + 1

    print('Pacientes cadastrados:', len(dados.pacientes))
    print('Dentistas cadastrados:', len(dados.dentistas))
    print('Salas:', len(dados.salas))
    print('Consultas marcadas:', marcadas)
    print('Consultas canceladas:', canceladas)

    print('\nConsultas marcadas por dentista:')
    for id_dentista in dados.dentistas:
        total = 0
        for c in dados.consultas:
            if c['dentista'] == id_dentista and c['status'] == 'marcada':
                total = total + 1
        print('Dr(a).', dados.dentistas[id_dentista]['nome'], ':', total)


def painel_adm(usuario):
    while True:
        cores.titulo('PAINEL DA ADMINISTRACAO - ' + dados.secretarias[usuario]['nome'])
        print('1 - Gestao de dentistas')
        print('2 - Gestao de consultorios')
        print('3 - Gestao de pacientes')
        print('4 - Agenda geral')
        print('5 - Relatorio da clinica')
        print('0 - Sair da conta')
        op = input('Escolha: ')

        if op == '1':
            odonto.menu_dentistas()
        elif op == '2':
            menu_salas()
        elif op == '3':
            menu_pacientes()
        elif op == '4':
            menu_agenda()
        elif op == '5':
            relatorio()
        elif op == '0':
            break
        else:
            cores.erro('Opcao invalida!')
