const socket = io.connect("http://127.0.0.1:5000")
window.onload = ()=>{
    const MY_IP = document.getElementById("MY_IP").innerHTML
    socket.emit("usuario_entrou_no_chat" , {MY_IP:MY_IP})

    let notificar_all = document.querySelector(".notificar_all")
    if(Number(notificar_all.innerHTML)>=9){
        notificar_all.innerHTML = "+9"
        notificar_all.style.display="flex"
    }
    else if (Number(notificar_all.innerHTML)>0){
        notificar_all.style.display="flex"
    }

    else{
        notificar_all.style.display = "none"
    }


}
let conteiner_notificar = document.querySelector(".notificar")
let adicionar_amigo = document.querySelector(".adicionar-amigo")
let conteiner_menssagem = document.querySelector(".conteiner-menssagem")
let box_menu_usuario = document.querySelector(".box-menu-usuario")
function notificar(){
    conteiner_notificar.style.display = "block"
    adicionar_amigo.style.display = "none"
    conteiner_menssagem.style.display = "none"
    let MY_IP = document.getElementById("MY_IP").innerHTML
    socket.emit("apagar_notificar",{MY_IP:MY_IP})
}
function chat(){
    conteiner_notificar.style.display = "none"
    adicionar_amigo.style.display = "none"
    conteiner_menssagem.style.display = "block"
}
function adicionar(){
    conteiner_notificar.style.display = "none"
    adicionar_amigo.style.display = "block"
    conteiner_menssagem.style.display = "none" 
    let MY_IP = document.getElementById("MY_IP").innerHTML
    socket.emit("apagar_new_user_add",{MY_IP:MY_IP})
}
// cursor


function configuração(){

    if(box_menu_usuario.style.display !== "block"){
        box_menu_usuario.style.display = "block"
    }
    else{
        box_menu_usuario.style.display = "none"
    }

}
function voltar(){
        if(box_menu_usuario.style.display !== "block"){
        box_menu_usuario.style.display = "block"
    }
    else{
        box_menu_usuario.style.display = "none"
    }
}
function dados_usuario(){
  
        if (window.innerWidth<=700){
            document.querySelector(".box2").style.display = "block"
            document.querySelector(".box1").style.display = "none"
        }
}

function add_amigo(amigo){


    const friend = amigo.closest(".dados-adicionar-amigo");
    const telefone_amigo = friend.querySelector("#telefone_amigo")
    const MY_IP = document.querySelector("#MY_IP")
    const MY_NAME = document.querySelector("#MY_NAME")
    const categoria = "FASE_1"
    const imagem_menu_top_box_menu_usuario = document.getElementById("imagem-menu-top-box-menu-usuario")

    socket.emit("adicionar_amigo",{
        telefone_amigo:telefone_amigo.innerHTML,
        MY_IP : MY_IP.innerHTML,
        MY_NAME:MY_NAME.innerHTML,
        imagem_menu_top_box_menu_usuario:imagem_menu_top_box_menu_usuario.innerHTML,
        categoria:categoria
    })
    

}

// inicio da formatação da notificação
socket.on("Notificar_amigo",(data)=>{
   const notificar = document.querySelector(".notificar")
   const notificar_quantidade = document.querySelector(".notificar_quantidade")
   

   dados_notificar = `
       
                    <!-- inicio dados notificar -->
                     <div class="dados-notificar">
                        <div class="imagem-notificar" id="dados_imagem_notificar">
                            ${data.img}
                        </div>
                        <div class="conteudo-notificar">
                            <div class="box-texto">
                                <p><strong id="nome_usuario_notificar">${data.nome}</strong> fez um pedido de amizade</p> <b id="telefone_usuario_notificar" style="display: none;"> ${data.telefone} </b>
                            </div>
                            <div class="box-texto">
                                                    <!-- inicio da formatação do botão -->
                                                    <button type="button" class="button">
                                                            <span class="fold"></span>

                                                            <div class="points_wrapper">
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                            </div>

                                                            <span class="inner">
                                                                <svg
                                                                class="icon"
                                                                fill="none"
                                                                stroke="currentColor"
                                                                viewBox="0 0 24 24"
                                                                xmlns="http://www.w3.org/2000/svg"
                                                                stroke-linecap="round"
                                                                stroke-linejoin="round"
                                                                stroke-width="2.5"
                                                                >
                                                                <polyline points="13.18 1.37 13.18 9.64 21.45 9.64 10.82 22.63 10.82 14.36 2.55 14.36 13.18 1.37"></polyline>
                                                                </svg>
                                                                recusar
                                                            </span>
                                                   </button>
                                                <!-- fim da formatação do botão -->
                                                    <!-- inicio da formatação do botão -->
                                                    <button type="button" class="button" onclick="aceitar(this)">
                                                            <span class="fold"></span>

                                                            <div class="points_wrapper">
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                                <i class="point"></i>
                                                            </div>

                                                            <span class="inner">
                                                                <svg
                                                                class="icon"
                                                                fill="none"
                                                                stroke="currentColor"
                                                                viewBox="0 0 24 24"
                                                                xmlns="http://www.w3.org/2000/svg"
                                                                stroke-linecap="round"
                                                                stroke-linejoin="round"
                                                                stroke-width="2.5"
                                                                >
                                                                <polyline points="13.18 1.37 13.18 9.64 21.45 9.64 10.82 22.63 10.82 14.36 2.55 14.36 13.18 1.37"></polyline>
                                                                </svg>
                                                                Aceitar
                                                            </span>
                                                   </button>
                                                <!-- fim da formatação do botão -->

                            </div>
                        </div>
                     </div>
   
   ` 
   notificar.innerHTML += dados_notificar
   notificar_quantidade.style.display = "flex"
   notificar_quantidade.innerHTML = data.quantidade
})

// fim da formatação da notificação

