from flask import Flask , render_template , redirect , request , jsonify , json
from werkzeug.security import generate_password_hash, check_password_hash
from flask_socketio import SocketIO , emit , join_room , leave_room
from registro_usuario import aplicação
from adicionar_amigo import adicionar
from aceitar_usuario import aceitar
from notificar import notificação
from livereload import Server
from notificar_user import notificar_todos_usuarios
from sala import nossa_sala
from coletar_sala import coletar
from mensagem_rapida import nova_menssagem_rapida
from adicionar_produto import adicionar_novo_produto
import datetime
import random
import mysql.connector
import os
# dicionarios
lista_usuario = {}
user_online   = {}
sala_que_o_usuario_entrou = {}
# fim dicionarios

# dados do banco de dados
host = "127.0.0.1"
user = "root"
password = "Imogeeee422517"
banco = "dados_principal".strip()
criar_banco = f"""create database if not exists {banco}"""
# ffim dos dados do banco de dados

# inicio da criação do banco de dados
banco_de_dados = mysql.connector.connect(host=host,user=user,password=password)
cursor = banco_de_dados.cursor()
cursor.execute(criar_banco)
cursor.close()
banco_de_dados.commit()

# n = "data_base_911111111_data_base"
# banco_de_dados5 = mysql.connector.connect(host=host,user=user,password=password,database=n)
# cursor5 = banco_de_dados5.cursor()
# e = """DROP database data_base_911111111_data_base"""
# cursor5.execute(e)
# cursor5.close()
# banco_de_dados5.commit()



app = Flask(__name__)
io = SocketIO(app, cors_allowed_origins="*")
@app.context_processor
def utility_processor():
    return dict(zip=zip)

@app.route("/")
def home():
    return redirect("home")

@app.route("/home")
def inicio():
    return render_template("formulario.html")

@app.route("/chat")
def chat():
    return render_template("chat.html")
@io.on("new_user")
def new_user():
    IP = random.randrange(10000000,99999999)
    join_room(IP)
    emit("IP_TEMPORARIO" , {"IP_USUARIO_TEMPORARIO":IP}) 

@io.on("registro_usuario")
def registro_usuario(data):
    nome = data.get("nome")
    apelido = data.get("apelido")
    senha = data.get("senha")
    confirmar_senha = data.get("confirmar_senha")
    telefone = data.get("telefone")
    IBAN = data.get("IBAN")
    IP_TEMPORARIO = data.get("IP_TEMPORARIO") 
    aplicação.criar_banco_de_dados()
    aplicação.tabela()
    banco_verificar_usuario = mysql.connector.connect(host=host,user=user,password=password,database=banco)
    cursor_verificar_usuario = banco_verificar_usuario.cursor()
    selecionar_dados_da_tabela = """select * from tabela order by id asc;"""
    cursor_verificar_usuario.execute(selecionar_dados_da_tabela)
    obter = cursor_verificar_usuario.fetchall()
    condição = "nada mesmo"
    verificar_tabela = """select count(*) from tabela"""
    cursor_verificar_usuario.execute(verificar_tabela)
    v = cursor_verificar_usuario.fetchall()
    for t in v:
        
        if t[0] == 0:
            

            if len(telefone) == 9:
                if telefone[0] == "9":
                    if nome !="":
                        if apelido != "":
                            if len(senha) > 5:
                                if senha == confirmar_senha:
                                    if IBAN != "":    
                                        
                                        aplicação.registro(nome,apelido,senha,confirmar_senha,telefone,IBAN)
                                        inicial = f"{nome[0]}{apelido[0]}" 
                                        nome_completo = f"{nome} {apelido}"
                                        emit("texto_registro",{"texto":"Usuario registrado com sucesso.","nome":nome_completo,"inicial":inicial,"telefone":telefone}, broadcast=True)
                                        

                                    else:
                                        emit("texto_registro",{"texto":"indereço de IBAN invalido."}, room=IP_TEMPORARIO) 
                                else:
                                    emit("texto_registro",{"texto":"as senhas não coicidem."}, room=IP_TEMPORARIO)
                            else:
                                emit("texto_registro",{"texto":"a sua senha tem que ter no minimo 6 digito."}, room=IP_TEMPORARIO)
                        else:   
                            emit("texto_registro",{"texto":"o campo de apelido é obrigatorio."}, room=IP_TEMPORARIO)
                    else:
                        emit("texto_registro",{"texto":"o campo de nome é obrigatorio."}, room=IP_TEMPORARIO)
                else:
                    emit("texto_registro",{"texto":"o seu numero não foi inicializado com o numero [9]"}, room=IP_TEMPORARIO)
            else:
                emit("texto_registro",{"texto":"o seu terminal tem que ter 9 digitos"}, room=IP_TEMPORARIO)

    for verificar in obter:
       
        if verificar[5] == telefone:
            condição = "True"
            # print("este usuario já esta registrado!")
            emit("texto_registro",{"texto":"este usaurio já esta registrado."}, room=IP_TEMPORARIO)
        else:
            condição = "False"
            # print("este resultado é falso")
    
                                
    if condição == "False":
        if len(telefone) == 9:
            if telefone[0] == "9":
                if nome !="":
                    if apelido != "":
                        if len(senha) > 5:
                            if senha == confirmar_senha:
                                if IBAN != "":   
                                    inicial = f"{nome[0]}{apelido[0]}" 
                                    nome_completo = f"{nome} {apelido}"
                                    
                                    aplicação.registro(nome,apelido,senha,confirmar_senha,telefone,IBAN)
                                    emit("texto_registro",{"texto":"Usuario registrado com sucesso.","nome":nome_completo,"inicial":inicial,"telefone":telefone}, broadcast=True)
                                    # print(telefone)
                                    # print(condição)
                                    # print(type(telefone))
                                else:
                                    emit("texto_registro",{"texto":"indereço de email invalido."}, room=IP_TEMPORARIO) 
                            else:
                                emit("texto_registro",{"texto":"as senhas não coicidem."}, room=IP_TEMPORARIO)
                        else:
                            emit("texto_registro",{"texto":"a sua senha tem que ter no minimo 6 digito."}, room=IP_TEMPORARIO)
                    else:   
                        emit("texto_registro",{"texto":"o campo de apelido é obrigatorio."}, room=IP_TEMPORARIO)
                else:
                    emit("texto_registro",{"texto":"o campo de nome é obrigatorio."}, room=IP_TEMPORARIO)
            else:
                emit("texto_registro",{"texto":"o seu numero não foi inicializado com o numero [9]"}, room=IP_TEMPORARIO)
        else:
            emit("texto_registro",{"texto":"o seu terminal tem que ter 9 digitos"}, room=IP_TEMPORARIO)

    cursor_verificar_usuario.close()
    banco_verificar_usuario.commit()



    data_base = mysql.connector.connect(host=host,user=user,password=password,database=banco)
    cursor = data_base.cursor()    
    lista = cursor.execute("""select * from tabela""")
    obter = cursor.fetchall()
    for x in obter:
        # print("-"*100)
        # print(x)
        # print("-"*100)
        o = x
    name_data_base = cursor.execute("select database()")
    resultado = cursor.fetchone()
    nome_actual = resultado[0]
   
    data_base.commit()
    cursor.close()
    


