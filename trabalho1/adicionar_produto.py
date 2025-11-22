import mysql.connector
host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"
dados_produtos = "Produtos_usuarios"
class adicionar_novo_produto():
    def criar_banco_de_dados(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        conexão = mysql.connector.connect(host=host,user=user,password=password)
        cursor = conexão.cursor()
        banco = f"database_produto_{nome_do_banco_de_dados}_usuario_produto"
        criar = f"""create database if not exists {banco}"""
        cursor.execute(criar)
        cursor.close()
        conexão.commit()
    def dados_principal():

        conexão = mysql.connector.connect(host=host,user=user,password=password)
        cursor = conexão.cursor()
        criar_banco = f"""create database if not exists {dados_produtos}"""
        cursor.execute(criar_banco)
        cursor.close()
        conexão.commit()
    def tabela_principal():
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=dados_produtos)
        cursor = conexão.cursor()
        tabela = """create table if not exists tabela(
        
        id int not null auto_increment primary key,
        categoria_produto varchar(45),
        nome_produto varchar(45),
        valor_produto varchar(45),
        foto_produto varchar(200),
        comentario_produto varchar(200),
        afiliado varchar(45),
        telefone_produto varchar(45),
        IBAN varchar(45),
        imagem_usuario varchar(200)
        
        )"""
        cursor.execute(tabela)
        cursor.close()
        conexão.commit()


    def criar_tabela(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        banco = f"database_produto_{nome_do_banco_de_dados}_usuario_produto"
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=banco)
        cursor = conexão.cursor()
        tabela = """create table if not exists tabela(
        
        id int not null auto_increment primary key,
        categoria_produto varchar(45),
        nome_produto varchar(45),
        valor_produto varchar(45),
        foto_produto varchar(200),
        comentario_produto varchar(200),
        afiliado varchar(45),
        telefone_produto varchar(45),
        IBAN varchar(45),
        imagem_usuario varchar(200)
        
        )"""
        cursor.execute(tabela)
        cursor.close()
        conexão.commit()
        
    def adicionar_produto(nome_do_banco_de_dados,categoria_produto,nome_produto,valor_produto,foto_produto,descrição_produto,telefone_produto,IBAN,imagem_usuario):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        categoria_produto = categoria_produto
        nome_produto = nome_produto
        valor_produto = valor_produto
        foto_produto = foto_produto
        descrição_produto = descrição_produto
        telefone_produto = telefone_produto
        IBAN = IBAN
        imagem_usuario = imagem_usuario
        banco = f"database_produto_{nome_do_banco_de_dados}_usuario_produto"
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=banco)
        cursor = conexão.cursor()
        adicionar = """insert into tabela(
        categoria_produto,
        nome_produto,
        valor_produto,
        foto_produto,
        comentario_produto,
        telefone_produto,
        IBAN,
        imagem_usuario
        ) values(%s,%s,%s,%s,%s,%s,%s,%s)"""
        cursor.execute(adicionar,(categoria_produto,nome_produto,valor_produto,foto_produto,descrição_produto,telefone_produto,IBAN,imagem_usuario))
        cursor.close()
        conexão.commit()

    def adicionar_produto_principal(categoria_produto,nome_produto,valor_produto,foto_produto,descrição_produto,telefone_produto,IBAN,imagem_usuario):
        
        categoria_produto = categoria_produto
        nome_produto = nome_produto
        valor_produto = valor_produto
        foto_produto = foto_produto
        descrição_produto = descrição_produto
        telefone_produto = telefone_produto
        IBAN = IBAN
        imagem_usuario = imagem_usuario
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=dados_produtos)
        cursor = conexão.cursor()
        adicionar = """insert into tabela(
        categoria_produto,
        nome_produto,
        valor_produto,
        foto_produto,
        comentario_produto,
        telefone_produto,
        IBAN,
        imagem_usuario
        ) values(%s,%s,%s,%s,%s,%s,%s,%s)"""
        cursor.execute(adicionar,(categoria_produto,nome_produto,valor_produto,foto_produto,descrição_produto,telefone_produto,IBAN,imagem_usuario))
        cursor.close()
        conexão.commit()
    def actualizar_produto(nome_do_banco_de_dados,posição,novo_valor,identifidor):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        posição = posição
        novo_valor = novo_valor
        identifidor = identifidor
        actualizar = f"""update """



        