function aceitar(aceitar_usuario){

    let aceitar_amigo = aceitar_usuario.closest(".dados-notificar")
    let dados_imagem_notificar = aceitar_amigo.querySelector("#dados_imagem_notificar")
    let nome_usuario_notificar = aceitar_amigo.querySelector("#nome_usuario_notificar")
    let telefone_usuario_notificar = aceitar_amigo.querySelector("#telefone_usuario_notificar")
    let MY_IP = document.querySelector("#MY_IP")
    let MY_NAME = document.querySelector("#MY_NAME")
    let MY_IMAGE = document.querySelector("#imagem-menu-top-box-menu-usuario")
    let categoria = "FASE_2"
    socket.emit("aceitar_notificar",{
        dados_imagem_notificar:dados_imagem_notificar.innerHTML,
        nome_usuario_notificar:nome_usuario_notificar.innerHTML,
        telefone_usuario_notificar:telefone_usuario_notificar.innerHTML,
        MY_IP:MY_IP.innerHTML,
        MY_NAME:MY_NAME.innerHTML,
        MY_IMAGE:MY_IMAGE.innerHTML,
        categoria:categoria
        
    })
    

    
}
socket.on("aceite",(data)=>{

    let conteiner_menssagem = document.querySelector(".conteiner-menssagem")
    let notificar = document.querySelector(".notificar")
    let notificar_quantidade = document.querySelector(".notificar_quantidade")
    let classe = `sala_msg_${data.last_identify_HE}_recente`
    let remover_espasso_classe = classe.replaceAll(" ","")
    let last = data.last_identify_HE
    let data_user_he = `data_${last}_data`.replaceAll(" ","")

    dados = `
    
                <div class="dados-conteiner-menssgem" id-da-sala="${data.nossa_sala}" onclick="entrar_na_sala(this)">
                    <div class="imagem" id="imagem_amigo_chat">
                        ${data.imagem}

                        <span class="online-ponto"></span>
                    </div>
                    <div class="conteudo">
                        <p class="nome-usuario" id="nome_amigo_chat">${data.nome}</p>
                        <p class="recente ${remover_espasso_classe}" id="recente"></p>
                    </div>
                    <div class="horas">
                        <span class="notificar-menssagem-usuario">${data.maior}</span>
                        <p class="${data_user_he}"></p>
                    </div>
                    <b style="display: none;" id="nossa_sala">${data.nossa_sala}</b>
                    <b style="display: none;" id="telefone_amigo_chat"> ${data.telefone} </b>
                    <b style="display: none;" id="identificador"> ${data.last_identify_HE} </b>
                </div>


    `
    dados_aceite = `
                            <div class="conteudo-aceitou-pedido">
                                <div class="imagem-conteudo-aceitou-pedido">
                                    ${data.imagem}
                                </div>
                                <div class="dados-conteudo-aceitou-pedido">
                                    <p><b class="texto-gradiente size">${data.nome}</b> aceitou o seu pedido de amizade.<b class="conversar">conversar.</b> <b style="display: none;">${data.telefone}</b></p>
                                </div>
                            </div>
    `
    notificar.innerHTML+=dados_aceite
    conteiner_menssagem.innerHTML += dados
    notificar_quantidade.innerHTML = data.maior
    if(Number(notificar_quantidade.innerHTML)>=9){
        notificar_quantidade.innerHTML = "+9"

    }
    notificar_quantidade.style.display = "flex"

})
socket.on("aceite_mim",(data)=>{
    let conteiner_menssagem = document.querySelector(".conteiner-menssagem")
    let classe = `sala_msg_${data.last_identify}_recente`
    let remover_espasso_classe = classe.replaceAll(" ","")
    let my_last = `data_${data.last_identify}_data`.replaceAll(" ","")
    let data_user_MY = my_last

    dados = `
    
                <div class="dados-conteiner-menssgem" id-da-sala="${data.nossa_sala}" onclick="entrar_na_sala(this)">
                    <div class="imagem" id="imagem_amigo_chat">
                        ${data.imagem}

                        <span class="online-ponto"></span>
                    </div>
                    <div class="conteudo">
                        <p class="nome-usuario" id="nome_amigo_chat">${data.nome}</p>
                        <p class="recente ${remover_espasso_classe}" id="recente"></p>
                    </div>
                    <div class="horas">
                        <span class="notificar-menssagem-usuario">${data.maior}</span>
                        <p class="${data_user_MY}"></p>
                    </div>
                    <b style="display: none;" id="nossa_sala">${data.nossa_sala}</b>
                    <b style="display: none;" id="telefone_amigo_chat"> ${data.telefone}</b>
                    <b style="display: none;" id="identificador"> ${data.last_identify}</b>
                </div>

    `
    conteiner_menssagem.innerHTML += dados



})

// arquivo upload
function ler(){
    let input = document.getElementById("foto")
    let obter_input = input.files[0]
    let MY_IP = document.getElementById("MY_IP").innerHTML
    if(!obter_input){
        alert("porfavor , selecione um arquivo primeiro")
        return;
    }
    let ler_arquivo = new FileReader()
    ler_arquivo.onload = (evento)=>{

        let arquivo_em_binario = evento.target.result;
        socket.emit("upload_file",{

            foto: obter_input.name,
            data: arquivo_em_binario,
            MY_IP:MY_IP


        })
    }
    ler_arquivo.readAsArrayBuffer(obter_input)

    
}
socket.on("salvo",(data)=>{

    let imagem_menu_top_box_menu_usuario = document.querySelector(".imagem-menu-top-box-menu-usuario")
    let imagens = document.querySelector(".imagem")
    let img = document.createElement("img")
    imagem = `<img src="${data.texto}" alt="">`
    let MY_IP = document.getElementById("MY_IP").innerHTML

    img.src = `${data.texto}`
    imagem_menu_top_box_menu_usuario.innerHTML = ""
    imagem.innerHTML = ""
    imagem_menu_top_box_menu_usuario.appendChild(img)
    socket.emit("salvar",{

        coluna:"imagem",
        imagem:imagem,
        MY_IP:MY_IP
        
    })


})

// inicio da logica de exibição do widget da notificação
function verifição(){

    let notificar_quantidade = document.querySelector(".notificar_quantidade")
    if (Number(notificar_quantidade.innerHTML)>=9){
        notificar_quantidade.style.display = "flex"
        notificar_quantidade.innerHTML = "+9"
    }
    if(Number(notificar_quantidade.innerHTML) >= 1){
        notificar_quantidade.style.display = "flex"
        notificar_quantidade.style.backgroundColor = "red"
    }
    else{
        notificar_quantidade.style.display = "none"
    }

}
verifição()

// fim da logica da exibição do widget da notificação

socket.on("notificação_apagada",()=>{

    let notificar_quantidade = document.querySelector(".notificar_quantidade")
    notificar_quantidade.style.display = "none"

})

