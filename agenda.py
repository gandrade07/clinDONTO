# tudo que mexe com as consultas: datas, horarios livres, marcar e cancelar
import datetime

import dados
import cores


def ler_data(texto_pergunta):
    # repete ate a pessoa digitar uma data que existe, no formato DD/MM/AAAA
    while True:
        texto = input(texto_pergunta)
        try:
            datetime.datetime.strptime(texto, '%d/%m/%Y')
            return texto
        except ValueError:
            cores.erro('Data invalida! Use o formato DD/MM/AAAA, exemplo: 20/12/2026')


def data_hora(data, hora):
    # junta a data e a hora num datetime, pra poder comparar com o momento atual
    return datetime.datetime.strptime(data + ' ' + hora, '%d/%m/%Y %H:%M')


def eh_futura(consulta):
    return data_hora(consulta['data'], consulta['hora']) > datetime.datetime.now()


def eh_domingo(data):
    # weekday(): segunda e 0 ... domingo e 6
    return datetime.datetime.strptime(data, '%d/%m/%Y').weekday() == 6


def horario_livre(id_dentista, data, hora, ignorar_id=None):
    # regra de negocio: o dentista nao pode ter duas consultas no mesmo dia e horario
    for c in dados.consultas:
        if c['status'] == 'marcada' and c['dentista'] == id_dentista and c['data'] == data and c['hora'] == hora:
            if c['id'] != ignorar_id:
                return False
    return True


def horarios_livres(id_dentista, data, ignorar_id=None):
    # devolve uma lista so com os horarios que ainda estao vagos e que nao ja passaram
    livres = []
    for hora in dados.horarios:
        if data_hora(data, hora) > datetime.datetime.now() and horario_livre(id_dentista, data, hora, ignorar_id):
            livres.append(hora)
    return livres


def escolher_horario(id_dentista, ignorar_id=None):
    # pede a data e mostra so os horarios livres daquele dentista
    # devolve (data, hora) ou (None, None) se nao der pra marcar
    data = ler_data('Data da consulta (DD/MM/AAAA): ')

    if eh_domingo(data):
        cores.erro('A clinica nao abre aos domingos!')
        return None, None

    livres = horarios_livres(id_dentista, data, ignorar_id)
    if len(livres) == 0:
        cores.erro('Nao tem horario livre nesse dia (ou a data ja passou).')
        return None, None

    print('Horarios livres:')
    for i in range(len(livres)):
        print(i + 1, '-', livres[i])

    escolha = input('Escolha o horario: ')
    if not escolha.isdigit() or int(escolha) < 1 or int(escolha) > len(livres):
        cores.erro('Opcao invalida!')
        return None, None

    hora = livres[int(escolha) - 1]

    # confere de novo a regra de negocio antes de devolver
    if not horario_livre(id_dentista, data, hora, ignorar_id):
        cores.erro('Esse dentista ja tem consulta nesse horario!')
        return None, None

    return data, hora


def marcar(cpf, id_dentista, data, hora):
    nova = {'id': len(dados.consultas) + 1, 'cpf': cpf, 'dentista': id_dentista,
            'data': data, 'hora': hora, 'status': 'marcada'}
    dados.consultas.append(nova)
    return nova


def mostrar(consulta):
    nome_paciente = '(paciente removido)'
    if consulta['cpf'] in dados.pacientes:
        nome_paciente = dados.pacientes[consulta['cpf']]['nome']

    nome_dentista = '(dentista removido)'
    if consulta['dentista'] in dados.dentistas:
        nome_dentista = dados.dentistas[consulta['dentista']]['nome']

    print('#' + str(consulta['id']), '|', consulta['data'], consulta['hora'], '| Paciente:', nome_paciente,
          '| Dr(a).', nome_dentista, '|', consulta['status'])


def buscar(id_consulta):
    for c in dados.consultas:
        if str(c['id']) == id_consulta:
            return c
    return None


def cancelar_do_dentista(id_dentista):
    # usado quando um dentista e removido: as consultas futuras dele sao canceladas
    total = 0
    for c in dados.consultas:
        if c['dentista'] == id_dentista and c['status'] == 'marcada' and eh_futura(c):
            c['status'] = 'cancelada'
            total = total + 1
    return total


def cancelar_do_paciente(cpf):
    total = 0
    for c in dados.consultas:
        if c['cpf'] == cpf and c['status'] == 'marcada' and eh_futura(c):
            c['status'] = 'cancelada'
            total = total + 1
    return total
