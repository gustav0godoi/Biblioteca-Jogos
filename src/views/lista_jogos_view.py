import flet as ft
from src.model.jogos_model import Jogo
from src.model.genero_model import Generos
from src.model.plataforma_model import Plataformas


class ListarJogosView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/listar_jogos"

        usuario_logado = self.pagina.session.store.get("usuario_logado")
        if isinstance(usuario_logado, dict):
            self.id_usuario = usuario_logado["id_usuario"]
        elif usuario_logado:
            self.id_usuario = usuario_logado

        self.bgcolor = "#9370DB"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.START
        self.scroll = ft.ScrollMode.AUTO

        self.titulo = ft.Text(
            value="Jogos Registrados:",
            font_family="Times New Roman",
            size=30,
            color="#DC143C",
            weight=ft.FontWeight.BOLD,
        )

        #Cria o DropDown do genero
        opcoes_generos = [ft.dropdown.Option(key="todos", text="Todos os Gêneros")] + [
            ft.dropdown.Option(key=g["genero"], text=g["genero"])
            for g in Generos.listar()
        ]

        #Cria o DropwDown das plataformas
        opcoes_plataformas = [ft.dropdown.Option(key="todas", text="Todas as Plataformas")] + [
            ft.dropdown.Option(key=p["plataforma"], text=p["plataforma"])
            for p in Plataformas.listar()
        ]

        #DropDown do genero
        self.dd_genero = ft.Dropdown(
            label="Filtrar por Gênero",
            width=250,
            value="todos",
            border_color="#DC143C",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF", size=14),
            options=opcoes_generos,
            on_select=self.atualizar_tabela,
        )

        #DropwDown das plataformas
        self.dd_plataforma = ft.Dropdown(
            label="Filtrar por Plataforma",
            width=250,
            value="todas",
            border_color="#DC143C",
            color="#FFFFFF",
            label_style=ft.TextStyle(color="#FFFFFF", size=14),
            options=opcoes_plataformas,
            on_select=self.atualizar_tabela,
        )

        self.linha_filtros = ft.Row(
            controls=[self.dd_genero, self.dd_plataforma],
            alignment=ft.MainAxisAlignment.CENTER,
        )

        self.tabela = ft.DataTable(
            bgcolor="#B19CD9",
            border_radius=8,
            heading_row_color="#4B0082",
            columns=[
                ft.DataColumn(ft.Text("ID", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Capa", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Título", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Gênero", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Plataforma", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Status", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Excluir", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
            ],
            rows=[],
        )

        self.controls = [
            ft.Container(height=20),
            self.titulo,
            self.linha_filtros,
            ft.Container(height=10),
            self.tabela,
        ]

        self.carregar_dados()

    def carregar_dados(self):
        self.tabela.rows.clear()
        jogos = Jogo.listar(self.id_usuario) or []

        jogos_filtrados = [
            jogo for jogo in jogos
            if (self.dd_genero.value == "todos" or jogo["genero"] == self.dd_genero.value)
            and (self.dd_plataforma.value == "todas" or jogo["plataforma"] == self.dd_plataforma.value)
        ]

        for jogo in jogos_filtrados:
            self.tabela.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(jogo["id_jogo"]), color="#FFFFFF")),
                        ft.DataCell(
                            ft.Image(src=jogo["capa"]
                                if jogo.get("capa")
                                else "https://via.placeholder.com/45x65?text=Sem+Capa",
                                width=45,
                                height=65,
                                fit=ft.ImageFit.COVER,border_radius=6,)),
                        ft.DataCell(ft.Text(jogo["titulo"], color="#FFFFFF")),
                        ft.DataCell(ft.Text(jogo["genero"], color="#FFFFFF")),
                        ft.DataCell(ft.Text(jogo["plataforma"], color="#FFFFFF")),
                        ft.DataCell(ft.Text(jogo["status"], color="#FFFFFF")),
                        ft.DataCell(
                            ft.IconButton(
                                icon=ft.Icons.DELETE,
                                icon_color="#DC143C",
                                tooltip="Excluir jogo",
                                on_click=lambda e, id_j=jogo["id_jogo"]: self.deletar_jogo(id_j),
                            )
                        ),
                    ]
                )
            )

    def atualizar_tabela(self, e):
        self.carregar_dados()
        self.pagina.update()

    def deletar_jogo(self, id_jogo: int):
        if Jogo.excluir(id_jogo):
            self.pagina.show_dialog(
                ft.SnackBar(ft.Text("Jogo excluído com sucesso!"), bgcolor="#1f992a")
            )
            self.carregar_dados()
            self.pagina.update()
        else:
            self.pagina.show_dialog(
                ft.SnackBar(ft.Text("Erro ao excluir o jogo!"), bgcolor="#b91414")
            )