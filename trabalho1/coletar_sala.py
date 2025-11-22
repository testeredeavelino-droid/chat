import mysql.connector

host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"
class coletar():
    def criar_banco_de_dados(MY_IP):
        # -----------------------------------------------------------------------------------------------
        banco_de_dados_de_seleção_das_sala_dos_meus_amigos = mysql.connector.connect(host=host,user=user,password=password)
        cursor_da_seleção = banco_de_dados_de_seleção_das_sala_dos_meus_amigos.cursor()
        criar_o_banco_de_dados = f"""create database if not exists SALAS_DO_USUARIO_{MY_IP}_DATA_BASE"""
        cursor_da_seleção.execute(criar_o_banco_de_dados)
        cursor_da_seleção.close()
        banco_de_dados_de_seleção_das_sala_dos_meus_amigos.commit()
        # --------------------------------------------------------------------------------------------------
    def criar_tabela(MY_IP):
        MY_IP = MY_IP
        nome__do_banco_de_dados = f"SALAS_DO_USUARIO_{MY_IP}_DATA_BASE"
        banco_de_dados_de_seleção_das_sala_dos_meus_amigos = mysql.connector.connect(host=host,user=user,password=password,database=nome__do_banco_de_dados)
        cursor_do_banco_de_dados = banco_de_dados_de_seleção_das_sala_dos_meus_amigos.cursor()
        tabela = """create table if not exists tabela(
        
        id int auto_increment primary key,
        telefone varchar(45),
        nossa_sala varchar(45),
        extra varchar(45)
        
        )"""
        cursor_do_banco_de_dados.execute(tabela)
        cursor_do_banco_de_dados.close()
        banco_de_dados_de_seleção_das_sala_dos_meus_amigos.commit()
        
    def adicionar_coleção(nome_do_banco_de_dados,MY_IP,nossa_sala,extra):
        MY_IP = MY_IP
        nossa_sala = nossa_sala
        extra = extra
        nome_do_banco_de_dados = nome_do_banco_de_dados
        banco = f"SALAS_DO_USUARIO_{MY_IP}_DATA_BASE"
        banco_de_dados_de_seleção_das_sala_dos_meus_amigos = mysql.connector.connect(host=host,user=user,password=password,database=banco)
        cursor_do_banco_de_dados = banco_de_dados_de_seleção_das_sala_dos_meus_amigos.cursor()   
        adicionar_uma_nova_sala_ao_banco_de_dados = """insert into tabela(telefone,nossa_sala,extra)values(%s,%s,%s)"""
        cursor_do_banco_de_dados.execute(adicionar_uma_nova_sala_ao_banco_de_dados,(MY_IP,nossa_sala,extra))
        cursor_do_banco_de_dados.close()
        banco_de_dados_de_seleção_das_sala_dos_meus_amigos.commit()
    # def actualizar_coleção(nome_do_dados_dados,posição,valor_posição)

        
    