@io.on("logar")
def logar(data):
    condição = "nada"
    telefone = data.get("telefone")
    senha = data.get("senha")
    conexão = mysql.connector.connect(host=host,user=user,password=password,database=banco)
    cursor = conexão.cursor()
    cursor.execute("""select * from tabela""")
    obter = cursor.fetchall()
    # print(obter)
    for x in obter:
        if x[5] == telefone and x[3] == senha:
            condição = "True"
            emit("resultado",{"texto":condição , "telefone":telefone , "senha":senha})
        else:
            condição = "False"
            emit("resultado",{"texto":condição})
   

    cursor.close()
    conexão.commit()


@app.route("/usuario_logado",methods=["post"])
def usuario_logado():
    telefone_usuario = request.form.get("telefone_usuario").strip()
    nome_do_banco_de_dados = f"data_base_{telefone_usuario}_data_base"
    conexão = mysql.connector.connect(host=host,user=user,password=password,database=banco)
    cursor = conexão.cursor()
    seleciona = """select * from tabela"""
    cursor.execute(seleciona)
    obter = cursor.fetchall()
    lista = []
    adicionar.banco_de_dados(nome_do_banco_de_dados)
    adicionar.criar_tabela(nome_do_banco_de_dados)
    banco_de_dados_notificar = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
    cursor_notificar = banco_de_dados_notificar.cursor()
    selecionar_dados_notificação = """select * from tabela"""
    cursor_notificar.execute(selecionar_dados_notificação)
    obter_notificação = cursor_notificar.fetchall()
    minha_imagem = ""
    for x in obter:
        if x[5] == telefone_usuario:
            nome_usuario = f"{x[1]} {x[2]}"
            IBAN_USUARIO = x[6]
            minha_imagem = x[7]
            IN = x[7]

            inicial = IN
        dd = x[7]
        lista.append(dd)
    cursor_notificar.close()
    banco_de_dados_notificar.commit()
    # inicio da conexão dos amigos
    nome_do_banco_de_dados_amigo = f"data_base_{telefone_usuario}_amigo_data"
    aceitar.criar_banco_de_dados(telefone_usuario)
    aceitar.criar_tabela(telefone_usuario)
    conexão_amigo = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_amigo)
    cursor_amigo = conexão_amigo.cursor()
    selecionar_dados_amigo = """select * from tabela"""
    cursor_amigo.execute(selecionar_dados_amigo)
    obter_dados_amigo = cursor_amigo.fetchall()
    for x in obter_dados_amigo:
        
        telefone = x[3].strip()
        
        banco_de_dados = f"data_base_{telefone}_amigo_data"
        imagem = minha_imagem
     
        coluna = "imagem"
        aceitar.actualizar(banco_de_dados.strip(),coluna,imagem.strip(),telefone_usuario)
        

    lista_amigo = []
    cursor_amigo.close()
    conexão_amigo.commit()
    # fim da coneão dos amigo
    # iniciando o banco de dados das notificação
    nome_do_banco_de_dados_da_quantidade_da_notificação = f"quantidade_{telefone_usuario}_notificar".strip()
    notificação.criar_banco_de_dados(nome_do_banco_de_dados_da_quantidade_da_notificação)
    notificação.criar_tabela(nome_do_banco_de_dados_da_quantidade_da_notificação)
    open_quantidade_notificação = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_da_quantidade_da_notificação)
    cursor_open_quantidade_notificação = open_quantidade_notificação.cursor()
    listar_quantidade_de_notificação = "select * from tabela"
    cursor_open_quantidade_notificação.execute(listar_quantidade_de_notificação)
    obter_lista_quantidade_notificar = cursor_open_quantidade_notificação.fetchall()
    vetor_quantidade_notificar = []
    quantidade_maxima = ""
    for Q in obter_lista_quantidade_notificar:
        vetor_quantidade_notificar.append(Q[0])
    if vetor_quantidade_notificar:
        quantidade_maxima = max(vetor_quantidade_notificar)
    else:
       nnn = 0
    cursor_open_quantidade_notificação.close()
    open_quantidade_notificação.commit()
    # fim da incialização do banco de dados da notificação

    # iniciando o banco de dados da notificação do novo usuario
    notificar_todos_usuarios.criar_banco_de_dados(telefone_usuario)
    notificar_todos_usuarios.criar_tabela(telefone_usuario)
    nome_do_banco_de_dados_new_user = f"""data_base_{telefone_usuario}_notificar_all""".strip()
    conexão_new_user = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_new_user)
    cursor_conexão_new_user = conexão_new_user.cursor()
    listar_new_user = f"""select * from tabela"""
    cursor_conexão_new_user.execute(listar_new_user)
    obter_new_user = cursor_conexão_new_user.fetchall()
    Lista_quantidade_new_user = []
    maior_Q = 0
    for Q_new_user in obter_new_user:
        Lista_quantidade_new_user.append(Q_new_user[0])
        
    if Lista_quantidade_new_user:
        maior_Q = max(Lista_quantidade_new_user)
       
    cursor_conexão_new_user.close()
    conexão_new_user.commit()
    # fim da inicialização do banco de dados do novo usuario
    banco_nova_menssagem = f"nova_menssagem_{telefone_usuario}_adionar"
    nova_menssagem_rapida.criar_banco_de_dados(telefone_usuario)
    nova_menssagem_rapida.criar_tabela(telefone_usuario)
    conexão_nova_menssagem = mysql.connector.connect(host = host , user = user , password = password , database=banco_nova_menssagem)
    cursor_nova_menssagem = conexão_nova_menssagem.cursor()
    cursor_nova_menssagem.execute("""select * from tabela""")
    obter_nova_menssagem = cursor_nova_menssagem.fetchall()
    cursor_nova_menssagem.close()
    conexão_nova_menssagem.commit()

    return render_template("chat.html" , 
                           nome_usuario = nome_usuario , 
                           IBAN_USUARIO = IBAN_USUARIO , 
                           telefone_usuario = telefone_usuario , 
                           obter = obter,
                           lista = lista,
                           obter_notificação = obter_notificação,
                           obter_dados_amigo = obter_dados_amigo,
                           lista_amigo = lista_amigo,
                           inicial = inicial,
                           quantidade_maxima = quantidade_maxima,
                           maior_Q = maior_Q,
                           obter_nova_menssagem = obter_nova_menssagem
                           )

