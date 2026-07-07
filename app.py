import os

restaurantes = [{'nome':'SUSHI DO GOJO', 'categoria':'JAPONESA', 'ativo': False},
                {'nome':'RESTAURANTE DO REI', 'categoria':'JAPONESA', 'ativo': True},
                {'nome':'PÃOZINHOS DO NANAMI', 'categoria':'PADARIA', 'ativo': False}]

def exibe_titulo():
    print("""
█▀ ▄▀█ █▄▄ █▀█ █▀█   █▀▀ ▀▄▀ █▀█ █▀█ █▀▀ █▀ █▀
▄█ █▀█ █▄█ █▄█ █▀▄   ██▄ █░█ █▀▀ █▀▄ ██▄ ▄█ ▄█
      
      """)

def exibe_opcoes():
    '''Essa função é responsável por exibir as opções do menu principal'''
    print('1. Cadastrar restaurante;')
    print('2. Listar restaurantes;')
    print('3. Ativar restaurante;')
    print('4. Finalizar app.\n')
#/n pula uma linha (deixa em branco)
#strings com apenas aspas simples ou duplas
#não existem apenas aspas simples ou duplas, pode ser colocado triplas (ou duplas) para
# pular linhas ou colocar nomes especiais
#priorizar aspas simples

def finaliza_app():
    exibir_subtitulo("Aplicativo finalizado.")


def opcao_invalida():
    os.system('cls')
    print("Você inseriu uma opção inválida.\n")
    voltar_ao_menu_principal()

def voltar_ao_menu_principal():
    input("Digite uma tecla para voltar ao menu principal: ")
    main()

def exibir_subtitulo(subtitulo):
    os.system("cls")
    #serve para executar um comando do sistema operacional, como se você o digitasse no terminal.
    #cls significa clear screen (limpar a tela) no Windows.
    linha = '-' * (len(subtitulo))
    print(subtitulo.upper())
    print(linha)
    print()

def listar_restaurantes():
    exibir_subtitulo("LISTA DE RESTAURANTES:")
    print(f'{'Nome do restaurante'.ljust(21).upper()} | {'Categoria'.ljust(20).upper()} | {'Status'.upper()}')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'Ativado' if restaurante['ativo'] else 'Desativado'
        print(f'.{nome_restaurante.ljust(20).capitalize()} | {categoria.ljust(20).capitalize()} | {ativo.capitalize()}')
    
    voltar_ao_menu_principal()

def cadastrar_restaurantes():
    exibir_subtitulo("CADASTRO DE RESTAURANTE:")
    nome_restaurante = input("Insira o nome do restaurante: ").upper()
    categoria = input('Digite a categoria do restaurante: ').upper()
    dados_do_restaurante = {'nome':nome_restaurante, 'categoria':categoria, 'ativo':False}
    restaurantes.append(dados_do_restaurante)
    print(f"O restaurante {nome_restaurante.capitalize()} foi cadastrado com sucesso!")

    voltar_ao_menu_principal()

def alterar_estado_restaurante():
    exibir_subtitulo('Estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante: ').upper()
    restaurante_encontrado = False
    
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado =  True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso.' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso.'
            print(mensagem)

    voltar_ao_menu_principal()
        

    if not restaurante_encontrado:
        print ('O restaurante não foi encontrado')


def escolhe_opcoes():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))
        #python utiliza snake case (todas as letras minúsculas ou maiúsculas)
        #vão existir momentos onde é utilizado letra maiúscula no início, como para classes (pascal case)
        #todas as letras maiúsculas para constantes (screaming snake case)
        #todas as letras minúsculas para váriaveis, funções e métodos

        print (f'Você escolheu a opção {opcao_escolhida}.')
        #interpolação de strings  e variáveis

        if opcao_escolhida == 1:
            cadastrar_restaurantes()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alterar_estado_restaurante()
        elif opcao_escolhida == 4:
            finaliza_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()



def main ():
    exibe_titulo()
    exibe_opcoes()
    escolhe_opcoes()

if __name__ == "__main__":
    main()
#todo arquivo Python ganha uma etiqueta chamada __name__
#diz ao python: quem está usando esse arquivo?
#se executar o arquivo diretamente o python entende que este é o arquivo principal e fica como acima
# if "__main__" == "__main__": (true)
# se outro arquivo importou o arquivo (import app):
#o python pensa que app.py não é o principal e está apenas usando as funções dele
#__name__ = "app"    que vira    if "app" == "__main__":  (False)
#então ele não chama a função main()