socket.on("texto_registro",(data)=>{
    let adicionar_amigo_conteinter = document.querySelector(".adicionar-amigo")
    let MY_IP = document.getElementById("MY_IP").innerHTML
    // alert(data.telefone)
    dados_amigo = `
    
                    <div class="dados-adicionar-amigo">
                     <div class="imagem-adicionar-amigo" id="imagem_perfil_add">${data.inicial}</div>
                     <div class="conteudo-adicionar-amigo">
                        <b id="nome_amigo">${data.nome}</b> <b id="telefone_amigo" style="display: none;">${data.telefone}</b>
                        <!-- inicio do configuração do btn -->

                        <div class="btn-conteiner-adionar">
                            <button onclick="add_amigo(this)" type="button" class="button">
                                    <span class="fold"></span>

                                    <div class="points_wrapper">
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                    </div>

                                    <span class="inner">
                                        <svg
                                        class="icon"
                                        fill="none"
                                        stroke="currentColor"
                                        viewBox="0 0 24 24"
                                        xmlns="http://www.w3.org/2000/svg"
                                        stroke-linecap="round"
                                        stroke-linejoin="round"
                                        stroke-width="2.5"
                                        >
                                        <polyline points="13.18 1.37 13.18 9.64 21.45 9.64 10.82 22.63 10.82 14.36 2.55 14.36 13.18 1.37"></polyline>
                                        </svg>
                                        Adicionar
                                    </span>
                            </button>
                            <button type="button" class="button">
                                    <span class="fold"></span>

                                    <div class="points_wrapper">
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                        <i class="point"></i>
                                    </div>

                                    <span class="inner">
                                        <svg
                                        class="icon"
                                        fill="none"
                                        stroke="currentColor"
                                        viewBox="0 0 24 24"
                                        xmlns="http://www.w3.org/2000/svg"
                                        stroke-linecap="round"
                                        stroke-linejoin="round"
                                        stroke-width="2.5"
                                        >
                                        <polyline points="13.18 1.37 13.18 9.64 21.45 9.64 10.82 22.63 10.82 14.36 2.55 14.36 13.18 1.37"></polyline>
                                        </svg>
                                        Perfil
                                    </span>
                            </button>
                        </div>
                        
                        <!-- fim da configuração do btn -->
                     </div>
                </div>

    
    `
    adicionar_amigo_conteinter.innerHTML+=dados_amigo
    socket.emit("notificar_All")
    
})
socket.on("user_add",(data)=>{

    let notificar_all = document.querySelector(".notificar_all")
    notificar_all.innerHTML = data.quantidade
    if(Number(notificar_all.innerHTML)>=9){
        notificar_all.innerHTML = "+9"
        notificar_all.style.display="flex"
    }
    else if (Number(notificar_all.innerHTML)>0){
        notificar_all.style.display="flex"
    }
    else{
        notificar_all.style.display = "none"
    }

})
socket.on("apagar_new_user_quantidade",()=>{
    let notificar_all = document.querySelector(".notificar_all")
    notificar_all.style.display = "none"
})

// #------------------------------------------------------------------------------------------------

function entrar_na_sala(amigoADD){
    // ---------------------------------------------------------------
    const meu_amigo = amigoADD.closest(".dados-conteiner-menssgem")
    const imagem_dele = meu_amigo.querySelector("#imagem_amigo_chat")
    const nome_dele = meu_amigo.querySelector("#nome_amigo_chat")
    const nossa_sala = meu_amigo.querySelector("#nossa_sala")
    const telefone_amigo_chat = meu_amigo.querySelector("#telefone_amigo_chat")
    const estado = document.getElementById("estado")
    const estado_usuario_chat = document.getElementById("estado-usuario-chat")
    const MY_IP = document.getElementById("MY_IP").innerHTML
    const identificador = meu_amigo.querySelector("#identificador")
    const notificar_menssagem_usuario = meu_amigo.querySelector(".notificar-menssagem-usuario")
    
    if(notificar_menssagem_usuario){

        notificar_menssagem_usuario.innerHTML = "0"
        if(notificar_menssagem_usuario.innerText.trim() === "0"){
            notificar_menssagem_usuario.style.display = "none"
      
    }
    

    }
    
    // ---------------------------------------------------------------------
    const imagem_menu_box2 = document.querySelector(".imagem-menu-box2")
    const nome_amigo_chat_destinatario = document.querySelector("#nome_amigo_chat_destinatario")
    const numero_destinatario = document.querySelector("#numero_destinatario")
    const nossa_sala_chat_amigo = document.getElementById("nossa_sala_chat_amigo")
    const ID_USUARIO_CHAT = document.getElementById("ID_USUARIO_CHAT")
    if (window.innerWidth > 700){
        socket.emit("sair_da_sala",{MY_IP:MY_IP,nossa_sala_chat_amigo:nossa_sala_chat_amigo.innerHTML})
    }
    
    imagem_menu_box2.innerHTML = imagem_dele.innerHTML
    nome_amigo_chat_destinatario.innerHTML = nome_dele.innerHTML
    numero_destinatario.innerHTML = telefone_amigo_chat.innerHTML
    nossa_sala_chat_amigo.innerHTML = nossa_sala.innerHTML
    ID_USUARIO_CHAT.innerHTML = identificador.innerHTML


    
    if (window.innerWidth<=700){
            document.querySelector(".box2").style.display = "block"
            document.querySelector(".box1").style.display = "none"
    } 
    
    socket.emit("activo",{
        sala:nossa_sala.innerHTML,
        telefone_amigo_chat:telefone_amigo_chat.innerHTML,
        MY_IP:MY_IP
    })


    const inicio_chat = document.querySelector(".inicio-chat").style.display = "none"
    
}