@io.on("usuario_entrou_no_chat")
def usuario_entrou_no_chat(data):
    MY_IP = data.get("MY_IP").strip()
    join_room(MY_IP)
    online = "Online agora"
    MY_REQUEST_IP = request.sid
    lista_usuario[MY_REQUEST_IP] = MY_IP
    user_online[MY_IP] = MY_REQUEST_IP
    # print(f"este é o meu request.sid:{lista_usuario[MY_REQUEST_IP]}")
    
    coletar.criar_banco_de_dados(MY_IP)
    coletar.criar_tabela(MY_IP)
    banco_de_dados_coleção = f"SALAS_DO_USUARIO_{MY_IP}_DATA_BASE"
    coleção_sala = mysql.connector.connect(host=host,user=user,password=password,database=banco_de_dados_coleção)
    cursor_coleção = coleção_sala.cursor()
    selecionar = """select * from tabela"""
    cursor_coleção.execute(selecionar)
    obter_coleção = cursor_coleção.fetchall()       
    cursor_coleção.close()
    coleção_sala.commit()

    
    emit("usuario_online",{"online":online , "MY_IP":MY_IP},broadcast=True)

@io.on("disconnect")
def desconectado():
    try:
        IP_do_usuario_que_se_desconectou = request.sid
        usuario_desconectado = lista_usuario.get(IP_do_usuario_que_se_desconectou)
        lista_usuario.pop(IP_do_usuario_que_se_desconectou)
        user_online.pop(usuario_desconectado)
        chave = sala_que_o_usuario_entrou.keys()
        tamanho = len(chave)
        print(f"este é o tamanho do dicionario que o usuario se desconectou:{tamanho}")
        for x in chave:
            print(f"este é a chave do dicionario CHAVE:[{x}]")
            sala = x
            dicionario_da_sala = sala_que_o_usuario_entrou[sala]
            pegar_usuario = dicionario_da_sala.get(usuario_desconectado)
            if pegar_usuario:
                dicionario_da_sala.pop(pegar_usuario)
            else:
                print("usuario não encontrado")
            
            

        
        
    except Exception as e:
        a = 0


@io.on("adicionar_amigo")
def adicionar_amigo(data):
    telefone_amigo = data.get("telefone_amigo")
    MY_IP = data.get("MY_IP").strip()
    MY_NAME = data.get("MY_NAME")
    categoria = data.get("categoria")
    imagem_menu_top_box_menu_usuario = data.get("imagem_menu_top_box_menu_usuario")
    nome_do_banco_de_dados = f"data_base_{telefone_amigo}_data_base"
    amigo_data_base = f"data_base_{MY_IP}_amigo_data"
    adicionar.banco_de_dados(nome_do_banco_de_dados)
    adicionar.criar_tabela(nome_do_banco_de_dados)
    #verificar se usuario ja esta registado no meu banco de dados
    conneão_verificação = mysql.connector.connect(host=host,user=user,password=password,database=amigo_data_base)
    cursor_verificação = conneão_verificação.cursor()
    listar_usuario_verificar = """select * from tabela"""
    verificar_existencia_de_registo = """select count(*) from tabela"""
    cursor_verificação.execute(verificar_existencia_de_registo)
    obter_existencia_de_registo = cursor_verificação.fetchall()
    existencia = ""
    verificar_amigo = ""
    for veri in obter_existencia_de_registo:
     if veri[0] == 0:
         existencia = "True"
     else:
         existencia = "false"
    if existencia == "True":

        adicionar.adicionar_dados_a_tabela(nome_do_banco_de_dados,MY_NAME,MY_IP,imagem_menu_top_box_menu_usuario,categoria)
        adicionar.listar_dados_da_tabela(nome_do_banco_de_dados)
        banco_de_dados_quantidade_notificação = f"quantidade_{telefone_amigo}_notificar".strip()
        notificação.criar_banco_de_dados(banco_de_dados_quantidade_notificação)
        notificação.criar_tabela(banco_de_dados_quantidade_notificação)
        quantidade = 1
        notificação.adicionar_dados_a_tabela(banco_de_dados_quantidade_notificação,MY_NAME,MY_IP,quantidade)
        notificar_quantidade = mysql.connector.connect(host=host,user=user,password=password,database=banco_de_dados_quantidade_notificação)
        cursor_quantidade_notificação = notificar_quantidade.cursor()
        listar_quantidade_notificação = """select * from tabela"""
        cursor_quantidade_notificação.execute(listar_quantidade_notificação)
        obter_quantidade_notificação = cursor_quantidade_notificação.fetchall()
        vetor_quantidade = []
        for t in obter_quantidade_notificação:
            vetor_quantidade.append(t[0])
        maior = max(vetor_quantidade)
       

        cursor_quantidade_notificação.close()
        notificar_quantidade.commit()
        emit("Notificar_amigo",{"nome":MY_NAME,"telefone":MY_IP,"img":imagem_menu_top_box_menu_usuario,"quantidade":maior}, room=telefone_amigo)

    elif existencia == "false":
        cursor_verificação.execute(listar_usuario_verificar)
        obter_lista_usuario_verificar = cursor_verificação.fetchall()
        for verificação in obter_lista_usuario_verificar:
            if verificação[3] == telefone_amigo:
                verificar_amigo = "True"
            else:
                verificar_amigo = "False"
    if verificar_amigo == "False":
        adicionar.adicionar_dados_a_tabela(nome_do_banco_de_dados,MY_NAME,MY_IP,imagem_menu_top_box_menu_usuario,categoria)
        banco_de_dados_quantidade_notificação = f"quantidade_{telefone_amigo}_notificar".strip()
        notificação.criar_banco_de_dados(banco_de_dados_quantidade_notificação)
        notificação.criar_tabela(banco_de_dados_quantidade_notificação)
        quantidade = 1
        notificação.adicionar_dados_a_tabela(banco_de_dados_quantidade_notificação,MY_NAME,MY_IP,quantidade)
        notificar_quantidade = mysql.connector.connect(host=host,user=user,password=password,database=banco_de_dados_quantidade_notificação)
        cursor_quantidade_notificação = notificar_quantidade.cursor()
        listar_quantidade_notificação = """select * from tabela"""
        cursor_quantidade_notificação.execute(listar_quantidade_notificação)
        obter_quantidade_notificação = cursor_quantidade_notificação.fetchall()
        vetor_quantidade = []
        for t in obter_quantidade_notificação:
            vetor_quantidade.append(t[0])
        maior = max(vetor_quantidade)
        

        cursor_quantidade_notificação.close()
        notificar_quantidade.commit()


        emit("Notificar_amigo",{"nome":MY_NAME,"telefone":MY_IP,"img":imagem_menu_top_box_menu_usuario,"quantidade":maior}, room=telefone_amigo)
    elif verificar_amigo == "True":
        emit("Notificar_amigo_false",{"texto":"este usuario já é seu amigo"},room=MY_IP)
             
    # print(f"esta é a condição claudio avelino:{existencia}")
    # print(f"esta é a condição do amigo : {verificar_amigo}")


    cursor_verificação.close()
    conneão_verificação.commit()
    # fim da verificação se o usuairo esta registado no banco de dados

