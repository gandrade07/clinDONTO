# mensagens coloridas no terminal usando o pacote externo colorama
from colorama import Fore, init

# autoreset faz a cor voltar ao normal depois de cada print
init(autoreset=True)


def titulo(texto):
    print(Fore.CYAN + '\n---- ' + texto + ' ----')


def sucesso(texto):
    print(Fore.GREEN + texto)


def erro(texto):
    print(Fore.RED + texto)


def aviso(texto):
    print(Fore.YELLOW + texto)