function enviar_menssagem(){

    let input = document.getElementById("enviar").value
    let mensagens = document.getElementById("enviar").value
    let my_telefone = document.getElementById("MY_IP").innerHTML
    let ID_USUARIO_CHAT = document.getElementById("ID_USUARIO_CHAT").innerHTML
    let numero_destinatario = document.getElementById("numero_destinatario").innerHTML
    let tipo = document.getElementById("tipo").innerHTML
    let estra = document.getElementById("estra").innerHTML
    
    let user_mim = `
    
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" fill="currentColor" class="bi bi-check" viewBox="0 0 16 16">
                <path d="M10.97 4.97a.75.75 0 0 1 1.07 1.05l-3.99 4.99a.75.75 0 0 1-1.08.02L4.324 8.384a.75.75 0 1 1 1.06-1.06l2.094 2.093 3.473-4.425z"/>
                </svg>
    
    `
    let data = "12:00"
    let nossa_sala_chat = document.getElementById("nossa_sala_chat_amigo").innerHTML
    if(mensagens!==" " && mensagens !=="" && mensagens){

        socket.emit("send_menssage",{
        mensagens:mensagens,
        my_telefone:my_telefone,
        user_mim:user_mim,
        data:data,
        nossa_sala_chat:nossa_sala_chat,
        numero_destinatario:numero_destinatario,
        ID_USUARIO_CHAT:ID_USUARIO_CHAT,
        tipo:tipo,
        estra:estra
    })
    socket.emit("destino",{telefone_amigo:numero_destinatario})
    mensagens.value = "claudio avelino"
    socket.emit("tirar_loading", { 
                nossa_sala: nossa_sala_chat,
                numero_destinatario:document.getElementById("MY_IP").innerHTML
    });

     entrada()


    }
    else{
        alert("tens que digitar a sua menssagem")
    }


    
    
}
function enviar_menssagem_rapida(menssagem__rapida){
    
    let input = document.getElementById("enviar").value
    let menssagem_rapida = menssagem__rapida
    let mensagens = menssagem_rapida.querySelector("#menssagem_rapida").innerHTML
    let my_telefone = document.getElementById("MY_IP").innerHTML
    let ID_USUARIO_CHAT = document.getElementById("ID_USUARIO_CHAT").innerHTML
    let numero_destinatario = document.getElementById("numero_destinatario").innerHTML
    let tipo = document.getElementById("tipo").innerHTML
    let estra = document.getElementById("estra").innerHTML
    let user_mim = `
    
                <svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" fill="currentColor" class="bi bi-check" viewBox="0 0 16 16">
                <path d="M10.97 4.97a.75.75 0 0 1 1.07 1.05l-3.99 4.99a.75.75 0 0 1-1.08.02L4.324 8.384a.75.75 0 1 1 1.06-1.06l2.094 2.093 3.473-4.425z"/>
                </svg>
    
    `
    let data = "12:00"
    let nossa_sala_chat = document.getElementById("nossa_sala_chat_amigo").innerHTML

        socket.emit("send_menssage",{
        mensagens:mensagens,
        my_telefone:my_telefone,
        user_mim:user_mim,
        data:data,
        nossa_sala_chat:nossa_sala_chat,
        numero_destinatario:numero_destinatario,
        ID_USUARIO_CHAT:ID_USUARIO_CHAT,
        tipo:tipo,
        estra:estra
    })
    socket.emit("destino",{telefone_amigo:numero_destinatario})
    mensagens.value = "claudio avelino"
    socket.emit("tirar_loading", { 
                nossa_sala: nossa_sala_chat,
                numero_destinatario:document.getElementById("MY_IP").innerHTML
    });

     entrada()



}
socket.on("room", (dados)=>{

    let telefone = dados.telefone;
    let mensagem = dados.mensagem;
    let user_mim = dados.user_mim;
    let data     = dados.datas;
    let nossa_sala_chat = dados.nossa_sala_chat
    let tipo = dados.tipo
    let estra = dados.estra
    let ID = dados.ID
    let ID_USUARIO_CHAT = dados.ID_USUARIO_CHAT
    let datas  = dados.data 
   
   
    let MY_IP = document.getElementById("MY_IP").innerHTML
    let notificar_menssagem_usuario = document.querySelector(".notificar-menssagem-usuario")
    let nossa_sala_chat_amigo = document.getElementById("nossa_sala_chat_amigo").innerHTML
    let novo_valor_da_notificação = dados.novo_valor_da_notificação
    let g = `.sala_msg_${ID_USUARIO_CHAT}_recente`.trim()
    let f = g.replaceAll(" ","")
    let dados_recente = document.querySelector(f)
    if(dados_recente){
       dados_recente = document.querySelector(f).innerHTML = mensagem
    }
    else{
        console.log("nenhuma classe encontrada")
    }
    
    let seletor_recente= document.querySelector(".recente")
    let r =  seletor_recente.classList.item(1)
    let dados_data = `.data_${ID_USUARIO_CHAT}_data`.replaceAll(" ","")
    let data__data = document.querySelector(dados_data)
    if(data__data){
        data__data = document.querySelector(dados_data).innerHTML = datas
    }
    else{
        console.log("nenhuma classe selecionada")
    }

    // alert(r)
    
    socket.emit("notificar_user_sms",{IP_AMIGO:MY_IP})

    let usuario_activo = document.getElementById("usuario-activo")
    
    const conteiner_mensagem_box2 = document.querySelector(".conteiner-menssagem-box2")
    if (nossa_sala_chat_amigo === nossa_sala_chat){

                    if(telefone === MY_IP){
                       if(tipo === "responder"){
                               
                                    dados_usuario_send =  `
            
                                    <div class="mim ID_${ID}_MSG"  ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">
                                        <div class="responder-mim">
                                            <li class="dados-responder-mim">
                                                <span class="tM">${estra}</span>
                                            </li>
                                        </div>
                                        <div class="texto-mim ID_${ID}_ID" ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">${mensagem}</div>
                                        <span style="display:none" id="ID_MENSSAGEM_IP">${ID}</span>
                                        <div class="data-texto-mim">${data} ${user_mim}</div>
                                    </div>
                                    
                                    `
                                    conteiner_mensagem_box2.innerHTML+=dados_usuario_send
                       }
                       else if (tipo === "normal"){
                        dados_usuario_send = `
                        
                            <div class="mim ID_${ID}_MSG" ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">
                                <div class="texto-mim ID_${ID}_ID" ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">${mensagem}</div>
                                <span style="display:none" id="ID_MENSSAGEM_IP">${ID}</span>
                                <div class="data-texto-mim">${data} ${user_mim}</div>
                            </div>
                        `
                        conteiner_mensagem_box2.innerHTML+=dados_usuario_send
                       }
                       else if (tipo === "Editar"){
                        const ID_MENSSAGEM_IP_ID = document.getElementById("ID_MENSSAGEM_IP_ID").innerHTML
                        const nossa_sala_chat_amigo = document.getElementById("nossa_sala_chat_amigo").innerHTML
                        const enviar = document.getElementById("enviar").value = mensagem
                        socket.emit("Editar_menssagem",{ID_MENSSAGEM_IP_ID:ID_MENSSAGEM_IP_ID,nossa_sala_chat_amigo:nossa_sala_chat_amigo,enviar:enviar})

                       }
                        

            }
            else{
                
                if(tipo === "responder"){
                            dados_usuario_send =  `
            
                                    <div class="ele ID_${ID}_MSG"  ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">
                                        <div class="responder-ele">
                                            <li class="dados-responder-ele">
                                                <span class="tM">${estra}</span>
                                            </li>
                                        </div>
                                        <div class="texto-ele ID_${ID}_ID" ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">${mensagem}</div>
                                        <span style="display:none" id="ID_MENSSAGEM_IP">${ID}</span>
                                        <div class="data-texto-ele">${data} ${user_mim}</div>
                                    </div>

                                    `
                               
                                    conteiner_mensagem_box2.innerHTML+=dados_usuario_send

                }
                else if(tipo === "normal"){
                            dados_usuario_send =  `
            
                            <div class="ele ID_${ID}_MSG" ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">
                                <div class="texto-ele ID_${ID}_ID" ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">${mensagem}</div>
                                <span style="display:none" id="ID_MENSSAGEM_IP">${ID}</span>
                                <div class="data-texto-ele">${data}</div>
                            </div>
            
            `
                conteiner_mensagem_box2.innerHTML+=dados_usuario_send
            }
            else if(tipo === "Editar"){
                        const ID_MENSSAGEM_IP_ID = document.getElementById("ID_MENSSAGEM_IP_ID").innerHTML
                        const nossa_sala_chat_amigo = document.getElementById("nossa_sala_chat_amigo").innerHTML
                        const enviar = document.getElementById("enviar").value = mensagem
                        socket.emit("Editar_menssagem",{ID_MENSSAGEM_IP_ID:ID_MENSSAGEM_IP_ID,nossa_sala_chat_amigo:nossa_sala_chat_amigo,enviar:enviar})

            }

                
            }
            
            conteiner_mensagem_box2.scrollTop = conteiner_mensagem_box2.scrollHeight


    }


    const tipo_ = document.getElementById("tipo").innerHTML = "normal"
    const estra_ = document.getElementById("estra").innerHTML = "normal"
    const responder_menssagem = document.querySelector(".responder_menssagem")
    responder_menssagem.style.display = "none"

})


