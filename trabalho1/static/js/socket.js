const socket = io.connect("https://ae969c2d1731.ngrok-free.app",{transports:['websocket', 'polling']})

function entrar_na_sala(amigo){

    const meu_amigo = amigo.closest(".conteiner-menssagem")
    const imagem_dele = meu_amigo.querySelector("#imagem_amigo_chat")
    const nome_dele = meu_amigo.querySelector("#nome_amigo_chat")
    const nossa_sala = meu_amigo.querySelector("#nossa_sala")
    const telefone_amigo_chat = meu_amigo.querySelector("#telefone_amigo_chat")
    alert(nome_dele.innerHTML)

}
