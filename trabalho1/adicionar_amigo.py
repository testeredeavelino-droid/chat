import mysql.connector
host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"

class adicionar():
    def banco_de_dados(nome_do_banco_de_dados):
        conexão = mysql.connector.connect(host=host,user=user,password=password)
        cursor_do_banco_de_dados = conexão.cursor()
        nome_do_banco_de_dados = nome_do_banco_de_dados
        criar_banco_de_dados = f"""create database if not exists {nome_do_banco_de_dados}"""
        cursor_do_banco_de_dados.execute(criar_banco_de_dados)
        cursor_do_banco_de_dados.close()
        conexão.commit()
    def criar_tabela(nome_do_banco_de_dados):
        nome_do_banco_de_dados=nome_do_banco_de_dados
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        criar_tabela = """create table if not exists tabela (
        
        id int not null auto_increment primary key,
        nome varchar(45),
        telefone varchar(45),
        imagem varchar(1000),
        categoria varchar(45)
        
        )"""
        cursor.execute(criar_tabela)
        cursor.close()
        conexão.commit()
    def adicionar_dados_a_tabela(nome_do_banco_de_dados , nome,telefone,imagem,categoria):
        nome = nome
        telefone = telefone
        imagem = imagem
        nome_do_banco_de_dados = nome_do_banco_de_dados
        categoria = categoria
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor_do_banco_de_dados = conexão.cursor()
        inserir_dados = """insert into tabela (nome,telefone,imagem,categoria) values (%s,%s,%s,%s)"""
        cursor_do_banco_de_dados.execute(inserir_dados,(nome,telefone,imagem,categoria))
        cursor_do_banco_de_dados.close()
        conexão.commit()
    def listar_dados_da_tabela(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        listar = """select * from tabela"""
        cursor.execute(listar)
        obter = cursor.fetchall()
        for x in obter:
            print("-_"*100)
            print(x)
            print("-_"*100)
        print("entã prontos.")
        cursor.close()
        conexão.commit()