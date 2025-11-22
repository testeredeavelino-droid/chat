import mysql.connector
host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"
class notificar_todos_usuarios():
    def criar_banco_de_dados(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        conexão = mysql.connector.connect(host=host,user=user,password=password)
        cursor = conexão.cursor()
        banco = f"""create database if not exists data_base_{nome_do_banco_de_dados}_notificar_all"""
        cursor.execute(banco)
        cursor.close()
        conexão.commit()
    def criar_tabela(MY_IP):
        nome_do_banco_de_dados = f"""data_base_{MY_IP}_notificar_all"""
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        tabela = """create table if not exists tabela(
        
        id int auto_increment primary key,
        nome varchar(45),
        telefone varchar(45),
        quantidade varchar(45)
        
        )"""
        cursor.execute(tabela)
        cursor.close()
        conexão.commit()
    def adicionar_dados(MY_IP):
        nome_do_banco_de_dados = f"""data_base_{MY_IP}_notificar_all"""
        nome = "user"
        telefone = "number"
        quantidade = 0
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        adicionar = f"""insert into tabela(nome,telefone,quantidade) values(%s,%s,%s) """
        cursor.execute(adicionar,(nome,telefone,quantidade))
        cursor.close()
        conexão.commit()
    def remover_dados(MY_IP):
        nome_do_banco_de_dados = f"""data_base_{MY_IP}_notificar_all"""
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        remover = F"""drop table tabela"""
        cursor.execute(remover)
        cursor.close()
        conexão.commit()

