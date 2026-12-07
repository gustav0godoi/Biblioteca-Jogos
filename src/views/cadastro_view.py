import flet as ft
from src.model.usuario_model import Usuario

class CadastroUsuarioView(ft.View):
    def __init__(self, pagina:ft.Page):
        super().__init__()

        self.pagina = pagina

        self.route = "/cadastro"

        self.bgcolor = "#9370DB"
        self.vertical_alignment = "CENTER"
        self.horizontal_alignment = "CENTER"

        titulo = ft.Text(value="GodoGames",
                        font_family="Times New Roman",
                        size=50,
                        color= "#DC143C")

        titulo02 = ft.Text(value="Bem Vindo!",
                                font_family="Times New Roman",
                                size=35,
                                color= "#DC143C")

        titulo03 = ft.Text(value="Realize seu cadastro!",
                                        font_family="Times New Roman",
                                        size=25,
                                        color= "#ffffff")

        self.campo_usuario = ft.TextField(label= "Usuário",
                                        border_color= "#DC143C",
                                        color="#FFFFFF")
        
        self.campo_senha = ft.TextField(label="Senha",
                                password= True,
                                can_reveal_password=True,
                                border_color= "#DC143C",
                                color="#FFFFFF",
                                on_submit=self.cadastrar)

        botao_cadastrar = ft.Button(content="Cadastrar-se",
                                    width=150,
                                    color="#ffffff",
                                    on_click=self.cadastrar,
                                    bgcolor= "#DC143C"
                                    )
        
        texto01 = ft.Text(value="Já tem uma conta?",
                                font_family="Times New Roman",
                                size=17,
                                color= "#ffffff")

        botao_voltar = ft.Button(content="Realizar Login",
                                    width=150,
                                    color="#FFFFFF",
                                    on_click=self.ir_login,
                                    bgcolor="#DC143C",
                                    )

        self.controls = [titulo,
                         titulo02,
                         titulo03,
                         self.campo_usuario,
                         self.campo_senha,
                         botao_cadastrar,
                         texto01,
                         botao_voltar]

    def cadastrar(self):
        usuario = self.campo_usuario.value
        senha = self.campo_senha.value

        resultado = Usuario().cadastrar(usuario,senha)

        if resultado == True:
            self.page.show_dialog(ft.SnackBar(ft.Text("Cadastro realizado com sucesso!"),
                                              bgcolor="#1f992a"))
                                               
        else:
            self.page.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar!"),
                                bgcolor="#b91414" ))


    async def ir_login(self):
        await self.pagina.push_route("/login")