# dados que ja comecam salvos no sistema

# paciente: a chave e o CPF
pacientes = {
    '12345678900': {'nome': 'joao', 'senha': '123456', 'telefone': '83999990001', 'idade': '25', 'obs': ''},
    '14718635497': {'nome': 'grazi', 'senha': '123456', 'telefone': '83999990002', 'idade': '8', 'obs': ''}
}

# dentista: a chave e o ID (numero)
dentistas = {
    1: {'nome': 'Ana Lima', 'cro': '12345', 'especialidade': 'ortodontia'},
    2: {'nome': 'Carlos Silva', 'cro': '67890', 'especialidade': 'implantodontia'},
    3: {'nome': 'Beatriz Costa', 'cro': '11223', 'especialidade': 'endodontia'},
    4: {'nome': 'Daniela Souza', 'cro': '33445', 'especialidade': 'clinica geral'},
    5: {'nome': 'Eduardo Lima', 'cro': '55667', 'especialidade': 'odontopediatria'}
}

# secretaria: a chave e o usuario
secretarias = {
    'admin': {'nome': 'Joao Vitor', 'senha': '123456'},
    'secretaria': {'nome': 'Graziela', 'senha': '123456'}
}

# sala: a chave e o nome da sala, o valor e a lista de IDs dos dentistas que atendem nela
salas = {}

# consultas: uma lista, cada consulta e um dicionario
# exemplo: {'id': 1, 'cpf': '12345678900', 'dentista': 1, 'data': '20/12/2026', 'hora': '09:00', 'status': 'marcada'}
consultas = []

esp = ['ortodontia', 'implantodontia', 'endodontia', 'clinica geral',
       'dentistica', 'odontopediatria', 'protese dentaria',
       'estomatologia', 'harmonizacao orofacial', 'bucomaxilo']

# horarios em que a clinica atende
horarios = ['08:00', '09:00', '10:00', '11:00', '14:00', '15:00', '16:00', '17:00']