@io.on("aceitar_notificar")
def aceitar_notificar(data):
    #--------------------------------------------------------------------------------------------------------
    imagem_amigo = data.get("dados_imagem_notificar")
    nome_amigo = data.get("nome_usuario_notificar")
    telefone_amigo = data.get("telefone_usuario_notificar").strip()
    MY_IP = data.get("MY_IP")
    MY_NAME = data.get("MY_NAME")
    MY_IMAGE = data.get("MY_IMAGE")
    categoria = data.get("categoria")
    nome_do_banco_de_dados = MY_IP
    nome_do_banco_de_dados_ele = telefone_amigo
    nossa_sala = f"WE_IP_{MY_IP}_{telefone_amigo}_data_base"
    nome_do_banco_de_dados_da_minha_notificação = f"data_base_{MY_IP}_data_base"
    #-----------------------------------------------------------------------------------------------------
    aceitar.criar_banco_de_dados(nome_do_banco_de_dados)
    aceitar.criar_tabela(nome_do_banco_de_dados)
    aceitar.Adicionar_dados_a_tabela(nome_do_banco_de_dados,nome_amigo,telefone_amigo,imagem_amigo,categoria)
    #----------------------------------------------------------------------------------------------------
    aceitar.criar_banco_de_dados(nome_do_banco_de_dados_ele)
    aceitar.criar_tabela(nome_do_banco_de_dados_ele)
    aceitar.Adicionar_dados_a_tabela_ele(nome_do_banco_de_dados_ele,MY_NAME,MY_IP,MY_IMAGE,categoria)
    #----------------------------------------------------------------------------------------------------
    conexão_da_notificação = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_da_minha_notificação)
    cursor_da_conexão_da_notificação = conexão_da_notificação.cursor()
    
    cursor_da_conexão_da_notificação.execute("""delete from tabela where telefone = %s """,(telefone_amigo,))
    cursor_da_conexão_da_notificação.close()
    conexão_da_notificação.commit()
    #------------------------------------------------------------------------------------------------------
    nome_do_db = f"data_base_{telefone_amigo}_data_base".strip()
    adicionar.adicionar_dados_a_tabela(nome_do_db,MY_NAME,MY_IP,MY_IMAGE,categoria)
    #-------------------------------------------------------------------------------------------------------
    banco_de_dados_quantidade_notificação = f"quantidade_{telefone_amigo}_notificar".strip()
    quantidade = 1
    notificação.adicionar_dados_a_tabela(banco_de_dados_quantidade_notificação,MY_NAME,MY_IP,quantidade)
    notificar_quantidade = mysql.connector.connect(host=host,user=user,password=password,database=banco_de_dados_quantidade_notificação)
    cursor_quantidade_notificação = notificar_quantidade.cursor()
    listar_quantidade_notificação = """select * from tabela"""
    cursor_quantidade_notificação.execute(listar_quantidade_notificação)
    obter_quantidade_notificação = cursor_quantidade_notificação.fetchall()
    vetor_quantidade = []
    for t in obter_quantidade_notificação:
        vetor_quantidade.append(t[0])
    maior = max(vetor_quantidade)

    cursor_quantidade_notificação.close()
    notificar_quantidade.commit()
    # inicio da criação do novo banco de dados para ser acessado e pegar o IP valido
    banco_de_dados_MY_IP = f"data_base_{MY_IP}_amigo_data"
    conexão_MY_IP = mysql.connector.connect(host=host,user=user,password=password,database=banco_de_dados_MY_IP)
    cursor_coneão = conexão_MY_IP.cursor()
    selecionar_coneão = """select * from tabela"""
    cursor_coneão.execute(selecionar_coneão)
    obter_conexão = cursor_coneão.fetchall()
    for conect in obter_conexão:
        the_last = conect[0]
    
    last_identify = the_last
    cursor_coneão.close()
    conexão_MY_IP.commit()
    # fim da criação do novo banco de dados para ser acessado e pegar o IP valido
    
    # inicio da criação do banco de dados para pegar o IP valido
    banco_de_dados_HE_IP = f"data_base_{telefone_amigo}_amigo_data"
    conexão_HE_IP = mysql.connector.connect(host=host,user=user,password=password,database=banco_de_dados_HE_IP)
    cursor_conexão_HE_IP = conexão_HE_IP.cursor()
    selecionar_HE_IP = """select * from tabela"""
    cursor_conexão_HE_IP.execute(selecionar_HE_IP)
    obter_HE = cursor_conexão_HE_IP.fetchall()
    for conect_HE in obter_HE:
        the_last_HE = conect_HE[0]
    last_identify_HE = the_last_HE
    cursor_conexão_HE_IP.close()
    conexão_HE_IP.commit()

    # fim da ceiação do banco de dados para pegar o IP valido
    emit("aceite_mim",{"nome":nome_amigo,"imagem":imagem_amigo,"telefone":telefone_amigo,"nossa_sala":nossa_sala,"maior":maior,"last_identify":last_identify}, room = MY_IP)
    emit("aceite",{"nome":MY_NAME,"telefone":MY_IP,"imagem":MY_IMAGE,"nossa_sala":nossa_sala,"maior":maior,"last_identify_HE":last_identify_HE}, room=telefone_amigo)

