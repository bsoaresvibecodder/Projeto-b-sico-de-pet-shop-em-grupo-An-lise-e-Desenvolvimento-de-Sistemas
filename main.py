# TRABALHO BY: SAMUEL, CAIO, GABRIEL

#=========================================
# ANTENÇÃO 
#=========================================
# NECESSARIO SQLite e SQLite Viewer PARA RODAR O CODIGO
#=========================================



# puxa as funções do outro arquivo
from funcoes import cadastro_completo, cadastrar_pet, relatorio_completo, listar_clientes, listar_pets, pets_por_cliente, total_vendas, menu_de_servicos_pet
import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()
erro_ban = sqlite3.IntegrityError



# MENU PRINCIPAL

while True:
    print("======== MENU PRINCIPAL ==========")
    print("Escolha uma opção: \n1 - Cadastrar cliente \n2 - Cadastrar pet \n3 - Registro de serviços \n4 - Relatorios \n5 - Sair ")
    print("-" * 40)

    while True:
        try:
            res = int(input("Digite o número da opção: "))
            print("-" * 40)
            break
        except:
            print("Isto não é um número")
            print("-" * 40)
            continue

    if res == 1:
        usuario = cadastro_completo()
        if usuario:
            print("-" * 40)
            print("Nome:", usuario["nome"])
            print("CPF:", usuario["cpf"])
            print("Email:", usuario["email"])
            print("Telefone:", usuario["telefone"])
            print("Endereço:", usuario["endereco"])
            print("-" * 40)
        else:
            continue

        try:
            cursor.execute("""INSERT INTO cadastro_u (nome, cpf, telefone, email, endereco) VALUES (?, ?, ?, ?, ?)""",
                           (usuario["nome"], usuario["cpf"], usuario["telefone"], usuario["email"], usuario["endereco"]))
            conexao.commit()
            print("Usuario cadastrado com sucesso")
        except erro_ban:
            print("Usuario ja cadastrado")
            print("-" * 40)
            continue

    elif res == 2:
        pet = cadastrar_pet()
        if pet:
            print("-" * 40)
            print("Nome do Pet:", pet["Pet"])
            print("Especie:", pet["Especie"])
            print("CPF do Dono:", pet["Cpf Dono"])
            print("-" * 40)
        else:
            continue

        try:
            cursor.execute("""INSERT INTO cadastro_p (nome_p, especie, cpf_u) VALUES (?, ?, ?)""",
                           (pet["Pet"], pet["Especie"], pet["Cpf Dono"]))
            conexao.commit()
            print("Pet cadastrado com sucesso!")
            print("-" * 40)
        except erro_ban:
            print("Pet ou dono já cadastrado")
            print("-" * 40)
            continue

    elif res == 3:
        reg_serv = menu_de_servicos_pet()
        
        
    elif res == 4:
        
        #  MENU DE RELATÓRIOS
     
        while True:
            print("\nMENU DE RELATÓRIOS")
            print("1 - Relatório completo")
            print("2 - Total de vendas")
            print("3 - Clientes")
            print("4 - Pets")
            print("5 - Pets por cliente")
            print("6 - Sair")

            opcao = input("Escolha: ")
            if opcao == "1":
                relatorio_completo()
            elif opcao == "2":
                total_vendas()
            elif opcao == "3":
                listar_clientes()
            elif opcao == "4":
                listar_pets()
            elif opcao == "5":
                pets_por_cliente()
            elif opcao == "6":
                print("Saindo do menu de relatórios...")
                break
            else:
                print("Opção inválida!")

    elif res == 5:
        print("Saindo....")
        print("-" * 40)
        break

    else:
        print("Isto não é uma opção")