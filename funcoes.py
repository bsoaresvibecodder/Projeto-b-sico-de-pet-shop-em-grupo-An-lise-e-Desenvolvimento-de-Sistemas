import re
import sqlite3

# conexão com banco
conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()

# criando tabela de usuários
cursor.execute("""
CREATE TABLE IF NOT EXISTS cadastro_u (
    nome TEXT NOT NULL,
    cpf TEXT NOT NULL UNIQUE PRIMARY KEY,
    telefone TEXT NOT NULL,
    email TEXT NOT NULL,
    endereco TEXT NOT NULL
)
""")

# criando tabela de pets
cursor.execute("""
CREATE TABLE IF NOT EXISTS cadastro_p(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome_p TEXT NOT NULL,
    especie TEXT NOT NULL,
    cpf_u TEXT NOT NULL,
    FOREIGN KEY (cpf_u) REFERENCES cadastro_u(cpf)
)
""")
#criando tabela de vendas
cursor.execute("""
    CREATE TABLE IF NOT EXISTS vendas(
    id_vendas INTEGER PRIMARY KEY AUTOINCREMENT,
    pet_id INTEGER NOT NULL,
    nome_pet TEXT NOT NULL,
    servicos TEXT NOT NULL,
    precos REAL NOT NULL,
    FOREIGN KEY (pet_id) REFERENCES cadastro_p(id)
)
""")


#corrigir a validacao do nome by:sam
def cadastrar_usuario():
    tentativa = 0 
    while tentativa < 3:
        tentativa += 1
        nome = input("Digite o nome completo: ")
        
        if nome.replace(" ","").isalpha():
         return nome
        else:
            print(f"Tentativa {tentativa + 0} de 3")
            print("Isso não e um nome, tente novamente.")
            print("-" * 40)
            if tentativa == 3:
                print("Numero de Tentativas exedido tente mais tarde!")
                print("-" * 40)
                return None
            

# validar CPF
def validar_cpf(cpf):
    cpf = re.sub(r'\D', '', cpf)
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False

    def calc_digito(digitos):
        soma = sum(int(digitos[i]) * (len(digitos) + 1 - i) for i in range(len(digitos)))
        resto = (soma * 10) % 11
        return 0 if resto == 10 else resto

    if int(cpf[9]) != calc_digito(cpf[:9]):
        return False
    if int(cpf[10]) != calc_digito(cpf[:10]):
        return False
    return True

# validar email
def validar_email():
    while True:
        email = input("Digite seu email: ")
        if "@" in email and "." in email:
            print("Email válido!")
            return email
        else:
            print("Email inválido! Digite novamente.")

# validar telefone com 3 tentativas
def validar_telefone():
    tentativas = 0
    while tentativas < 3:
        telefone = input("Digite seu número de telefone (apenas números): ")
        telefone = re.sub(r'\D', '', telefone)

        if len(telefone) == 11:
            telefone_formatado = f"({telefone[:2]}) {telefone[2:7]}-{telefone[7:]}"
            print("Telefone:", telefone_formatado)
            return telefone_formatado
        else:
            tentativas += 1
            print("Telefone inválido!")
            if tentativas == 3:
                print("Erro ao cadastrar usuário. Telefone inválido.")
                return None

# cadastrar endereço com 3 tentativas no número
def cadastrar_endereco():
    print("-" * 40)
    print("Agora vamos cadastrar o endereço")
    print("-" * 40)
    rua = input("Digite o nome da rua(Sem o número): ")
    tentativas = 0
    while tentativas < 3:
        numero = input("Digite o número da residência: ")
        if numero.isdigit():
            break
        else:
            tentativas += 1
            print("Erro: o número da residência deve conter apenas números.")
            if tentativas == 3:
                print("Erro ao cadastrar usuário. Número da residência inválido.")
                print("-" * 40)
                return None

    bairro = input("Digite o bairro: ")
    cidade = input("Digite a cidade: ")
    estado = input("Digite o estado: ")

    enderecocompleto = f"{rua}, {numero}, {bairro}, {cidade} - {estado}"
    print("\nEndereço completo cadastrado:")
    print("-" * 40)
    print(enderecocompleto)
    return enderecocompleto

# cadastro completo
def cadastro_completo():
    nome = cadastrar_usuario()
    if nome is None:
        return None
    
    #corrigindo erro do nome by: sam

    # validar CPF com 3 tentativas
    tentativa = 0
    while tentativa < 3:
        tentativa += 1
        cpf = input("Digite seu CPF (apenas números): ")
        if validar_cpf(cpf):
            print("CPF válido!")
            print("-" * 40)
            break
        else:
            print("CPF inválido! Digite novamente.")
            if tentativa == 3:
                print("Número de tentativas excedido. Encerrando cadastro.")
                print("-" * 40)
                return None

    email = validar_email()
    telefone = validar_telefone()
    if telefone is None:
        return None

    endereco = cadastrar_endereco()
    if endereco is None:
        return None

    usuario_comp = {
        "nome": nome,
        "cpf": cpf,
        "email": email,
        "telefone": telefone,
        "endereco": endereco
    }

    usuario = (usuario_comp)

    return usuario

