# ClinDONTO 2.0 - arquivo principal
# para rodar: python clinDONTO-2.0.py
import menu as mn
import paciente as pc
import administrador as adm
import cores

while True:
    op = mn.menu_inicial()

    if op == '1':
        cpf = pc.entrar_paciente()
        if cpf != None:
            pc.painel_paciente(cpf)

    elif op == '2':
        usuario = adm.login_adm()
        if usuario != None:
            adm.painel_adm(usuario)

    elif op == '3':
        cores.sucesso('Encerrando o sistema ClinDONTO...')
        break

    else:
        cores.erro('Opcao invalida!')
