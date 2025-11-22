
let lua = document.querySelector(".lapis")
document.getElementById("clicado").addEventListener("click",()=>{

    if(lua.style.display !== "flex"){
        lua.style.display = "flex"
        luzes()
    }
    else{
        escuro()
        lua.style.display = "block"
    }

})





function escuro(){
        
        const root = document.documentElement;
        root.style.setProperty("--fundo-body","linear-gradient(135deg, #ffffffff 0%, #eee 50%, #fcfdffff 100%)")
        root.style.setProperty("--cor-da-borda","#e9e9e9")
        root.style.setProperty("--cor-branco-texto-normal","#1f1f1f")
        root.style.setProperty("--cor-icone-botton","#464545ff")
        root.style.setProperty("--hover-cor-chat","#f5f4f4d5")
        root.style.setProperty("--fundo-lapis","#f5f4f4c0")
        root.style.setProperty("--cor-branco-input","#1f1f1f")
        root.style.setProperty("--nada","#fff")
        root.style.setProperty("--cor-fundo-ele","#f8f8f8")
        root.style.setProperty("--cor-texto-ele","#1f1f1f")
        root.style.setProperty("--cor-cinza-recente","#999999ff")
        root.style.setProperty("--fundo-menu-left","#fff")
        root.style.setProperty("--fundo-input","#f9f9f9")
        root.style.setProperty("--left-borda","#ddd")
        root.style.setProperty("--cor-da-data","#000")
        root.style.setProperty("--fundo-menu-bottom","transparent")
        root.style.setProperty("--fundo-dividir","#fff")
        root.style.setProperty("--cor-da-borda-dividir","#d2d2d2")
        document.querySelector(".box1").style.background = "#fff"
        if (window.innerWidth <=700){
            // document.querySelector(".box2").style.backgroundImage = "url(/static/imagem/img-new.png)"
            // root.style.setProperty("--cor-da-borda","none")
            root.style.setProperty("--cor-fundo-ele","#fff")
            
        }
      
        // const box2 = document.querySelector(".box2").style.backgroundImage = "url(../static/imagem/img-new.png)"
        // box2.style.backgroundSize = "cover"


}
   
    
    




function luzes(){

        const root = document.documentElement;
        root.style.setProperty("--fundo-body","linear-gradient(135deg, #0a0f1d 0%, #0d1a30ff 50%, #0f172a 100%)")
        root.style.setProperty("--cor-da-borda","#2b3b55")
        root.style.setProperty("--cor-branco-texto-normal","#fff")
        root.style.setProperty("--cor-icone-botton","#fff")
        root.style.setProperty("--hover-cor-chat","#2b3b55")
        root.style.setProperty("--fundo-lapis","#1e293b4d")
        root.style.setProperty("--cor-branco-input","#fff")
        root.style.setProperty("--nada","transparent")
        root.style.setProperty("--cor-fundo-ele","#1a243adf")
        root.style.setProperty("--cor-texto-ele","#fff")
        root.style.setProperty("--cor-cinza-recente","#d3d3d3")
        root.style.setProperty("--fundo-input","transparent")
        root.style.setProperty("--left-borda","transparent")
        root.style.setProperty("--fundo-menu-left","linear-gradient(135deg, #0f172a 0%, #233148 50%, #0f172a 100%)")
        root.style.setProperty("--cor-da-data","#d2d2d2")
        root.style.setProperty("--fundo-dividir","#1a243aff")
        root.style.setProperty("--cor-da-borda-dividir","#2b3b55")
        document.querySelector(".box1").style.background = "transparent"
        document.querySelector(".box2").style.backgroundImage = "none"
      


}
escuro()