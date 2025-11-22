import mysql.connector
host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"

class nova_menssagem_rapida():
    def criar_banco_de_dados(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        banco = f"""create database if not exists nova_menssagem_{nome_do_banco_de_dados}_adionar"""
        conexão = mysql.connector.connect(host = host, user = user , password = password)
        cursor = conexão.cursor()
        cursor.execute(banco)
        cursor.close()
        conexão.commit()
    def criar_tabela(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        banco = f"nova_menssagem_{nome_do_banco_de_dados}_adionar"
        tabela = f"""create table if not exists tabela(
        
        id int not null auto_increment primary key,
        telefone varchar(45),
        menssagem varchar(100),
        estra varchar(2000)
        
        )"""
        conexão = mysql.connector.connect(host = host, user = user , password = password , database = banco)
        cursor = conexão.cursor()
        cursor.execute(tabela)
        cursor.close()
        conexão.commit()
    def adicionar(nome_do_banco_de_dados,menssagem,telefone):
        banco = f"nova_menssagem_{nome_do_banco_de_dados}_adionar"
        nome_do_banco_de_dados = nome_do_banco_de_dados
        menssagem = menssagem
        telefone = telefone
        adicionar = f"""insert into tabela(telefone,menssagem,estra) values(%s,%s,%s)"""
        conexão = mysql.connector.connect(host = host, user = user , password = password , database = banco)
        cursor = conexão.cursor()
        cursor.execute(adicionar,(telefone,menssagem,"0"))
        cursor.close()
        conexão.commit()
    def remover_menssagem_nova(nome_do_banco_de_dados,ID_menssagem):
        ID_menssagem = ID_menssagem
        nome_do_banco_de_dados = nome_do_banco_de_dados
        banco = f"nova_menssagem_{nome_do_banco_de_dados}_adionar"
        conexão = mysql.connector.connect(host = host , user = user , password = password , database = banco)
        cursor = conexão.cursor()
        remover = f"""delete from tabela where id = %s"""
        cursor.execute(remover,(ID_menssagem,))
        cursor.close()
        conexão.commit()





