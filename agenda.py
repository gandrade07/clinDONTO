# tudo que mexe com as consultas: datas, horarios livres, marcar e cancelar
import datetime

import dados
import cores
import validacao


def agora():
    # pega o dia e a hora de agora e transforma em numeros
    # exemplo: 06/12/2026 as 10:30 vira hoje = 20261206 e hora = 1030
    momento = datetime.datetime.now()
    hoje = momento.year * 10000 + momento.month * 100 + momento.day
    hora = momento.hour * 100 + momento.minute
    return hoje, hora


def data_numero(data):
    # '20/12/2026' vira 20261220 (ano, mes, dia), assim da pra comparar com > e <
    return int(data[6:10]) * 10000 + int(data[3:5]) * 100 + int(data[0:2])


def hora_numero(hora):
    # '09:30' vira 930
    return int(hora[0:2]) * 100 + int(hora[3:5])


def eh_futura(data, hora):
    hoje, hora_agora = agora()
    if data_numero(data) > hoje:
        return True
    if data_numero(data) == hoje and hora_numero(hora) > hora_agora:
        return True
    return False


def ler_data(pergunta):
    # repete ate a pessoa digitar uma data no formato DD/MM/AAAA
    while True:
        data = input(pergunta)
        if len(data) == 10 and data[2] == '/' and data[5] == '/':
            dia = data[0:2]
            mes = data[3:5]
            ano = data[6:10]
            if validacao.so_numeros(dia + mes + ano):
                if int(dia) >= 1 and int(dia) <= 31 and int(mes) >= 1 and int(mes) <= 12:
                    return data
        cores.erro('Data invalida! Use o formato DD/MM/AAAA, exemplo: 20/12/2026')


def horario_livre(id_dentista, data, hora, id_ignorado):
    # regra de negocio: o dentista nao pode ter duas consultas no mesmo dia e horario
    # id_ignorado: na hora de remarcar, a propria consulta nao conta como ocupada
    for c in dados.consultas:
        if c['status'] == 'marcada' and c['dentista'] == id_dentista and c['data'] == data and c['hora'] == hora:
            if c['id'] != id_ignorado:
                return False
    return True


def horarios_livres(id_dentista, data, id_ignorado):
    # devolve uma lista so com os horarios vagos e que ainda nao passaram
    livres = []
    for hora in dados.horarios:
        if eh_futura(data, hora) and horario_livre(id_dentista, data, hora, id_ignorado):
            livres.append(hora)
    return livres


def escolher_horario(id_dentista, id_ignorado):
    # pede a data e mostra so os horarios livres daquele dentista
    # devolve a data e a hora, ou '' e '' se nao der pra marcar
    data = ler_data('Data da consulta (DD/MM/AAAA): ')

    livres = horarios_livres(id_dentista, data, id_ignorado)
    if len(livres) == 0:
        cores.erro('Nao tem horario livre nesse dia (ou a data ja passou).')
        return '', ''

    print('Horarios livres:')
    for i in range(len(livres)):
        print(i + 1, '-', livres[i])

    escolha = input('Escolha o horario: ')
    if not validacao.opcao_valida(escolha, len(livres)):
        cores.erro('Opcao invalida!')
        return '', ''

    # o menu comeca em 1, mas a lista comeca em 0, por isso o - 1
    hora = livres[int(escolha) - 1]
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

    print('Consulta', consulta['id'], '|', consulta['data'], consulta['hora'], '| Paciente:', nome_paciente,
          '| Dr(a).', nome_dentista, '|', consulta['status'])


def buscar(numero, lista):
    # procura a consulta pelo numero dentro de uma lista
    # devolve a consulta, ou {} (dicionario vazio) se nao achar
    if validacao.so_numeros(numero):
        for c in lista:
            if c['id'] == int(numero):
                return c
    return {}


def cancelar_do_dentista(id_dentista):
    # usado quando um dentista e removido: as consultas futuras dele sao canceladas
    total = 0
    for c in dados.consultas:
        if c['dentista'] == id_dentista and c['status'] == 'marcada' and eh_futura(c['data'], c['hora']):
            c['status'] = 'cancelada'
            total = total + 1
    return total


def cancelar_do_paciente(cpf):
    total = 0
    for c in dados.consultas:
        if c['cpf'] == cpf and c['status'] == 'marcada' and eh_futura(c['data'], c['hora']):
            c['status'] = 'cancelada'
            total = total + 1
    return total
