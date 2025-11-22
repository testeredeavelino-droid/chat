import mysql.connector
from coletar_sala import coletar
from sala import nossa_sala as we_class
host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"


class aceitar():
    def criar_banco_de_dados(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        criar_banco_de_dados = f"""create database if not exists data_base_{nome_do_banco_de_dados}_amigo_data"""
        conexão = mysql.connector.connect(host=host,user=user,password=password)
        cursor = conexão.cursor()
        cursor.execute(criar_banco_de_dados)
        cursor.close()
        conexão.commit()
    def criar_tabela(nome_do_banco_de_dados):
        nome_do_banco_de_dados = f"data_base_{nome_do_banco_de_dados}_amigo_data"
        criar_tabela = """create table if not exists tabela(
        
        id int not null auto_increment primary key,
        nome varchar(45),
        imagem varchar(1000),
        telefone varchar(45),
        nossa_sala varchar(100),
        categoria varchar(45),
        notificar varchar(45),
        recente varchar(45),
        data varchar(45)
        
        )"""
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        cursor.execute(criar_tabela)
        cursor.close()
        conexão.commit()
    def Adicionar_dados_a_tabela(nome_do_banco_de_dados,nome_amigo,telefone_amigo,imagem_amigo,categoria):
        
        MY_IP = nome_do_banco_de_dados
        they_IP = telefone_amigo
        nome_amigo = nome_amigo
        telefone_amigo = telefone_amigo
        imagem_amigo = imagem_amigo
        categoria = categoria
        notificar = 0
        nossa_sala = f"WE_IP_{MY_IP}_{they_IP}_data_base"
        nome_do_banco_de_dados = f"data_base_{nome_do_banco_de_dados}_amigo_data"
        inserir_dados = """insert into tabela(nome,imagem,telefone,nossa_sala,categoria,notificar) values(%s,%s,%s,%s,%s,%s)"""
        conxeão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conxeão.cursor()
        cursor.execute(inserir_dados,(nome_amigo,imagem_amigo,telefone_amigo,nossa_sala,categoria,notificar))
        cursor.close()
        conxeão.commit()
        # -----------------------------------------------------------------------------------------------
        banco = f"SALAS_DO_USUARIO_{MY_IP}_DATA_BASE"
        coletar.adicionar_coleção(banco,MY_IP,nossa_sala,MY_IP)

        # --------------------------------------------------------------------------------------------------


    def Adicionar_dados_a_tabela_ele(nome_do_banco_de_dados,nome_amigo,telefone_amigo,imagem_amigo,categoria):
        
        MY_IP = nome_do_banco_de_dados
        they_IP = telefone_amigo
        nome_amigo = nome_amigo
        telefone_amigo = telefone_amigo
        imagem_amigo = imagem_amigo
        categoria = categoria
        notificar = 0
        nossa_sala = f"WE_IP_{they_IP}_{MY_IP}_data_base"
        nome_do_banco_de_dados = f"data_base_{nome_do_banco_de_dados}_amigo_data"
        inserir_dados = """insert into tabela(nome,imagem,telefone,nossa_sala,categoria,notificar) values(%s,%s,%s,%s,%s,%s)"""
        conxeão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conxeão.cursor()
        cursor.execute(inserir_dados,(nome_amigo,imagem_amigo,telefone_amigo,nossa_sala,categoria,notificar))
        cursor.close()
        conxeão.commit()
        # -----------------------------------------------------------------------------------------------
        banco = f"SALAS_DO_USUARIO_{they_IP}_DATA_BASE"
        coletar.adicionar_coleção(banco,they_IP,nossa_sala,they_IP)
        # --------------------------------------------------------------------------------------------------

    def actualizar(nome_do_banco_de_dados_amigo,coluna,imagem , telefone):
        nome_do_banco_de_dados_amigo = nome_do_banco_de_dados_amigo
        coluna = coluna
        imagem = imagem
        telefone= telefone
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_amigo)
        cursor = conexão.cursor()
        listar_dados = """select * from tabela"""
        cursor.execute(listar_dados)
        obter = cursor.fetchall()

        actualizar_coluna = f"""update tabela set imagem = %s where telefone = %s"""
        cursor.execute(actualizar_coluna,(imagem,telefone))
        print("dados actualizados")
        cursor.close()
        conexão.commit()
    def listar_usuarios(nome_do_banco_de_dados):
        nome_do_banco_de_dados_ = f"data_base_{nome_do_banco_de_dados}_amigo_data"
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_)
        cursor = conexão.cursor()
        lista = """select * from tabela"""
        cursor.execute(lista)
        obter = cursor.fetchall()
        for L in obter:
            print("_._"*50)
            print(L)
            print("_._"*50)
        cursor.close()
        conexão.commit()
    def actualizar_notificação(nome_do_banco_de_dados,valor,identificador):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        valor = valor
        identificador = identificador
        print("este é o IDENTIFICADOR AVELINO",identificador)
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        listar_os_dados = f"""select notificar from tabela where telefone = {identificador}"""
        cursor.execute(listar_os_dados)
        obter = cursor.fetchall()
        for x in obter:
            numero_atual = x[0]
        novo_numero = int(numero_atual) + valor
        print(f"este é o valor da variavel valor:{valor+novo_numero}")
        cursor.close()
        conexão.commit()
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        print(f"este é o novo valor claudio avelino que foi actualizado:{novo_numero}")
        actualizar = """update tabela set notificar = %s where telefone = %s"""
        cursor.execute(actualizar,(novo_numero,identificador))
        listar = """select * from tabela"""
        cursor.execute(listar)
        obter_lista = cursor.fetchall()
        for t in obter_lista:
            print("."*30)
            print(t)
            print("."*30)
        cursor.close()
        conexão.commit()

    def zerar_actualização_da_notificação(nome_do_banco_de_dados,telefone_amigo_chat):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        telefone_amigo_chat = telefone_amigo_chat
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        zerar = """update tabela set notificar = %s where telefone = %s"""
        cursor.execute(zerar,(0,telefone_amigo_chat))
        cursor.close()
        conexão.commit()
    def actulaizar_mensagem_recente(nome_do_banco_de_dados,menssagem,data,ID_USUARIO_CHAT):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        menssagem = menssagem
        data  = data 
        ID_USUARIO_CHAT = ID_USUARIO_CHAT
        print(nome_do_banco_de_dados)
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        actualizar = """update tabela set recente = %s , data = %s where id = %s"""
        cursor.execute(actualizar,(menssagem,str(data),ID_USUARIO_CHAT))
        cursor.close()
        conexão.commit()







        


