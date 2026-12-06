# modulo do paciente: entrar pelo CPF, auto-cadastro e o painel do paciente
import dados
import cores
import agenda
import odonto
import validacao


def cadastrar_paciente(cpf):
    cores.aviso('CPF nao encontrado. Vamos fazer seu cadastro!')
    nome = input('Nome: ').lower()

    idade = input('Idade: ')
    while not validacao.so_numeros(idade):
        cores.erro('Digite a idade so com numeros!')
        idade = input('Idade: ')

    senha = input('Senha (6 caracteres): ')
    while len(senha) != 6:
        cores.erro('A senha deve ter 6 caracteres!')
        senha = input('Senha (6 caracteres): ')

    telefone = input('Telefone (11 numeros): ')
    while len(telefone) != 11:
        cores.erro('O telefone deve ter 11 numeros!')
        telefone = input('Telefone (11 numeros): ')

    dados.pacientes[cpf] = {'nome': nome, 'senha': senha, 'telefone': telefone, 'idade': idade, 'obs': ''}
    cores.sucesso('Cadastro feito com sucesso!')


def entrar_paciente():
    # devolve o CPF de quem entrou, ou '' se errar a senha 3 vezes
    cpf = input('Digite seu CPF: ')
    while len(cpf) != 11 or not validacao.so_numeros(cpf):
        cores.erro('O CPF deve ter 11 numeros!')
        cpf = input('Digite seu CPF: ')

    if cpf in dados.pacientes:
        tentativas = 0
        while tentativas < 3:
            senha = input('Senha: ')
            if senha == dados.pacientes[cpf]['senha']:
                cores.sucesso('Entrou com sucesso!')
                return cpf
            tentativas = tentativas + 1
            cores.erro('Senha incorreta!')
            print('Tentativas restantes:', 3 - tentativas)
        return ''
    else:
        cadastrar_paciente(cpf)
        return cpf


def ver_corpo_clinico():
    cores.titulo('CORPO CLINICO')
    for id_dentista in dados.dentistas:
        d = dados.dentistas[id_dentista]
        print('Dr(a).', d['nome'], '-', d['especialidade'])


def escolher_dentista(cpf):
    # o paciente escolhe a especialidade e depois o dentista
    # devolve o ID do dentista, ou 0 se nao der certo
    especialidade = odonto.escolher_especialidade()
    if especialidade == '':
        return 0

    # regra: odontopediatria so atende criancas ate 12 anos
    if especialidade == 'odontopediatria' and int(dados.pacientes[cpf]['idade']) > 12:
        cores.erro('Odontopediatria atende somente pacientes ate 12 anos.')
        return 0

    disponiveis = []
    for id_dentista in dados.dentistas:
        if dados.dentistas[id_dentista]['especialidade'] == especialidade:
            disponiveis.append(id_dentista)

    if len(disponiveis) == 0:
        cores.aviso('Nao temos dentista dessa especialidade no momento.')
        return 0

    print('Dentistas disponiveis:')
    for id_dentista in disponiveis:
        print('ID', id_dentista, '- Dr(a).', dados.dentistas[id_dentista]['nome'])

    id_escolhido = odonto.ler_id_dentista()
    if id_escolhido == 0:
        return 0
    if id_escolhido not in disponiveis:
        cores.erro('Escolha um dentista da lista!')
        return 0
    return id_escolhido


def agendar_consulta(cpf):
    cores.titulo('AGENDAR CONSULTA')
    id_dentista = escolher_dentista(cpf)
    if id_dentista == 0:
        return

    # 0 porque e uma consulta nova, nao tem nenhuma pra ignorar
    data, hora = agenda.escolher_horario(id_dentista, 0)
    if data == '':
        return

    consulta = agenda.marcar(cpf, id_dentista, data, hora)
    cores.sucesso('Consulta marcada!')
    print('Dr(a).', dados.dentistas[id_dentista]['nome'], '| dia', data, 'as', hora, '| numero:', consulta['id'])


def consultas_futuras(cpf):
    # lista so as consultas marcadas, que ainda vao acontecer, desse paciente
    lista = []
    for c in dados.consultas:
        if c['cpf'] == cpf and c['status'] == 'marcada' and agenda.eh_futura(c['data'], c['hora']):
            lista.append(c)
    return lista


