id_global=5270819 #var global contendo o RU para usar como ID
lista_funcionarios=[             #dicionario dentro da lista contendo os funcionarios para teste
    #{'id':5270819,'nome':'Vinicius Eduardo Dias da Silva',
    #'setor':'T.I','salario':10000.00},
    #{'id':5270818,'nome':'Calos Antonio',
     #'setor':'T.I','salario':3500.00},
    #{'id':5270817,'nome':'Marcos Tulio','setor':'ESTOQUE','salario':2000.00}
]
def cadastrarfunc(): #funcao de cadastrar usando a var id_global e atribuindo setores
    global id_global
    print('----------------Menu de Cadastro de Funcionario-----------------')
    nomefunc=input('Qual o nome do funcionario a ser cadastrado?')
    id_global+=1 #para que cada id de funcionario adicionado seja progressivo um a um
    setor = {1: 'T.I', 2: 'ESTOQUE', 3: 'FINANCEIRO', 4: 'VENDAS'}
    while True: #loop para repetir até que coloque as informações validas
        try:
           setorfunc = int(input('Qual setor do funcionario? 1)T.I| 2)ESTOQUE| 3)FINANCEIRO| 4)VENDAS'))
           if setorfunc in setor:
              setor_nome=setor[setorfunc]
              break # se o setor digitado existir usa ele pra atribuir ao novo funcionario cadastrado
           else:
            print('Setor invalido,tente novamente')
        except ValueError: #caso coloque um valor invalido
           print('digite um valor válido')
    salariofunc=float(input('Qual o salário a ser atribuido ao funcionario?'))
    #colocando devidamente as informações do funcionario
    funcionario={'id':id_global,
                 'nome':nomefunc,
                 'setor':setor_nome,
                 'salario':salariofunc}
    lista_funcionarios.append(funcionario)#adicionando ao final da lista
    print(f'Funcionario:{nomefunc} cadastrado com sucesso o novo ID é : {id_global}')

def consultarfunc(): #funcao para os filtros de busca
    print('----------------Menu de Consulta de Funcionarios----------')
    print('-| 1) CONSULTAR TODOS ')
    print('-| 2) CONSULTAR POR ID ')
    print('-| 3) CONSULTAR POR SETOR ')
    print('-| 4) RETORNAR AO MENU')
    decisao=int(input('O que deseja fazer?'))
    if decisao==1:#mostra todos da lista
        print('-----------------------------------------------------')
        print('Funcionarios:')
        print('-----------------------------------------------------')
        for funcionario in lista_funcionarios: #dentro da lista pegar as informações de um por um e colocar no layout
            print(f"id:{funcionario['id']} | Nome: {funcionario['nome']} | Setor:{funcionario['setor']} | Salário: R${funcionario['salario']}")
            print('\n-------------------------------------------------------')
    elif decisao==2:#mostra pelo id
      busca=int(input('Qual id deseja que seja mostrado?'))
      encontrado = False
      for funcionario in lista_funcionarios: #for para achar o id na lista
        if funcionario['id']==busca:
            print('---------------------------------------')
            print(f'funcionario encontrado: {funcionario}')
            encontrado=True
            break #se for achado sai do loop
      if not encontrado:
          print('Funcionar1io não encontrado!!')
    elif decisao==3:#procura por setor
       setor = {1: 'T.I', 2: 'ESTOQUE', 3: 'FINANCEIRO', 4: 'VENDAS'}
       try:
         busca=int(input('Qual setor deseja ser mostrado? 1)T.I|2)ESTOQUE|3)FINANCEIRO|4)VENDAS'))
         if busca not in setor:#para ver se o setor digitado esta correto
            print('Setor inválido')
            return
         setor_nome=setor[busca] #procura pelo setor do seu respectivo número
       except ValueError: #except se o valor estiver errado
        print('Entrada invalida')
        return
       print(f'LISTANDO OS FUNCIONARIOS DO SETOR {busca}')
       encontrados=False
       for func in lista_funcionarios:#para cada funcionario da lista procura pelo campo setor que seja igual ao digitado
           if func['setor']==setor_nome:
            print(f"ID:{func['id']}| Nome: {func['nome']} | Setor:{func['setor']} | Salário: R${func['salario']}")
            encontrados=True
       if not encontrados:
            print('nenhum funcionario encontrado no setor!')
    elif decisao==4: #para sair para o menu principal
        return
    else:
        print('Digite uma opção válida!!')
def removerfunc(): #funcao para remover funcionario
    while True:
        try:
          idremocao=int(input('Insira o ID do funcionario a ser removido'))
        except ValueError:
           print(f'funcionario com ID {idremocao} não encontrado')#caso nao encontrar o id
           continue
        for func in lista_funcionarios:
         if func['id']==idremocao: #faz o mesmo processo de procura que na busca por ID
            lista_funcionarios.remove(func) #usa o método de remover da lista pelo campo chave
            print(f'funcionario do ID {idremocao} removido com sucesso')
            return
        print(f'funcionario com ID {idremocao} não encontrado.Tente novamente')

op=0 #para poder dar inicio ao loop
while op!=4: #até que seja digitado a opção 4
 print('------------------------------------------------------------------------------')
 print('--------BEM VINDO AO MENU DE CONSULTA VINICIUS EDUARDO DIAS DA SILVA----------')
 print('---------------------------Que ação deseja tomar?-----------------------------')
 print('------| 1) CADASTRAR FUNCIONÁRIO              |-')
 print('------| 2) CONSULTAR FUNCIONÁRIO              |-')
 print('------| 3) REMOVER FUNCIONÁRIO                |-')
 print('------| 4) SAIR DO PROGRAMA                   |-')
 print('------------------------------------------------------------------------------')
 op=int(input('DIGITE A OPÇÃO DESEJADA (1/2/3/4) ====>'))
 if op==1:#chama a função de cadastrar
    cadastrarfunc()
 elif op==2:#chama a função de consultar com suas devidas opções
    consultarfunc()
 elif op==3: #chama a função de remover o funcionário
     removerfunc()