// -----------------------------------------------------------------------------------------------------

// -------------------------------------------------------------------------------------------------------
socket.on("lista_menssagem",(data)=>{
    const conteiner_mensagem_box2 = document.querySelector(".conteiner-menssagem-box2")
    const inicio_chat = document.querySelector(".inicio-chat").style.display = "none"
    const estado = document.getElementById("estado-usuario-chat")
    const usuario_activo = document.getElementById("usuario-activo")
    const notificar_menssagem_usuario = document.querySelector(".notificar-menssagem-usuario")
    const novo_valor_da_notificação = data.novo_valor_da_notificação 
    const recente = document.getElementById("recente")
    
    

    conteiner_mensagem_box2.innerHTML = ""
    obter = data.obter
    vetor = []
    for (x in obter){
        // console.log(obter[x])
        vetor = obter[x]  

            const MY_IP = document.querySelector("#MY_IP").innerHTML
            
            
    
            if (MY_IP === vetor[1]){
                if(vetor[5] !=="normal"){
                   
                dados_usuario_send = `
                
                                
                                <div class="mim ID_${vetor[0]}_MSG"  ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">
                                        <div class="responder-mim">
                                            <li class="dados-responder-mim">
                                                <span class="tM">${vetor[6]}</span>
                                            </li>
                                        </div>
                                        <div class="texto-mim ID_${vetor[0]}_ID">${vetor[2]}</div>
                                        <span style="display:none" id="ID_MENSSAGEM_IP">${vetor[0]}</span>
                                        <div class="data-texto-mim">${vetor[4]} ${vetor[3]}</div>
                                </div>

                
                `
                
                }
                else{
                        dados_usuario_send =  `
            
                        <div class="mim ID_${vetor[0]}_MSG"  ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">
                            <div class="texto-mim ID_${vetor[0]}_ID">${vetor[2]}</div>
                            <span style="display:none" id="ID_MENSSAGEM_IP">${vetor[0]}</span>
                            <div class="data-texto-mim">${vetor[4]} ${vetor[3]}</div>
                        </div>

                `
                }

                if(notificar_menssagem_usuario){

                        if(notificar_menssagem_usuario.innerHTML!=="0"){
                        notificar_menssagem_usuario.style.display = "flex"
                        }
                        else{
                            notificar_menssagem_usuario.style.display = "none"
                        }

                }

            estado.innerHTML = data.fim_estado_usuario
            usuario_activo.innerHTML = data.usuario_activo
            if(estado.innerHTML === "Offline"){
                 document.querySelector(".cor_estado").style.color = "red"
            }
            else{
                document.querySelector(".cor_estado").style.color = "#10b948"
            }
            }
            else{
                if(vetor[5] !== "normal"){
                    
                    dados_usuario_send = `
                    
                                    <div class="ele ID_${vetor[0]}_MSG"  ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">
                                        <div class="responder-ele">
                                            <li class="dados-responder-ele">
                                                <span class="tM">${vetor[6]}</span>
                                            </li>
                                        </div>
                                        <div class="texto-ele ID_${vetor[0]}_ID">${vetor[2]}</div>
                                        <span style="display:none" id="ID_MENSSAGEM_IP">${vetor[0]}</span>
                                        <div class="data-texto-ele">${vetor[4]}</div>
                                    </div>

                    `

                }
                else{
                            dados_usuario_send =  `
            
                        <div class="ele ID_${vetor[0]}_MSG"  ondblclick="selecionar_menssagem(this)" onclick="tirar_seleção(this)">
                            <div class="texto-ele ID_${vetor[0]}_ID">${vetor[2]}</div>
                            <span style="display:none" id="ID_MENSSAGEM_IP">${vetor[0]}</span>
                            <div class="data-texto-ele">${vetor[4]}</div>
                        </div>

            
            `                    
                }

            }
        
            conteiner_mensagem_box2.innerHTML+=dados_usuario_send
            conteiner_mensagem_box2.scrollTop = conteiner_mensagem_box2.scrollHeight

            
              
    }


    
})
function voltar_usuario(){

    let box1 = document.querySelector(".box1")
    let box2 = document.querySelector(".box2")
    let MY_IP = document.getElementById("MY_IP").innerHTML
    let nossa_sala_chat_amigo = document.getElementById("nossa_sala_chat_amigo").innerHTML

    if (window.innerWidth <= 700){
        box1.style.display = "block"
        box2.style.display = "none"
        socket.emit("sair_da_sala",{MY_IP:MY_IP,nossa_sala_chat_amigo:nossa_sala_chat_amigo})

    }
    else{
        socket.emit("sair_da_sala",{MY_IP:MY_IP,nossa_sala_chat_amigo:nossa_sala_chat_amigo})
    
    }


}
function sair_da_sala(){

    let MY_IP = document.getElementById("MY_IP").innerHTML
    let nossa_sala_chat_amigo = document.getElementById("nossa_sala_chat_amigo").innerHTML
    socket.emit("sair_da_sala",{MY_IP:MY_IP,nossa_sala_chat_amigo:nossa_sala_chat_amigo})


}
let input_escrever = document.getElementById("enviar");
let typingTimeout = null;
let isTyping = false;

input_escrever.addEventListener("input", () => {
    const valor_input = input_escrever.value.trim();
    let nossa_sala_chat = document.getElementById("nossa_sala_chat_amigo").innerHTML;
    let my_telefone = document.getElementById("MY_IP").innerHTML;
    let  estado_usuario_chat = document.getElementById("estado-usuario-chat").innerHTML

    
    if (valor_input.length > 0) {
        // Se ainda não estava em modo "digitando"
        if (!isTyping) {
            isTyping = true;

            let menssagem = `
                <div class="ele sair digitando-msg" id="indicador-digitando">
                    <div class="loading-ele">
                        <section class="dots-container">
                            <div class="dot"></div>
                            <div class="dot"></div>
                            <div class="dot"></div>
                        </section>
                    </div>
                </div>
            `;

            socket.emit("escrevendo", {
                nossa_sala: nossa_sala_chat,
                menssagem: menssagem,
                numero_destinatario: my_telefone,
                estado_usuario_chat:"Escrevendo..."

            });
        }

  
        clearTimeout(typingTimeout);
        typingTimeout = setTimeout(() => {
           
            if (isTyping) {
                isTyping = false;
                
                socket.emit("tirar_loading", { nossa_sala: nossa_sala_chat,numero_destinatario:document.getElementById("MY_IP").innerHTML });
            }
        }, 3000); 
    } 
    else {
        
        clearTimeout(typingTimeout);
        if (isTyping) {
            isTyping = false;
            socket.emit("tirar_loading", { 
                nossa_sala: nossa_sala_chat,
                numero_destinatario:document.getElementById("MY_IP").innerHTML
            });
        }
    }
});