def cadastrar_pet():
    tentativas = 0
    while tentativas < 3:
        tentativas += 1
        nome_pet = input("Nome do pet: ")

        if nome_pet.replace(" ", "").isalpha():
            print("-" * 40)
            print("Registrando...")
            print("-" * 40)
            break
        else:
            print(f"Tentativa {tentativas + 0 } de 3")
            print ("tente novamente!")
            print("-" * 40)
            if tentativas == 3:
                print("Numero de Tentativas excedido tente mais Tarde!")
                print("-" * 40)
                return None
    
    while tentativas < 3:
        tentativas += 1
        tipo_de_pet = input("Tipo de pet (ex: Cachorro, Gato): ")

        if tipo_de_pet.replace(" ", "").isalpha():
            print("-" * 40)
            print("Registrando...")
            print("-" * 40)
            break
        else:
            print(f"Tentativa {tentativas + 0 } de 3")
            print ("tente novamente!")
            print("-" * 40)
            if tentativas == 3:
                print("Numero de Tentativas excedido tente mais Tarde!")
                print("-" * 40)
                return None

   
    # validar CPF com 3 tentativas
    #copiei esse seu codigo para dar bom aqui
    tentativa = 0
    while tentativa < 3:
        tentativa += 1
        cpf = input("Digite seu CPF (apenas números): ")
        if validar_cpf(cpf):
            print("CPF válido!")
            print("-" * 40)
            break
        else:
            print("CPF inválido! Digite novamente.")
            print(f"tentativa {tentativa + 0} de 3")
            print("-" * 40) 
            if tentativa == 3:
                print("Número de tentativas excedido. Encerrando cadastro.")
                print("-" * 40)
                return None
    

    pet_cadastro = {"Pet": nome_pet,
           "Especie": tipo_de_pet,
           "Cpf Dono":  cpf
           }
    
    pet = (pet_cadastro)

    return pet

# ===============================
# RELATÓRIO COMPLETO (3 TABELAS)
# ===============================
def relatorio_completo():
    print("\nRELATÓRIO COMPLETO")
    print("-" * 50)

    query = """
    SELECT 
        u.nome,
        u.cpf,
        p.nome_p,
        p.especie,
        v.servicos,
        v.precos
    FROM cadastro_u u
    LEFT JOIN cadastro_p p ON u.cpf = p.cpf_u
    LEFT JOIN vendas v ON p.id = v.pet_id
    """

    cursor.execute(query)
    dados = cursor.fetchall()

    for linha in dados:
        print(f"Cliente: {linha[0]}")
        print(f"CPF: {linha[1]}")
        print(f"Pet: {linha[2]}")
        print(f"Espécie: {linha[3]}")
        print(f"Serviço: {linha[4]}")
        print(f"Preço: {linha[5]}")
        print("-" * 50)


# ===============================
# TOTAL DE VENDAS
# ===============================
def total_vendas():
    print("\nTOTAL DE VENDAS")
    print("-" * 40)

    query = "SELECT SUM(precos) FROM vendas"
    cursor.execute(query)

    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    print(f"Total vendido: R$ {total:.2f}")
    print("-" * 40)


# ===============================
# LISTAR CLIENTES
# ===============================
def listar_clientes():
    print("\nCLIENTES CADASTRADOS")
    print("-" * 40)

    query = "SELECT nome, cpf FROM cadastro_u"
    cursor.execute(query)

    dados = cursor.fetchall()

    for c in dados:
        print(f"Nome: {c[0]} | CPF: {c[1]}")


# ===============================
# LISTAR PETS
# ===============================
def listar_pets():
    print("\nPETS CADASTRADOS")
    print("-" * 40)

    query = "SELECT nome_p, especie, cpf_u FROM cadastro_p"
    cursor.execute(query)

    dados = cursor.fetchall()

    for p in dados:
        print(f"Pet: {p[0]} | Espécie: {p[1]} | Dono CPF: {p[2]}")


# ===============================
# PETS VINCULADOS A CLIENTES
# ===============================
def pets_por_cliente():
    print("\nPETS POR CLIENTE")
    print("-" * 40)

    query = """
    SELECT u.nome, p.nome_p
    FROM cadastro_u u
    JOIN cadastro_p p ON u.cpf = p.cpf_u
    """

    cursor.execute(query)
    dados = cursor.fetchall()

    for d in dados:
     print(f"Cliente: {d[0]} | Pet: {d[1]}")
      