@io.on("upload_file")
def upload_file(data):
    foto = data.get("foto","arquivo sem nome")
    dataB = data.get("data")
    MY_PY = data.get("MY_IP")
    upload = f"./static/imagem-perfil-usuario/foto-usuario-{MY_PY}-foto-perfil"
    if not os.path.exists(upload):
        os.makedirs(upload)
    # inicio da logica para eliminar o arquivo antigo
    if dataB:
        try:
            arquivo = os.listdir(upload)
            removido = 0
            for arquivo_antigo in arquivo:
                caminho_arquivo_para_eliminar = os.path.join(upload,arquivo_antigo)
                if os.path.isfile(caminho_arquivo_para_eliminar):
                    os.remove(caminho_arquivo_para_eliminar)
                    removido+=1
            if removido > 0:
                c = 0
        except Exception as e:
            s = e        
    # fim da logica para eliminar o arquivo antigo

    # inicio da logica para adicionar o arquivo
    if dataB:
        caminho_foto = os.path.join(upload,foto)
        try:
            with open(caminho_foto,"wb") as f:
                f.write(dataB)
                
            # print(f"arquivo salvo : {foto}")
            emit("salvo",{"texto":f"{upload}/{foto}"})
        except Exception as e:
            v = 1
    else:
        v = 1
    # fim da logica para adicionar o arquivo


@io.on("salvar")
def salvar(data):
    coluna = data.get("coluna")
    imagem = str(data.get("imagem"))
    MY_IP = data.get("MY_IP")
    aplicação.atualizar(MY_IP,coluna,imagem)

@io.on("apagar_notificar")
def apagar_notificar(data):
    telefone = data.get("MY_IP")
    nome_do_banco_de_dados = f"quantidade_{telefone}_notificar".strip()
    notificação.criar_banco_de_dados(nome_do_banco_de_dados)
    notificação.criar_tabela(nome_do_banco_de_dados)
    notificação.remover_dados(nome_do_banco_de_dados)
    emit("notificação_apagada")

@io.on("notificar_All")
def notificar_All():
    conexão_principal = mysql.connector.connect(host=host,user=user,password=password,database=banco)
    cursor_conexão_principal = conexão_principal.cursor()
    listar_os_numeros_de_todos_os_usuarios = """select telefone from tabela order by id asc"""
    cursor_conexão_principal.execute(listar_os_numeros_de_todos_os_usuarios)
    obter_listar_os_numeros_de_todos_os_usuarios = cursor_conexão_principal.fetchall()
    for OBTER_LISTA_NUMERO_USUARIO in obter_listar_os_numeros_de_todos_os_usuarios:
        MY_IP = OBTER_LISTA_NUMERO_USUARIO[0]
        nome_do_banco_de_dados = f"""data_base_{MY_IP}_notificar_all"""
        notificar_todos_usuarios.criar_banco_de_dados(MY_IP)
        notificar_todos_usuarios.criar_tabela(MY_IP)
        notificar_todos_usuarios.adicionar_dados(MY_IP)
    cursor_conexão_principal.close()
    conexão_principal.commit()

    conexão = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados)
    cursor_coneão = conexão.cursor()
    listar = f"""select * from tabela"""
    cursor_coneão.execute(listar)
    obter = cursor_coneão.fetchall()
    lista_quantidade = []
    maior = 0
    for Q in obter:
        lista_quantidade.append(Q[0])
    if lista_quantidade:
        maior = max(lista_quantidade)
    
    cursor_coneão.close()
    conexão.commit()
    

    emit("user_add",{"quantidade":maior})

@io.on("apagar_new_user_add")
def apagar_new_user_add(data):
    MY_IP = data.get("MY_IP")
    notificar_todos_usuarios.remover_dados(MY_IP)
    emit("apagar_new_user_quantidade")


@io.on("activo")
def activo(data):
    sala = data.get("sala").strip()
    telefone_amigo_chat = data.get("telefone_amigo_chat").strip()
    MY_IP = data.get("MY_IP")
    condição_estado_usuario = user_online.get(telefone_amigo_chat)
    pegar_sala = sala_que_o_usuario_entrou.get(sala)
    if pegar_sala:
        minha_sala = sala_que_o_usuario_entrou[sala]
        minha_sala[f"{MY_IP}"] = MY_IP

    else:
        sala_que_o_usuario_entrou[sala] = {}
        minha_sala = sala_que_o_usuario_entrou[sala]
        minha_sala[f"{MY_IP}"] = MY_IP

    # print(f"este é a sala que o usuario entrou claudio avelino:{sala_que_o_usuario_entrou}")
    usuario_activo = "dentro_da_sala"
    if condição_estado_usuario:
        fim_estado_usuario = "Online agora"
    else:
        fim_estado_usuario = "Offline"
    # print(fim_estado_usuario)

    nome_do_banco_de_dados_da_notificação_das_menssagem = f"data_base_{MY_IP}_amigo_data"
    aceitar.zerar_actualização_da_notificação(nome_do_banco_de_dados_da_notificação_das_menssagem,telefone_amigo_chat)
    banco_valor = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_da_notificação_das_menssagem)
    cursor_banco = banco_valor.cursor()
    listar_valor = """select * from tabela"""
    cursor_banco.execute(listar_valor)
    obter_listar_valor = cursor_banco.fetchall()
    for valor in obter_listar_valor:
        novo_valor_da_notificação = valor[6]

    # print("."*30)
    # print(f"este é o novo valors da notificação:{novo_valor_da_notificação}")
    # print("."*30)
    cursor_banco.close()
    banco_valor.commit()


    # print(sala)
    join_room(sala)
    nossa_sala.criar_banco_de_dados(sala)
    nossa_sala.criar_tabela(sala)
    conexão_nossa_sala = mysql.connector.connect(host=host,user=user,password=password,database=sala)
    cursor_conexão_nossa_sala = conexão_nossa_sala.cursor()
    verificar_tabela_nossa_sala = """select count(*) from tabela"""
    cursor_conexão_nossa_sala.execute(verificar_tabela_nossa_sala)
    obter_verificação_tabela_nossa_sala = cursor_conexão_nossa_sala.fetchall()
    for x in obter_verificação_tabela_nossa_sala:
        if x[0] > 0:
            condição = "True"
        else:
            condição = "False"
    # print(condição)
    last = ""
    if condição == "True":
        listar_ultima_menssagem = """select * from tabela"""
        cursor_conexão_nossa_sala.execute(listar_ultima_menssagem)
        obter_lista = cursor_conexão_nossa_sala.fetchall()
    
        for w in obter_lista:
            last = w[1]
        # print(f"este é o ultimo numero que enviou a menssagem:{last}")
    if last != MY_IP.strip():
        user_mim = """<svg style="color: #4ab5f3" xmlns="http://www.w3.org/2000/svg" width="18" height="18" fill="currentColor" class="bi bi-check-all" viewBox="0 0 16 16">
                        <path d="M8.97 4.97a.75.75 0 0 1 1.07 1.05l-3.99 4.99a.75.75 0 0 1-1.08.02L2.324 8.384a.75.75 0 1 1 1.06-1.06l2.094 2.093L8.95 4.992zm-.92 5.14.92.92a.75.75 0 0 0 1.079-.02l3.992-4.99a.75.75 0 1 0-1.091-1.028L9.477 9.417l-.485-.486z"/>
                        </svg>"""
        posição = "user_mim"
        nossa_sala.actualizar_menssagem(sala,posição,user_mim) 

        # print("estes numero são diferentes")
    else:
        # print(f"este numeros são identicos: [{last}-[{MY_IP}]]")
        x = 0


    
    conexão = mysql.connector.connect(host=host,user=user,password=password,database=sala)
    cursor = conexão.cursor()
    lista_menssagem = """select * from tabela order by id asc;"""
    cursor.execute(lista_menssagem)
    obter = cursor.fetchall()

    tamanho = len(obter)
    cursor.close()
    conexão.commit()

    emit("lista_menssagem",{
        "obter":obter,
        "tamanho":tamanho,
        "fim_estado_usuario":fim_estado_usuario,
        "usuario_activo":usuario_activo,
        "novo_valor_da_notificação":novo_valor_da_notificação 
        } , room = sala)


    


