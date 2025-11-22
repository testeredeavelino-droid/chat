import mysql.connector

host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"

class nossa_sala():
    def criar_banco_de_dados(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        conexão = mysql.connector.connect(host=host,user=user,password=password)
        cursor = conexão.cursor()
        banco = f"""create database if not exists {nome_do_banco_de_dados}"""
        cursor.execute(banco)
        cursor.close()
        conexão.commit()
    def criar_tabela(nome_do_banco_de_dados):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        tabela = """create table if not exists tabela(
        
        id int auto_increment primary key,
        telefone varchar(45),
        mensagem varchar(2000),
        user_mim varchar(1000),
        data_mensage varchar(45),
        tipo varchar(45),
        menssagem_extra varchar(2000)


        )"""
        cursor.execute(tabela)
        cursor.close()
        conexão.commit()
    def adicionar_dados_a_tabela(
        nome_do_banco_de_dados,
        telefone,
        mensagem,
        user_mim,
        data_mensage,
        tipo,
        estra
        ):
        # --------------------------------------------------
        nome_do_banco_de_dados = nome_do_banco_de_dados
        telefone = telefone
        mensagem = mensagem
        user_mim = user_mim
        data_mensage = data_mensage
        tipo = tipo
        estra = estra
        # ---------------------------------------------------
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        inserir = """insert into tabela
        (
        telefone,
        mensagem,
        user_mim,
        data_mensage,
        tipo,
        menssagem_extra
        )
        values(%s,%s,%s,%s,%s,%s)
        """
        cursor.execute(inserir,(telefone,mensagem,user_mim,data_mensage,tipo,estra))
        cursor.close()
        conexão.commit()
    def actualizar_menssagem(nome_do_banco_de_dados,posição , novo_valor):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        posição = posição
        novo_valor = novo_valor
        # ----------------------------------------------------------------------------------------------------------------
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        verificar = """select count(*) from tabela"""
        cursor.execute(verificar)
        obter_V = cursor.fetchall()
        
        for t in obter_V:
            if t[0] > 0:

                selecionar = """select * from tabela"""
                cursor.execute(selecionar)
                obter_seleção = cursor.fetchall()
                
                for x in obter_seleção:
                    ultimo = x
                cursor.close()
                conexão.commit()
                # ------------------------------------------------------------------------------------------------------------------
                conexão_lista = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
                cursor_lista = conexão_lista.cursor()
                actualizar = f"""update tabela set {posição} = %s where id = %s"""
                cursor_lista.execute(actualizar,(novo_valor,ultimo[0]))
                cursor_lista.close()
                conexão_lista.commit()
            else:
                print(f"este é o valor de T:{t}")
                cursor.close()
                conexão.commit()
    def Editar_Menssagem(nome_do_banco_de_dados,ID_MENSSAGEM_IP_ID,nova_venssagem):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        ID_MENSSAGEM_IP_ID = ID_MENSSAGEM_IP_ID
        nova_venssagem = nova_venssagem
        conxeão = mysql.connector.connect(host = host , user = user , password = password , database = nome_do_banco_de_dados)
        cursor = conxeão.cursor()
        Editar = f"""update tabela set mensagem = %s where id = %s"""
        cursor.execute(Editar,(nova_venssagem,int(ID_MENSSAGEM_IP_ID)))
        cursor.close()
        conxeão.commit()
    def Eliminar_menssagem(nome_do_banco_de_dados,ID):
        nome_do_banco_de_dados = nome_do_banco_de_dados
        ID = ID
        conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
        cursor = conexão.cursor()
        Eliminar = """delete from tabela where id = %s"""
        cursor.execute(Eliminar,(ID,))
        cursor.close()
        conexão.commit()
        


        
        # ---------------------------------------------------------------------------------------------------------------------
    # def primeira_conexão(nome_do_banco_de_dados,my_nome,he_nome,my_telefone,he_telefone,my_imagem,he_imagem):

    # def listar_dados_da_sala(nome_do_banco_de_dados):
    #     nome_do_banco_de_dados = nome_do_banco_de_dados
    #     conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
    #     cursor = conexão.cursor()
    #     listar = ""

        
        