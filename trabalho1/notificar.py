import mysql.connector
host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"
class notificação():
    def criar_banco_de_dados(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        criar = f"""create database if not exists {nome_do_banco_de_dados}"""
        banco = mysql.connector.connect(host=host,user=user,password=password)
        cursor = banco.cursor()
        cursor.execute(criar)
        cursor.close()
        banco.commit()
    def criar_tabela(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        banco = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = banco.cursor()
        tabela = """create table if not exists tabela(
        
        id int auto_increment primary key,
        telefone varchar(45),
        nome varchar(45),
        quantidade varchar(45)

        )"""
        cursor.execute(tabela)
        cursor.close()
        banco.commit()
    def adicionar_dados_a_tabela(nome_do_banco_de_dados,nome,telefone,quantidade):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        nome = nome
        telefone = telefone
        quantidade = quantidade
        nova_quantidade = int(quantidade) + 1
        banco = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = banco.cursor()
        inserir = """insert into tabela(telefone,nome,quantidade) values(%s,%s,%s)"""
        cursor.execute(inserir,(telefone,nome,nova_quantidade))
        cursor.close()
        banco.commit()
    def remover_dados(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        banco = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = banco.cursor()
        remover = f"""drop table tabela"""
        cursor.execute(remover)
        cursor.close()
        banco.commit()
    



        