socket.on("usuario_escrevendo",(data)=>{
    const conteiner_mensagem_box2 = document.querySelector(".conteiner-menssagem-box2");
    

    let indicadorExistente = document.getElementById("indicador-digitando");
    let numero_destinatario = document.getElementById("numero_destinatario").innerHTML
    let estado_usuario_chat = document.getElementById("estado-usuario-chat")
    let MY_IP = document.getElementById("MY_IP").innerHTML
    if (Number(data.numero_destinatario) !== Number(MY_IP)){
        if (!indicadorExistente) {
          
            conteiner_mensagem_box2.innerHTML += data.menssagem;
            estado_usuario_chat.innerHTML = data.estado_usuario_chat
        } else {
          
            indicadorExistente.style.display = 'block';
        }
    }

    conteiner_mensagem_box2.scrollTop = conteiner_mensagem_box2.scrollHeight;
});


socket.on("out_write",(data)=>{
    numero_destinatario = data.numero_destinatario
    let MY_IP = document.getElementById("MY_IP").innerHTML
    let estado_usuario_chat = document.getElementById("estado-usuario-chat")
    if (Number(numero_destinatario)!== Number(MY_IP)){
        
        const indicador = document.getElementById("indicador-digitando");
        
        
        if (indicador) {
            
            indicador.remove(); 
            estado_usuario_chat.innerHTML = "Online agora"

        }
        }

});

function entrada(){

    let enviar_sms = document.getElementById("enviar").value = ""
}

socket.on("usuario_online",(data)=>{

    let MY_IP1 = document.getElementById("MY_IP").innerHTML
    let estado = document.getElementById("estado").innerHTML
    let online = document.querySelector(".online")
    if(Number(MY_IP1) === Number(data.MY_IP)){
        estado.innerHTML = data.online
        online.style.color = "#10b948"
    }

})
let notificar_menssagem_usuario = document.querySelector(".notificar-menssagem-usuario")

if(notificar_menssagem_usuario){
    if (notificar_menssagem_usuario.innerHTML === "0"){
        notificar_menssagem_usuario.style.display = "none"
    }
    else{
        notificar_menssagem_usuario.style.display = "flex"
    }

}

// socket.on("actualizar_notificação",(data)=>{

//     novo_valor_da_notificação = data.novo_valor
//     notificar_menssagem_usuario.innerHTML = novo_valor
//     if(notificar_menssagem_usuario.innerHTML!=="0"){
//         notificar_menssagem_usuario.style.display = "flex"
//     }
//     else{
//         notificar_menssagem_usuario.style.display = "none"
//     }


// })


socket.on("identificar_sala",(data)=>{
    

    const nossa_sala = data.texto
    const last_identify_HE = data.last_identify_HE
    const ID_USUARIO_CHAT = data.ID_USUARIO_CHAT
    const last_ID = data.last_ID
    
    const data_menssagem = data.data
    const mensagem = data.mensagem
    const classe_menssagem_recente = `.sala_msg_${last_identify_HE}_recente`.replaceAll(" ","")
    const menssagem_recente = document.querySelector(classe_menssagem_recente).innerHTML = mensagem
    const classe_data = `.data_${last_ID}_data`.replaceAll(" ","")
    console.log(classe_data)
    const data_ID_data = document.querySelector(classe_data)
    if(data_ID_data){
        data_ID_data.innerHTML = data_menssagem
    }
    
    const MY_IP = data.MY_IP
    const MY_IP_remitente = document.getElementById("MY_IP").innerHTML
    if(MY_IP !== MY_IP_remitente){
        const friendListItem = document.querySelector(`[id-da-sala="${nossa_sala}"]`);
        const notificar_menssagem_usuario = friendListItem.querySelector(".notificar-menssagem-usuario")
        if (friendListItem){
        if(notificar_menssagem_usuario){
        let conteudo_notificar = parseInt(notificar_menssagem_usuario.textContent || 0)
            notificar_menssagem_usuario.textContent = conteudo_notificar + 1
            notificar_menssagem_usuario.style.display = "flex"
            
        }   
        }

    }


})

const dados_conteiner_menssgem = document.querySelectorAll(".dados-conteiner-menssgem");
let quantidade = dados_conteiner_menssgem.length;

for (let y = 0; y < quantidade; y++) {
    
    let conteiner_atual = dados_conteiner_menssgem[y]; 
    
    let notificar_usuario_elementos = conteiner_atual.querySelectorAll(".notificar-menssagem-usuario");

    
    let total_notificacoes = notificar_usuario_elementos.length;

    for (let x = 0; x < total_notificacoes; x++) {
    
        let elemento_notificacao = notificar_usuario_elementos[x];

        
        if (elemento_notificacao.innerText.trim() !== "0") {
            
            elemento_notificacao.style.display = "flex";
        } else {
           
            elemento_notificacao.style.display = "none";
        } 
    }
}

// function sair_char(){
//    if(window.innerWidth > 700){
//         voltar_usuario()
//    }
   
// }





document.addEventListener('DOMContentLoaded', function() {
    const textarea = document.querySelector('.box-send-menssage textarea');

    function autoResize() {
        textarea.style.height = 'auto'; 
        textarea.style.height = textarea.scrollHeight + 'px';
    
    }


    textarea.addEventListener('input', autoResize);

    autoResize(); 
});

function add_msg_fast(){
    let nova_menssagem_rapida = document.getElementById("nova_menssagem_rapida").value
    let MY_IP = document.getElementById("MY_IP").innerHTML
    socket.emit("add_new_msg_fast",{
        MY_IP:MY_IP,
        nova_menssagem_rapida:nova_menssagem_rapida
    
    })

}

