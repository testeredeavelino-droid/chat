const socket = io.connect("http://127.0.0.1:5000")
window.onload = ()=>{

    socket.emit("new_user")


}
socket.on("IP_TEMPORARIO", (data)=>{

  
    const li = document.createElement("li")
    li.id = "IP_TEMPORARIO"
    li.textContent = data.IP_USUARIO_TEMPORARIO
    li.style.display = "none"
    document.body.appendChild(li)



    

})
let form1 = document.querySelector(".form")
let form2 = document.querySelector(".form2")
let loading = document.querySelector(".loading")
let nome = document.getElementById("NOME")
let apelido = document.getElementById("APELIDO")
let senha = document.getElementById("SENHA")
let confirmar_senha = document.getElementById("CONFIRMAR")
let telefone = document.getElementById("TELEFONE")
let IBAN = document.getElementById("IBAN")

function registro(){
    form1.style.display = "none"
    form2.style.display = "flex"
    if(window.innerWidth<=700){
        loading.style.display = "none"
    }

}
function login(){
    form1.style.display = "flex"
    form2.style.display = "none"
    loading.style.display = "list-item"
    
}



function registro_usuario(){
    
       
        let resultado = document.querySelector(".resultado")
        resultado.style.display = "none"
        let loaging = document.querySelector(".loaging-2").style.display = "list-item"
        let IP_TEMPORARIO = document.getElementById("IP_TEMPORARIO")
        socket.emit("registro_usuario",{
        nome:nome.value,
        apelido:apelido.value,
        senha:senha.value,
        confirmar_senha:confirmar_senha.value,
        telefone:telefone.value,
        IBAN:IBAN.value,
        IP_TEMPORARIO:IP_TEMPORARIO
    })
    nome.value = ""
    apelido.value = ""
    senha.value = ""
    confirmar_senha.value = ""
    telefone.value = ""
    IBAN.value = ""

}
socket.on("texto_registro",(data)=>{
    setTimeout(() => {
        let resultado = document.querySelector(".resultado")
        resultado.style.display = "flex"
        if(data.texto ==="Usuario registrado com sucesso."){
            resultado.style.backgroundColor = "magenta"
        }
        else{
            resultado.style.backgroundColor = "marron"
        }
        setTimeout(() => {
            let resultado_texto = document.getElementById("resultado").innerHTML = data.texto
        }, 600);
        socket.emit("notificar_All")
        let loaging = document.querySelector(".loaging-2").style.display = "none"
    }, 4000);
})

function login_usuario(){

    let resultado = document.querySelector(".resultado-2")
    resultado.style.display = "none"
    let telefone = document.getElementById("telefone")
    let senha = document.getElementById("senha")
    let loaging = document.querySelector(".loaging").style.display = "list-item"
    socket.emit("logar",{telefone:telefone.value,senha:senha.value})

}
socket.on("resultado",(data)=>{
    setTimeout(() => {
        if(data.texto == "True"){
        const formulario = document.createElement("form")
        const input_telefone = document.createElement("input")
        formulario.action = "/usuario_logado"
        formulario.method = "post"
        input_telefone.name = "telefone_usuario"
        input_telefone.value = data.telefone
        input_telefone.type = "text"
        formulario.appendChild(input_telefone)
        document.body.appendChild(formulario)
        formulario.submit()
        document.body.removeChild(formulario)
        
    }
    else{

            let resultado = document.querySelector(".resultado-2")
            resultado.style.display = "flex"
            let loaging = document.querySelector(".loaging").style.display = "none"
            setTimeout(() => {
            let resultado = document.querySelector(".resultado-2")
            let resultado_texto = document.getElementById("resultado-2").innerHTML = "Erro. dados incorretos"
            }, 600);
           
    }

    }, 4000);
})