@io.on("send_menssage")
def send_menssage(dados):
    My_IP = dados.get("my_telefone")
    mensagem = dados.get("mensagens")
    user_mim = dados.get("user_mim")
    numero_destinatario = dados.get("numero_destinatario").strip()
    ID_USUARIO_CHAT = dados.get("ID_USUARIO_CHAT")
    tipo = dados.get("tipo")
    estra = dados.get("estra")
    notificar = 1
    hora_actual = datetime.datetime.now()
    data = hora_actual.strftime("%H:%M")
    nossa_sala_chat = dados.get("nossa_sala_chat").strip()
    #actualizar a menssagem recente no banco de dados
    nome_do_banco_de_dados_da_notificação_das_menssagem = f"data_base_{numero_destinatario}_amigo_data"
    nome_do_banco_de_dados_da_notificação_das_menssagem_mim = f"data_base_{My_IP}_amigo_data"
    aceitar.actulaizar_mensagem_recente(nome_do_banco_de_dados_da_notificação_das_menssagem,mensagem,data,ID_USUARIO_CHAT)
    aceitar.actulaizar_mensagem_recente(nome_do_banco_de_dados_da_notificação_das_menssagem_mim,mensagem,data,ID_USUARIO_CHAT)

    # fim da actualização da menssagem recente no banco de dados
    banco_de_dados_HE_IP = f"data_base_{numero_destinatario}_amigo_data"
    conexão_HE_IP = mysql.connector.connect(host=host,user=user,password=password,database=banco_de_dados_HE_IP)
    cursor_conexão_HE_IP = conexão_HE_IP.cursor()
    selecionar_HE_IP = """select * from tabela"""
    cursor_conexão_HE_IP.execute(selecionar_HE_IP)
    obter_HE = cursor_conexão_HE_IP.fetchall()
    vetor_ID = []
    for conect_HE in obter_HE:
        vetor_ID.append(conect_HE[0])
    for x in vetor_ID:
        print("."*50)
        print(x)
        print("."*50)

    cursor_conexão_HE_IP.close()
    conexão_HE_IP.commit()

    # print(My_IP,mensagem,user_mim,data)
    
    # print(nossa_sala_chat)
    
    banco_valor = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_da_notificação_das_menssagem)
    cursor_banco = banco_valor.cursor()
    listar_valor = """select * from tabela"""
    cursor_banco.execute(listar_valor)
    obter_listar_valor = cursor_banco.fetchall()
    vetor_noti = []
    for valor in obter_listar_valor:
        novo_valor_da_notificação = valor[6]
        vetor_noti.append(novo_valor_da_notificação)
    valor_da_notificação_do_usuario = vetor_noti[0]
    # print(f"este é o unico numero viavel da notificação:{vetor_noti[0]}")
    cursor_banco.close()
    banco_valor.commit()
    condição = ""
    for x in lista_usuario.items():
        # print(f"estes são os usuarios {x[1]}")
        if x[1] == numero_destinatario:
            condição = "True"
            break
        else:
            condição = "false"
    # print(F"este é o valor da condição:{condição}")

    last_ID = max(vetor_ID)
    print("__"*50)
    print(f"este é o ultimo ID:[{last_ID}]")
    print("__"*50)


    if condição == "True":
        minha_sala = sala_que_o_usuario_entrou.get(nossa_sala_chat)
        # print(f"este é a verificação total da sala avelino:{sala_que_o_usuario_entrou}")
        usuario_na_sala = minha_sala.get(numero_destinatario)
        print(f"este é o IP do destinatario claudio avelino:{usuario_na_sala}")
        # print(f"este é o valor da sala que esta a ser retornado claudio avelino:{usuario_na_sala}")
        if usuario_na_sala:
                # print(f"esta condição esta a retornar verdadeira claudio avelino é serio....{usuario_na_sala}")
                user_mim = """<svg style="color: #4ab5f3" xmlns="http://www.w3.org/2000/svg" width="18" height="18" fill="currentColor" class="bi bi-check-all" viewBox="0 0 16 16">
                                <path d="M8.97 4.97a.75.75 0 0 1 1.07 1.05l-3.99 4.99a.75.75 0 0 1-1.08.02L2.324 8.384a.75.75 0 1 1 1.06-1.06l2.094 2.093L8.95 4.992zm-.92 5.14.92.92a.75.75 0 0 0 1.079-.02l3.992-4.99a.75.75 0 1 0-1.091-1.028L9.477 9.417l-.485-.486z"/>
                                </svg>"""
            
                nossa_sala.criar_banco_de_dados(nossa_sala_chat)
                nossa_sala.criar_tabela(nossa_sala_chat)
                nossa_sala.adicionar_dados_a_tabela(nossa_sala_chat,My_IP,mensagem,user_mim,data,tipo,estra)
                #inicio do banco de dados das menssagens
                banco_menssagem = mysql.connector.connect(host = host , user = user , password = password , database = nossa_sala_chat)
                cursor_banco_menssagem = banco_menssagem.cursor()
                listar_dados = """select * from tabela"""
                cursor_banco_menssagem.execute(listar_dados)
                obter_lista_menssagem = cursor_banco_menssagem.fetchall()
                for w in obter_lista_menssagem:
                    ID = w[0]
                    
                
                cursor_banco_menssagem.close()
                banco_menssagem.commit()
                #fim do banco de dados da menssagem

                emit("room",{"telefone":My_IP,"mensagem":mensagem,"user_mim":user_mim,"datas":data,"novo_valor_da_notificação":vetor_noti[0],"nossa_sala_chat":nossa_sala_chat,"tipo":tipo,"estra":estra,"ID":ID,"ID_USUARIO_CHAT":ID_USUARIO_CHAT,"data":data}, room=nossa_sala_chat)
                # emit("identificar_sala",{"texto":nossa_sala_chat,"MY_IP":My_IP},room=nossa_sala_chat)
                emit("identificar_sala",{"texto":nossa_sala_chat,"MY_IP":My_IP,"ID_USUARIO_CHAT":ID_USUARIO_CHAT,"data":data,"mensagem":mensagem,"last_identify_HE":last_ID,"last_ID":last_ID},room=numero_destinatario)
        else:
                user_mim = """<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" fill="currentColor" class="bi bi-check-all" viewBox="0 0 16 16">
                              <path d="M8.97 4.97a.75.75 0 0 1 1.07 1.05l-3.99 4.99a.75.75 0 0 1-1.08.02L2.324 8.384a.75.75 0 1 1 1.06-1.06l2.094 2.093L8.95 4.992zm-.92 5.14.92.92a.75.75 0 0 0 1.079-.02l3.992-4.99a.75.75 0 1 0-1.091-1.028L9.477 9.417l-.485-.486z"/>
                              </svg>"""  
                aceitar.actualizar_notificação(nome_do_banco_de_dados_da_notificação_das_menssagem,notificar,My_IP)
                nossa_sala.criar_banco_de_dados(nossa_sala_chat)
                nossa_sala.criar_tabela(nossa_sala_chat)
                nossa_sala.adicionar_dados_a_tabela(nossa_sala_chat,My_IP,mensagem,user_mim,data,tipo,estra)
                #inicio do banco de dados das menssagens
                banco_menssagem = mysql.connector.connect(host = host , user = user , password = password , database = nossa_sala_chat)
                cursor_banco_menssagem = banco_menssagem.cursor()
                listar_dados = """select * from tabela"""
                cursor_banco_menssagem.execute(listar_dados)
                obter_lista_menssagem = cursor_banco_menssagem.fetchall()
                for w in obter_lista_menssagem:
                    ID = w[0]
                    
                cursor_banco_menssagem.close()
                banco_menssagem.commit()
                #fim do banco de dados da menssagem

                emit("room",{"telefone":My_IP,"mensagem":mensagem,"user_mim":user_mim,"datas":data,"novo_valor_da_notificação":vetor_noti[0],"nossa_sala_chat":nossa_sala_chat,"tipo":tipo,"estra":estra,"ID":ID,"ID_USUARIO_CHAT":ID_USUARIO_CHAT,"data":data}, room=nossa_sala_chat)
                emit("identificar_sala",{"texto":nossa_sala_chat,"MY_IP":My_IP,"ID_USUARIO_CHAT":ID_USUARIO_CHAT,"data":data,"mensagem":mensagem,"last_identify_HE":last_ID,"last_ID":last_ID},room=numero_destinatario)
    elif condição == "false":
        aceitar.actualizar_notificação(nome_do_banco_de_dados_da_notificação_das_menssagem,notificar,My_IP)
        nossa_sala.criar_banco_de_dados(nossa_sala_chat)
        nossa_sala.criar_tabela(nossa_sala_chat)
        nossa_sala.adicionar_dados_a_tabela(nossa_sala_chat,My_IP,mensagem,user_mim,data,tipo,estra)
        #inicio do banco de dados das menssagens
        banco_menssagem = mysql.connector.connect(host = host , user = user , password = password , database = nossa_sala_chat)
        cursor_banco_menssagem = banco_menssagem.cursor()
        listar_dados = """select * from tabela"""
        cursor_banco_menssagem.execute(listar_dados)
        obter_lista_menssagem = cursor_banco_menssagem.fetchall()
        for w in obter_lista_menssagem:
            ID = w[0]
         
        cursor_banco_menssagem.close()
        banco_menssagem.commit()
        #fim do banco de dados da menssagem

        emit("room",{"telefone":My_IP,"mensagem":mensagem,"user_mim":user_mim,"datas":data,"novo_valor_da_notificação":vetor_noti[0],"nossa_sala_chat":nossa_sala_chat,"tipo":tipo,"estra":estra,"ID":ID,"ID_USUARIO_CHAT":ID_USUARIO_CHAT,"data":data}, room=nossa_sala_chat)
        emit("identificar_sala",{"texto":nossa_sala_chat,"MY_IP":My_IP,"ID_USUARIO_CHAT":ID_USUARIO_CHAT,"data":data,"mensagem":mensagem,"last_identify_HE":last_ID,"last_ID":last_ID},room=numero_destinatario)
    # print(f"este é o identificador primario:{ID_USUARIO_CHAT}")