socket.on("fast-msg",(data)=>{

    const menssagens_rapidas = document.querySelector(".menssagens-rapidas")
    const remover_menssagens_rapidas = document.querySelector(".remover-menssagens-rapidas")
    const nova_menssagem_rapida = `
                <div class="msg-fast remove_new_${data.texto2}_fast_menssage" onclick="enviar_menssagem_rapida(this)"><li id="menssagem_rapida">${data.texto}</li></div>
                        `
    const nova_menssagem_para_remover = `
                    <div class="dados-remover remover_${data.texto2}_remover">
                        <li class="msg-remove">${data.texto}</li>
                        <li class="icone-remove" onclick="remover_menssagem_rapida(this)">
                            <svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" fill="currentColor" class="bi bi-trash" viewBox="0 0 16 16">
                            <path d="M5.5 5.5A.5.5 0 0 1 6 6v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m2.5 0a.5.5 0 0 1 .5.5v6a.5.5 0 0 1-1 0V6a.5.5 0 0 1 .5-.5m3 .5a.5.5 0 0 0-1 0v6a.5.5 0 0 0 1 0z"/>
                            <path d="M14.5 3a1 1 0 0 1-1 1H13v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V4h-.5a1 1 0 0 1-1-1V2a1 1 0 0 1 1-1H6a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1h3.5a1 1 0 0 1 1 1zM4.118 4 4 4.059V13a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1V4.059L11.882 4zM2.5 3h11V2h-11z"/>
                            </svg> <span style="display: none;" id="ID_MENSSAGEM">${data.texto2}</span>
                        </li>
                    </div>

                    `
    menssagens_rapidas.innerHTML += nova_menssagem_rapida
    remover_menssagens_rapidas.innerHTML += nova_menssagem_para_remover
    entrada2()
    


})
function entrada2(){

    let enviar_sms = document.getElementById("nova_menssagem_rapida").value = ""
}
function remover_menssagem_rapida(remover){
    const remove = remover;
    const ID_MENSSAGEM = remove.querySelector("#ID_MENSSAGEM").innerHTML
    const MY_IP = document.getElementById("MY_IP").innerHTML

    socket.emit("remover_nova_menssagem",{
        ID_MENSSAGEM:ID_MENSSAGEM,
        MY_IP:MY_IP
    })
    const deletar_elemento = document.querySelector(`.remover_${ID_MENSSAGEM}_remover`)
    const remove_new_fast_menssage = document.querySelector(`.remove_new_${ID_MENSSAGEM}_fast_menssage`)
    deletar_elemento.remove()
    remove_new_fast_menssage.remove()
}

function add_new_menssage_fast(){

    let adcionar_menssagem_rapida = document.querySelector(".adcionar-menssagem-rapida")
    adcionar_menssagem_rapida.style.display = "flex"

}
function remove_new_menssage_fast(){
    let remover_menssagens_rapidas = document.querySelector(".remover-menssagens-rapidas")
    remover_menssagens_rapidas.style.display = "list-item"
}
function voltar_add_new_menssage_fast(){

    let adcionar_menssagem_rapida = document.querySelector(".adcionar-menssagem-rapida")
    adcionar_menssagem_rapida.style.display = "none"
    let remover_menssagens_rapidas = document.querySelector(".remover-menssagens-rapidas")
    remover_menssagens_rapidas.style.display = "none"

}
function sair_remove(){
    let remover_menssagens_rapidas = document.querySelector(".remover-menssagens-rapidas")
    remover_menssagens_rapidas.style.display = "none"
}

function selecionar_menssagem(selecionar){
    
    
    const seleciona = selecionar;
    const classe = seleciona.classList.item(0)
    dados = `.texto-${classe}`
    
    const ID_MENSSAGEM_IP = seleciona.querySelector("#ID_MENSSAGEM_IP")
    seleciona.classList.add("selecionar")
    const menu_da_menssagem = document.querySelector(".menu-da-menssagem")
    const txt = seleciona.querySelector(dados)
    
    const ID_MENSSAGEM_IP_ID = document.getElementById("ID_MENSSAGEM_IP_ID")
    ID_MENSSAGEM_IP_ID.innerHTML = ID_MENSSAGEM_IP.innerHTML
    menu_da_menssagem.style.display = "flex"
    const estra = document.getElementById("estra").innerHTML = txt.innerHTML
    const obter_menssagem_selecionado = document.getElementById("obter_menssagem_selecionado")
    obter_menssagem_selecionado.innerHTML = txt.innerHTML
    
    if (dados === ".texto-ele"){

        document.querySelector(".Editar").style.display = "none"
        document.querySelector(".Eliminar").style.display = "none"

    }
    else{
        document.querySelector(".Editar").style.display = "flex"
        document.querySelector(".Eliminar").style.display = "flex"
    }


}
function tirar_seleção(not_seleção){
    const tipo = document.getElementById("tipo").innerHTML = "normal"
    tirar_selecionado = not_seleção;
    tirar_selecionado.classList.remove("selecionar")
    const menu_da_menssagem = document.querySelector(".menu-da-menssagem")
    menu_da_menssagem.style.display = "none"
    const responder_menssagem = document.querySelector(".responder_menssagem")
    responder_menssagem.style.display = "none"
    const obter_menssagem_selecionado = document.getElementById("obter_menssagem_selecionado")
    obter_menssagem_selecionado.innerHTML = "normal"

}

function responder(){
    const tipo = document.getElementById("tipo").innerHTML = "responder"
    const responder_menssagem = document.querySelector(".responder_menssagem")
    responder_menssagem.style.display = "flex"
    const menu_da_menssagem = document.querySelector(".menu-da-menssagem")
    menu_da_menssagem.style.display = "none"
    let seleção = document.querySelector(".selecionar")
    seleção.classList.remove("selecionar")

    
}
function Editar(){
    const tipo = document.getElementById("tipo").innerHTML = "Editar"
    const menu_da_menssagem = document.querySelector(".menu-da-menssagem")
    menu_da_menssagem.style.display = "none"
    const responder_menssagem = document.querySelector(".responder_menssagem")
    responder_menssagem.style.display = "flex"
    const ID_MENSSAGEM_IP_ID = document.getElementById("ID_MENSSAGEM_IP_ID").innerHTML
    const nossa_sala = document.getElementById("nossa_sala_chat_amigo").innerHTML
    const obter_menssagem_selecionado = document.getElementById("obter_menssagem_selecionado")
    const enviar = document.getElementById("enviar")
    enviar.value = obter_menssagem_selecionado.innerHTML
    const selecionar = document.querySelector(".selecionar")
    selecionar.classList.remove("selecionar")
    socket.emit("editar_menssagem",{ID_MENSSAGEM_IP_ID:ID_MENSSAGEM_IP_ID,nossa_sala:nossa_sala})
    
}
function Eliminar(){
    const tipo = document.getElementById("tipo").innerHTML = "Eliminar"
    const menu_da_menssagem = document.querySelector(".menu-da-menssagem")
    menu_da_menssagem.style.display = "none"
    const caxa_de_dialogo = document.querySelector(".caxa_de_dialogo")
    caxa_de_dialogo.style.display = "flex"

}
function nao(){
    const tipo = document.getElementById("tipo").innerHTML = "normal"
    const caxa_de_dialogo = document.querySelector(".caxa_de_dialogo")
    caxa_de_dialogo.style.display = "none"
    const selecionar = document.querySelector(".selecionar")
    selecionar.classList.remove("selecionar")

}
function sim(){
        const ID_MENSSAGEM_IP_ID = document.getElementById("ID_MENSSAGEM_IP_ID").innerHTML
        const nossa_sala = document.getElementById("nossa_sala_chat_amigo").innerHTML
        const caxa_de_dialogo = document.querySelector(".caxa_de_dialogo")
        caxa_de_dialogo.style.display = "none"
        const tipo = document.getElementById("tipo").innerHTML = "normal"
        socket.emit("Eliminar_menssagem",{ID_MENSSAGEM_IP_ID:ID_MENSSAGEM_IP_ID,nossa_sala:nossa_sala})
  
}