def minhas_consultas(cpf):
    cores.titulo('MINHAS CONSULTAS')
    lista = consultas_futuras(cpf)
    if len(lista) == 0:
        cores.aviso('Voce nao tem consultas marcadas.')
    for c in lista:
        agenda.mostrar(c)


def escolher_minha_consulta(cpf):
    # mostra as consultas futuras do paciente e devolve a escolhida, ou {} se nao achar
    lista = consultas_futuras(cpf)
    if len(lista) == 0:
        cores.aviso('Voce nao tem consultas marcadas.')
        return {}

    for c in lista:
        agenda.mostrar(c)

    numero = input('Digite o numero da consulta: ')
    consulta = agenda.buscar(numero, lista)
    if consulta == {}:
        cores.erro('Consulta nao encontrada!')
    return consulta


def cancelar_consulta(cpf):
    cores.titulo('CANCELAR CONSULTA')
    consulta = escolher_minha_consulta(cpf)
    if consulta == {}:
        return
    certeza = input('Tem certeza que deseja cancelar? (s/n): ').lower()
    if certeza == 's':
        consulta['status'] = 'cancelada'
        cores.sucesso('Consulta cancelada!')


# ---------- funcionalidades novas ----------

def remarcar_consulta(cpf):
    cores.titulo('REMARCAR CONSULTA')
    consulta = escolher_minha_consulta(cpf)
    if consulta == {}:
        return

    # passa o numero da propria consulta pra ela nao contar como horario ocupado
    data, hora = agenda.escolher_horario(consulta['dentista'], consulta['id'])
    if data == '':
        cores.aviso('A consulta antiga continua marcada.')
        return

    consulta['data'] = data
    consulta['hora'] = hora
    cores.sucesso('Consulta remarcada!')
    print('Nova data:', data, 'as', hora)


def historico(cpf):
    # consultas que ja passaram ou foram canceladas
    cores.titulo('HISTORICO')
    achou = False
    for c in dados.consultas:
        if c['cpf'] == cpf:
            if c['status'] == 'cancelada' or not agenda.eh_futura(c['data'], c['hora']):
                agenda.mostrar(c)
                achou = True
    if not achou:
        cores.aviso('Seu historico esta vazio.')


def meus_dados(cpf):
    cores.titulo('MEUS DADOS')
    p = dados.pacientes[cpf]
    print('Nome:', p['nome'])
    print('CPF:', cpf)
    print('Idade:', p['idade'])
    print('Telefone:', p['telefone'])

    print('\n1 - Alterar telefone')
    print('2 - Alterar senha')
    print('0 - Voltar')
    op = input('Escolha: ')

    if op == '1':
        telefone = input('Novo telefone (11 numeros): ')
        while len(telefone) != 11:
            cores.erro('O telefone deve ter 11 numeros!')
            telefone = input('Novo telefone (11 numeros): ')
        p['telefone'] = telefone
        cores.sucesso('Telefone alterado!')
    elif op == '2':
        senha = input('Nova senha (6 caracteres): ')
        while len(senha) != 6:
            cores.erro('A senha deve ter 6 caracteres!')
            senha = input('Nova senha (6 caracteres): ')
        p['senha'] = senha
        cores.sucesso('Senha alterada!')


def painel_paciente(cpf):
    while True:
        cores.titulo('PAINEL DO PACIENTE - ' + dados.pacientes[cpf]['nome'])
        print('1 - Ver corpo clinico')
        print('2 - Agendar consulta')
        print('3 - Minhas consultas')
        print('4 - Cancelar consulta')
        print('5 - Remarcar consulta')
        print('6 - Historico')
        print('7 - Meus dados')
        print('0 - Sair da conta')
        op = input('Escolha: ')

        if op == '1':
            ver_corpo_clinico()
        elif op == '2':
            agendar_consulta(cpf)
        elif op == '3':
            minhas_consultas(cpf)
        elif op == '4':
            cancelar_consulta(cpf)
        elif op == '5':
            remarcar_consulta(cpf)
        elif op == '6':
            historico(cpf)
        elif op == '7':
            meus_dados(cpf)
        elif op == '0':
            break
        else:
            cores.erro('Opcao invalida!')