@io.on("escrevendo")
def escrevendo(data):
    nossa_sala = data.get("nossa_sala").strip()
    menssagem = data.get("menssagem")
    estado_usuario_chat = data.get("estado_usuario_chat")
    numero_destinatario = data.get("numero_destinatario").strip()
    emit("usuario_escrevendo",{"menssagem":menssagem,"numero_destinatario":numero_destinatario,"estado_usuario_chat":estado_usuario_chat}, room=nossa_sala)

@io.on("tirar_loading")
def tirar_loading(data):
    nossa_sala = data.get("nossa_sala")
    numero_destinatario = data.get("numero_destinatario")
    emit("out_write",{"numero_destinatario":numero_destinatario}, room=nossa_sala)

@io.on("sair_da_sala")
def sair_da_sala(data):
    MY_IP = data.get("MY_IP")
    nossa_sala_chat_amigo = data.get("nossa_sala_chat_amigo")
    pegar_sala = sala_que_o_usuario_entrou.get(nossa_sala_chat_amigo)
    if pegar_sala:

        minha_sala = sala_que_o_usuario_entrou.get(nossa_sala_chat_amigo)
        minha_sala.pop(MY_IP)
    
        # print(f"O usuario : [{MY_IP}] saiu da sala e é serio")
        print(f"e esta é a sala_actualizada:{sala_que_o_usuario_entrou}")
        
    else:
        # print("nenhuma sala aberta...")
        c = 0
    

@io.on("notificar_user_sms")
def notificar_user_sms(data):
    IP_AMIGO = data.get("IP_AMIGO")
    nome_do_banco_de_dados_da_notificação_das_menssagem = f"data_base_{IP_AMIGO}_amigo_data"
    banco_valor = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_da_notificação_das_menssagem)
    cursor_banco = banco_valor.cursor()
    listar_valor = """select * from tabela"""
    cursor_banco.execute(listar_valor)
    obter_listar_valor = cursor_banco.fetchall()
    vetor = []
    for valor in obter_listar_valor:
        novo_valor_da_notificação = valor[6]
        vetor.append(novo_valor_da_notificação)
    cursor_banco.close()
    banco_valor.commit()

    emit("actualizar_notificação",{"novo_valor":vetor[0]})
   