def menu_de_servicos_pet():
      while True:  
        # listar pets disponíveis
        cursor.execute("SELECT id, nome_p, cpf_u FROM cadastro_p")
        pets = cursor.fetchall()

        if not pets:
            print("Nenhum pet cadastrado!")
            return

        print("\n===== MENU DE PETS =====")
        print("Escolha o pet ou digite 0 para sair:")

        for p in pets:
            print(f"{p[0]} - {p[1]} (CPF dono: {p[2]})")

        try:
            pet_id = int(input("Digite o ID do pet: "))
        except:
            print("Entrada inválida!")
            continue

        # SAIR DO SISTEMA
        if pet_id == 0:
            print("Encerrando sistema...")
            break

        cursor.execute("SELECT nome_p FROM cadastro_p WHERE id = ?", (pet_id,))
        resultado = cursor.fetchone()
        if not resultado:
            print("Pet não encontrado!")
            continue

        nome_pet = resultado[0]

        servicos_disponiveis = {
            1: {'nome': 'Banho', 'preco': 80},
            2: {'nome': 'Tosa', 'preco': 100},
            3: {'nome': 'Consulta', 'preco': 120},
            4: {'nome': 'Hospedagem', 'preco': 150}
        }

        vendas = []

        print(f"\n===== MENU DE SERVIÇOS PARA {nome_pet} =====")

        while True:
            print("\nEscolha um serviço (ou 0 para finalizar):")
            for num, dados in servicos_disponiveis.items():
                print(f"{num} - {dados['nome']} (R${dados['preco']})")
            print("0 - Finalizar atendimento")

            try:
                escolha = int(input("Digite o número do serviço: "))
            except:
                print("Entrada inválida!")
                continue

            if escolha == 0:
                break

            if escolha in servicos_disponiveis:
                vendas.append(escolha)
                print("Serviço adicionado!")
            else:
                print("Opção inválida!")

        if not vendas:
            print("Nenhum serviço selecionado.")
            continue

        # relatório final
        print(f"\n===== RELATÓRIO FINAL DE {nome_pet} =====")
        total = 0
        nomes_servicos = []

        for venda in vendas:
            nome = servicos_disponiveis[venda]['nome']
            preco = servicos_disponiveis[venda]['preco']
            print(f"{nome} - R${preco}")
            total += preco
            nomes_servicos.append(nome)

        print(f"\nQuantidade de serviços: {len(vendas)}")
        print(f"TOTAL GASTO: R${total}")

        # salvar no banco
        servicos_str = ", ".join(nomes_servicos)
        cursor.execute("""
            INSERT INTO vendas (pet_id, nome_pet, servicos, precos)
            VALUES (?, ?, ?, ?)
        """, (pet_id, nome_pet, servicos_str, total))
        conexao.commit()

        print("\nAtendimento finalizado! Voltando ao menu...\n")

def menu_servicos_pet():
    # listar pets disponíveis
    cursor.execute("SELECT id, nome_p, cpf_u FROM cadastro_p")
    pets = cursor.fetchall()

    if not pets:
        print("Nenhum pet cadastrado!")
        return

    print("Escolha o pet:")
    for p in pets:
        print(f"{p[0]} - {p[1]} (CPF dono: {p[2]})")

    try:
        pet_id = int(input("Digite o ID do pet: "))
    except:
        print("Entrada inválida!")
        return

    cursor.execute("SELECT nome_p FROM cadastro_p WHERE id = ?", (pet_id,))
    resultado = cursor.fetchone()
    if not resultado:
        print("Pet não encontrado!")
        return

    nome_pet = resultado[0]

    servicos_disponiveis = {
        1: {'nome': 'Banho', 'preco': 80},
        2: {'nome': 'Tosa', 'preco': 100},
        3: {'nome': 'Consulta', 'preco': 120},
        4: {'nome': 'Hospedagem', 'preco': 150}
    }

    vendas = []

    print(f"\n===== SERVIÇOS PARA {nome_pet} =====")

    while True:
        print("\nEscolha um serviço:")
        for num, dados in servicos_disponiveis.items():
            print(f"{num} - {dados['nome']} (R${dados['preco']})")
            print("5 - Sair")

        try:
            escolha = int(input("Digite o número do serviço: "))
        except:
            print("Entrada inválida!")
            continue
        if escolha == 5:
            print("saindo...")
            print("-" * 40)
            break

        if escolha in servicos_disponiveis:
                vendas.append(escolha)
                print("Serviço adicionado!")
        else:
            print("Opção inválida!")

    # relatório final
    print(f"\n===== RELATÓRIO FINAL DE {nome_pet} =====")
    total = 0
    nomes_servicos = []

    for venda in vendas:
        nome = servicos_disponiveis[venda]['nome']
        preco = servicos_disponiveis[venda]['preco']
        print(f"{nome} - R${preco}")
        total += preco
        nomes_servicos.append(nome)

    print(f"\nTOTAL GASTO: R${total}")

    # salvar no banco
    servicos_str = ", ".join(nomes_servicos)
    cursor.execute("""
        INSERT INTO vendas (pet_id, nome_pet, servicos, precos)
        VALUES (?, ?, ?, ?)
    """, (pet_id, nome_pet, servicos_str, total))
    conexao.commit()