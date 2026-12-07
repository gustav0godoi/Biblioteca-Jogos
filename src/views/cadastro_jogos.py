import flet as ft
from src.model.jogos_model import Jogo
from src.model.plataforma_model import Plataformas
from src.model.genero_model import Generos
from src.model.status_model import Status


class CadastroJogosView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina

        # Recupera o usuário salvo na sessão durante o login
        dados_usuario = self.pagina.session.store.get("usuario_logado")
        self.id_usuario = dados_usuario.get("id_usuario")
        self.nome_usuario = dados_usuario.get("login")

        self.route = "/jogos"

        self.bgcolor = "#9370DB"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.CENTER

        self.titulo = ft.Text(
            value="Adicione um jogo!",
            font_family="Times New Roman",
            size=30,
            color="#DC143C",
        )

        self.campo_titulo = ft.TextField(
            label="Título",
            width=350,
            border_color="#DC143C",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF", size=14),
            on_submit=self.salvar_jogo
        )

        self.campo_img = ft.TextField(
            label="Capa do jogo",
            width=350,
            border_color="#DC143C",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF", size=14),
        )

        #Dropdown para selecionar o gênero
        self.dd_genero = ft.Dropdown(
            label="Selecione o Gênero",
            width=350,
            border_color="#DC143C",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF", size=14),
            options=[
                ft.dropdown.Option(key=str(g["id_genero"]), text=g["genero"])
                for g in Generos.listar()
            ],
        )

        #Dropdown de Plataformas
        self.dd_plataforma = ft.Dropdown(
            label="Selecione a Plataforma",
            width=350,
            border_color="#DC143C",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF", size=14),
            options=[
                ft.dropdown.Option(key=str(p["id_plataforma"]), text=p["plataforma"])
                for p in Plataformas.listar()
            ],
        )

        #Dropdown de Status
        self.dd_status = ft.Dropdown(
            label="Selecione o Status",
            width=350,
            border_color="#DC143C",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF", size=14),
            options=[
                ft.dropdown.Option(key=str(s["id_status"]), text=s["descricao"])
                for s in Status.listar()
            ],
        )

        self.botao_salvar = ft.Button(
            content="Cadastrar Jogo",
            width=180,
            color="#FFFFFF",
            bgcolor="#DC143C",
            on_click=self.salvar_jogo,
        )

        self.controls = [
            self.titulo,
            self.campo_titulo,
            self.campo_img,
            self.dd_genero,
            self.dd_plataforma,
            self.dd_status,
            self.botao_salvar,
        ]

    def salvar_jogo(self, e):
        titulo = self.campo_titulo.value.strip()
        capa = (self.campo_img.value.strip() or None)
        id_gen = self.dd_genero.value
        id_plat = self.dd_plataforma.value
        id_stat = self.dd_status.value

        # Validação para garantir que tudo foi selecionado
        if not titulo or not id_gen or not id_plat or not id_stat:
            self.pagina.show_dialog(
                ft.SnackBar(
                    ft.Text("Preencha o título e selecione todas as opções!"),
                    bgcolor="#b91414",
                )
            )
            return

        sucesso = Jogo.cadastrar(
            titulo=titulo,
            capa=capa,
            id_genero=int(id_gen),
            id_plataforma=int(id_plat),
            id_status=int(id_stat),
            id_usuario=self.id_usuario,
        )

        if sucesso:
            self.pagina.show_dialog(
                ft.SnackBar(
                    ft.Text(f"'{titulo}' cadastrado com sucesso!"),
                    bgcolor="#1f992a",
                )
            )
            # Limpa os campos após cadastrar
            self.campo_titulo.value = ""
            self.campo_img.value = ""
            self.dd_genero.value = None
            self.dd_plataforma.value = None
            self.dd_status.value = None
            self.pagina.update()
        else:
            self.pagina.show_dialog(
                ft.SnackBar(
                    ft.Text("Erro ao cadastrar o jogo!"),
                    bgcolor="#b91414",
                )
            )