@io.on("destino")
def destino(data):
    telefone_amigo = data.get("telefone_amigo").strip()
    # print("fim dos fim , é agora:",telefone_amigo)
    nome_do_banco_de_dados_da_notificação_das_menssagem = f"data_base_{telefone_amigo}_amigo_data"
    banco_valor = mysql.connector.connect(host=host,user=user,password=password,database=nome_do_banco_de_dados_da_notificação_das_menssagem)
    cursor_banco = banco_valor.cursor()
    listar_valor = """select * from tabela"""
    cursor_banco.execute(listar_valor)
    obter_listar_valor = cursor_banco.fetchall()
    for valor in obter_listar_valor:
        novo_valor_da_notificação = valor[6]
    cursor_banco.close()
    banco_valor.commit()
    emit("sim",{"texto":"aprovado","novo_valor_da_notificar":novo_valor_da_notificação}, room=telefone_amigo)

@io.on("add_new_msg_fast")
def add_new_msg_fast(data):
    MY_IP = data.get("MY_IP")
    nova_menssagem_rapid = data.get("nova_menssagem_rapida")
    banco = f"nova_menssagem_{MY_IP}_adionar"
    nova_menssagem_rapida.criar_banco_de_dados(MY_IP)
    nova_menssagem_rapida.criar_tabela(MY_IP)
    nova_menssagem_rapida.adicionar(MY_IP,nova_menssagem_rapid,"123456789")
    conexão = mysql.connector.connect(host = host , user = user, password = password , database = banco)
    cursor = conexão.cursor()
    selecionar = """select * from tabela"""
    cursor.execute(selecionar)
    obter_seleção = cursor.fetchall()
    for x in obter_seleção:
        ultimo_valor = x[0]
    cursor.close()
    conexão.commit()
    # print("[]"*50)
    # print(f"este é o ultimo valor:{ultimo_valor}")
    # print("[]"*50)
    emit("fast-msg",{"texto":nova_menssagem_rapid,"texto2":ultimo_valor} , room = MY_IP)

@io.on("remover_nova_menssagem")
def remover_nova_menssagem(data):
    ID_MENSSAGEM = data.get("ID_MENSSAGEM")
    MY_IP = data.get("MY_IP")
    # print("menssagem rapida removida claudio avelino")
    nova_menssagem_rapida.remover_menssagem_nova(MY_IP,ID_MENSSAGEM)
    emit("fast-msg-removid",{"texto":"menssagem removida"},room=MY_IP)

@app.route("/plantaforma" , methods=["POST"])
def plantaforma():
    MY_IP = request.form.get("MY_IP")
    input_IMAGE = request.form.get("input_IMAGE")
    print(f"este +e o meu IP avelinoo:{MY_IP}")
    adicionar_novo_produto.criar_banco_de_dados(MY_IP)
    adicionar_novo_produto.criar_tabela(MY_IP)
    banco_user = "Produtos_usuarios"
    conexão = mysql.connector.connect(host=host,user=user,password=password,database=banco_user)
    cursor = conexão.cursor()
    selecionar = """select * from tabela"""
    cursor.execute(selecionar)
    obter = cursor.fetchall()
    for x in obter:
        print("."*50)
        print(x)
        print("."*50)
    cursor.close()
    conexão.commit()

    return render_template("plantaforma.html",obter=obter,input_IMAGE=input_IMAGE)

@io.on("Editar_menssagem")
def Editar_menssagem(data):
    ID_MENSSAGEM_IP_ID = data.get("ID_MENSSAGEM_IP_ID")
    nossa_sala_chat_amigo = data.get("nossa_sala_chat_amigo")
    enviar = data.get("enviar")
    nossa_sala.Editar_Menssagem(nossa_sala_chat_amigo,ID_MENSSAGEM_IP_ID,enviar)
    emit("actualizar_menssagem",{"sala":nossa_sala_chat_amigo,"ID":ID_MENSSAGEM_IP_ID,"menssagem":enviar} , room=nossa_sala_chat_amigo)

@io.on("Eliminar_menssagem")
def Eliminar_menssagem(data):
    ID_MENSSAGEM_IP_ID = data.get("ID_MENSSAGEM_IP_ID")
    nossa_sala_amigo = data.get("nossa_sala")
    nossa_sala.Eliminar_menssagem(nossa_sala_amigo,ID_MENSSAGEM_IP_ID)
    emit("menssagem_eliminada",{"ID":ID_MENSSAGEM_IP_ID,"sala":nossa_sala_amigo}, room=nossa_sala_amigo)

@io.on("Dados_produtos")
def Dados_produtos(data):
    categoria = data.get("categoria_produto")
    nome_produto = data.get("nome_produto")
    foto_produto = data.get("foto_produto")
    descrição_produto = data.get("descrição_produto")
    foto_binary = data.get("foto_binary")
    preço_produto = data.get("preço_produto")
    IBAN_USUARIO = data.get("IBAN_USUARIO")
    imagem_usuario = data.get("imagem_usuario")
 
    MY_IP = data.get("MY_IP")
    pasta_produto = f"static/Produto/usuario_{MY_IP}_produto"
    if not os.path.exists(pasta_produto):
        os.makedirs(pasta_produto)
    caminho = os.path.join(pasta_produto,foto_produto)
    if foto_binary:
        try:
            with open(caminho,"wb") as f:
                f.write(foto_binary)
                adicionar_novo_produto.criar_banco_de_dados(MY_IP)
                adicionar_novo_produto.criar_tabela(MY_IP)
                adicionar_novo_produto.adicionar_produto(MY_IP,categoria,nome_produto,preço_produto,foto_produto,descrição_produto,MY_IP,IBAN_USUARIO,imagem_usuario)
                adicionar_novo_produto.dados_principal()
                adicionar_novo_produto.tabela_principal()
                adicionar_novo_produto.adicionar_produto_principal(categoria,nome_produto,preço_produto,foto_produto,descrição_produto,MY_IP,IBAN_USUARIO,imagem_usuario)

                emit("texto_produto",{"texto":"true"} , room=MY_IP)
        except Exception as e:
            emit("passou",room=MY_IP)
            emit("erro" , room=MY_IP)
            print(f"este é o erro:{e}")
            
            




    


if __name__ == "__main__":
    io.run(app , debug=True,use_reloader=True)