// imoge

const picker = document.querySelector('emoji-picker');
const input = document.getElementById('enviar');
const trigger = document.getElementById('emoji-trigger');

// 1. Mostrar/Esconder o seletor
trigger.addEventListener('click', () => {
    picker.style.display = picker.style.display === 'none' ? 'block' : 'none';
});

// 2. Inserir o emoji no campo de texto
picker.addEventListener('emoji-click', event => {
    // Insere o emoji na posição atual do cursor (ou no final)
    input.value += event.detail.unicode; 
    picker.style.display = 'flex'; // Esconde após a seleção
});

function plantaforma(){
    MY_IP = document.getElementById("MY_IP").innerHTML
    const input_MY_IP = document.createElement("input")
    const input_IMAGE = document.createElement("input")
    const MY_IMAGE = document.getElementById("imagem_usuario").innerHTML
    const formulario = document.createElement("form")
    input_MY_IP.value = MY_IP
    input_MY_IP.name = "MY_IP"
    input_MY_IP.type = "text"
    input_IMAGE.value = MY_IMAGE
    input_IMAGE.name = "input_IMAGE"
    formulario.method = "post"
    formulario.action = "/plantaforma"
    formulario.appendChild(input_MY_IP)
    document.body.appendChild(formulario)
    formulario.submit()
    document.body.removeChild(formulario)


    
}
socket.on("actualizar_menssagem",(data)=>{

    const ID = data.ID
    const dados = `.ID_${ID}_ID`
    const menssagem = data.menssagem
    ID_MENSSAGEM_ACTUALIZAR = document.querySelector(dados)
    ID_MENSSAGEM_ACTUALIZAR.innerHTML = menssagem



})
socket.on("menssagem_eliminada",(data)=>{

        const ID = data.ID
        const dados = `.ID_${ID}_MSG`
        const ID_MENSSAGEM_ELIMINAR = document.querySelector(dados)
        ID_MENSSAGEM_ELIMINAR.remove()


})
if(window.innerWidth < 700){

    let inicio_chat = document.querySelector(".inicio-chat").style.display = "none"

}
if(window.innerWidth < 360){

    let inicio_chat = document.querySelector(".inicio-chat").style.display = "none"

}

// function ler(){
//     let input = document.getElementById("foto")
//     let obter_input = input.files[0]
//     let MY_IP = document.getElementById("MY_IP").innerHTML
//     if(!obter_input){
//         alert("porfavor , selecione um arquivo primeiro")
//         return;
//     }
//     let ler_arquivo = new FileReader()
//     ler_arquivo.onload = (evento)=>{

//         let arquivo_em_binario = evento.target.result;
//         socket.emit("upload_file",{

//             foto: obter_input.name,
//             data: arquivo_em_binario,
//             MY_IP:MY_IP


//         })
//     }
//     ler_arquivo.readAsArrayBuffer(obter_input)

    
// }

function Adicionar_novo_produto(){


    

    const categoria = document.getElementById("categoria").value
    const nome_produto = document.getElementById("nome_produto").value
    const foto_produto = document.getElementById("foto_produto").files[0]
    const descricao = document.getElementById("descricao").value
    const preço_produto = document.getElementById("preco").value
    const MY_IP = document.getElementById("MY_IP").innerHTML
    const IBAN_USUARIO = document.getElementById("IBAN_USUARIO").innerHTML
    const imagem_usuario = document.getElementById("imagem_usuario").innerHTML
    const evento = new FileReader()
    const categoria_produto = ["Computadores","Telefones","Eletro-domestico","Roupas","Calçados","Marcinaria","Carpintaria","serrelheiro","Outros"]
    for (x in categoria_produto){
   
        if (categoria === categoria_produto[x]){
                
             document.querySelector(".categoria").style.border = "1px solid #f1f1f1"
            if(nome_produto){
                if(preço_produto){
                    if(descricao){
                        if(foto_produto){ 
                            const fotoProduto = document.querySelector("#dados_foto")
                        
                            fotoProduto.innerHTML = "Imagem selecionada"

                          evento.onload = (evento)=>{
                                    const date = evento.target.result;
                                    
                                    socket.emit("Dados_produtos",{
                                        categoria_produto:categoria,
                                        nome_produto:nome_produto,
                                        foto_produto:foto_produto.name,
                                        descrição_produto:descricao,
                                        foto_binary:date,
                                        MY_IP:MY_IP,
                                        preço_produto:preço_produto,
                                        IBAN_USUARIO:IBAN_USUARIO,
                                        imagem_usuario:imagem_usuario
                                    })
                                    document.querySelector(".loading-produto").style.display = "flex"
                                    document.querySelector(".box-loading").style.display = "flex"
                                }
                                document.querySelector(".foto_produto").style.border = "1px solid #f1f1f1"
                                break
                                
                                
            }
            
            else{
                document.querySelector(".foto_produto").style.border = "1px solid red"
            }
            document.querySelector(".comentario_produto").style.border = "1px solid #f1f1f1"
            break
            }
            else{
                document.querySelector(".comentario_produto").style.border = "1px solid red"
            }
             document.querySelector(".preco_produto").style.border = "1px solid #f1f1f1"
             break

            }
            else{
                document.querySelector(".preco_produto").style.border = "1px solid red"
            }
              document.querySelector(".nome_produto").style.border = "1px solid #f1f1f1"
              break  
            }
            
            else{
                document.querySelector(".nome_produto").style.border = "1px solid red"
            }
        break
        }
        else{
            document.querySelector(".categoria").style.border = "1px solid red"
        }
    }
    
    // if(!foto_produto){
    //     alert("Selecione a imagem do produto")
    // }
    evento.readAsArrayBuffer(foto_produto)

}
socket.on("texto_produto",(data)=>{

    setTimeout(() => {
        
        document.querySelector(".box-loading").style.display = "none"
        document.querySelector(".icone-loading").style.display = "flex"
    }, 3000);
    // setTimeout(() => {
    //     document.querySelector(".loading-produto").style.display = "none"
    //      document.querySelector(".icone-loading").style.display = "none"
    // }, 1000);

})

function sair_produto(){
    document.querySelector(".adicionar-produto").style.display = "none"
}
function adicionar_produto(){
    document.querySelector(".adicionar-produto").style.display = "list-item"
}
function voltar_loading(){
    document.querySelector(".box-loading").style.display = "none"
    document.querySelector(".icone-loading").style.display = "none"
    document.querySelector(".erro").style.display = "none"
    document.querySelector(".loading-produto").style.display = "none"
}

socket.on("erro",()=>{

    setTimeout(() => {
        document.querySelector(".box-loading").style.display = "none"
        document.querySelector(".erro").style.display = "flex"
    }, 3000);

})