import mysql.connector
host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"
banco = "dados_principal"
criar_banco = f"""create database if not exists {banco}"""

#criar o banco de dados
new_data_base = mysql.connector.connect(host=host,user=user,password=password)
cursor = new_data_base.cursor()
cursor.execute(criar_banco)
cursor.close()
new_data_base.commit()
# fim da criação do banco de dados



class aplicação():
    def criar_banco_de_dados():
        new_data_base = mysql.connector.connect(host=host,user=user,password=password)
        cursor = new_data_base.cursor()
        criar_banco = f"""create database if not exists {banco}"""
        cursor.execute(criar_banco)
        cursor.close()
        new_data_base.commit()
    def registro(nome,apelido,senha,confirmar_senha,telefone,IBAN):
        nome = nome
        apelido = apelido
        senha = senha
        confirmar_senha = confirmar_senha
        telefone = telefone
        IBAN = IBAN
        imagem = f"{nome[0]}{apelido[0]}"
        banco_de_dados_do_usuario = f"data_base_{telefone}_data_base"
        banco_de_dados = mysql.connector.connect(host=host,user=user,password=password,database=banco)
        cursor = banco_de_dados.cursor()
        cursor.execute("""create table if not exists tabela(
                       
                       id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
                       nome varchar(45),
                       apelido varchar(45),
                       senha varchar(45),
                       confirmar_senha varchar(45),
                       telefone varchar(45),
                       IBAN varchar(45),
                       imagem varchar(1000)
                       )""")

        cursor.execute("""insert into tabela(nome,apelido,senha,confirmar_senha,telefone,IBAN,imagem) values (%s,%s,%s,%s,%s,%s,%s)""",(nome,apelido,senha,confirmar_senha,telefone,IBAN,imagem))
        banco_de_dados.commit()
        banco_de_dados.close()
    def tabela():
        banco_de_dados = mysql.connector.connect(host=host,user=user,password=password,database=banco)
        cursor = banco_de_dados.cursor()
        # NO SEU CÓDIGO PYTHON (dentro da função que executa a criação da tabela):
        cursor.execute("""
            CREATE TABLE if not exists tabela (
                id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
                nome char(45),
                apelido char(45),
                senha char(45),
                confirmar_senha char(45),
                telefone char(45),
                IBAN char(45),
                imagem varchar(1000)
            )
        """)
        banco_de_dados.commit()
        banco_de_dados.close()
    def atualizar(telefone,linha,valor_linha):
        telefone = telefone
        linha = linha
        valor_linha = valor_linha
        banco_de_dados = mysql.connector.connect(host=host,user=user,password=password,database=banco)
        cursor_banco_de_dados = banco_de_dados.cursor()
        actualizar_dados = f"""update tabela set {linha} = %s where telefone = %s"""
        cursor_banco_de_dados.execute(actualizar_dados,(valor_linha,telefone))
        cursor_banco_de_dados.close()
        banco_de_dados.commit()












