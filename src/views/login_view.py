import flet as ft
from src.model.usuario_model import Usuario

class LoginUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina
        
        self.route = "/login"
        
        self.bgcolor = "#9370DB"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        titulo = ft.Text(value="GodoGames",
                        font_family="Times New Roman",
                        size=50,
                        color= "#DC143C")
        
        titulo02 = ft.Text(value="Realize seu login!",
                                        font_family="Times New Roman",
                                        size=35,
                                        color= "#FFFFFF")

        self.campo_usuario = ft.TextField(label= "Usuário",
                                        border_color= "#DC143C",
                                        color= "#ffffff")
        
        self.campo_senha = ft.TextField(label="Senha",
                                        color= "#ffffff",
                                        border_color= "#DC143C",
                                        password= True,
                                        can_reveal_password=True,
                                        on_submit=self.Login)

        botao_login = ft.Button(content="Entrar",
                                            width=150,
                                            color="#ffffff",
                                            bgcolor= "#DC143C",
                                            on_click= self.Login
                                            )

        texto01 = ft.Text(value="Ainda não tem uma conta?",
                                font_family="Times New Roman",
                                size= 17,
                                color= "#FFFFFF")

        botao_cadastro = ft.Button(content="Se Cadastre!",
                                            width=150,
                                            color="#ffffff",
                                            bgcolor= "#DC143C",
                                            on_click=self.cadastro
                                            )

        self.controls = [titulo,
                         titulo02,
                         self.campo_usuario,
                         self.campo_senha,
                         botao_login,
                         texto01,
                         botao_cadastro]

    def Login(self):
            usuario = self.campo_usuario.value
            senha = self.campo_senha.value
            
    
            resultado = Usuario().verificar(usuario,senha)
    
            if resultado :  
                #função para ir para a página principal
                self.page.show_dialog(ft.SnackBar(ft.Text("Login realizado!"),
                                        bgcolor="#1f992a"))
                self.pagina.session.store.set("usuario_logado", resultado)
                self.pagina.navigate("/principal")
                                                   
            else:
                self.page.show_dialog(ft.SnackBar(ft.Text("Usuário ou senha incorreta!"),
                                                  bgcolor="#b91414"))

    async def cadastro(self):
        await self.pagina.push_route("/cadastro")


    

    