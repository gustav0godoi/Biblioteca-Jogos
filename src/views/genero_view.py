import flet as ft
from src.model.genero_model import Generos  # Ajuste o caminho se necessário


class CadastroGeneroView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/genero"
        self.bgcolor = "#9370DB"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.titulo = ft.Text(
            value="Adicione um gênero!",
            font_family="Times New Roman",
            size=30,
            color="#DC143C",
        )

        self.nome_gen = ft.TextField(
            label="Nome do gênero",
            width=300,
            border_color="#DC143C",
            color="#FFFFFF",
            label_style=ft.TextStyle(
                color="#FFFFFF",
                size=14,
            ),
            on_submit=self.adicionar_genero
        )

        self.texto01 = ft.Text(
            value="Gêneros salvos:",
            font_family="Times New Roman",
            size=30,
            color="#DC143C",
        )

        self.botao01 = ft.Button(
            content="Adicionar",
            width=120,
            color="#FFFFFF",
            bgcolor="#DC143C",
            on_click=self.adicionar_genero,
        )

        self.coluna = ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER)

        self.controls = [
            self.titulo,
            self.nome_gen,
            self.botao01,
            self.texto01,
            self.coluna,
        ]

        # Carrega os gêneros já salvos no bd
        self.carregar_generos()

    def carregar_generos(self):
        self.coluna.controls.clear()
        generos = Generos.listar()

        for gen in generos:
            self.coluna.controls.append(
        ft.Text(value=f"• {gen['genero']}", color="#FFFFFF", size=18)
    )

    def adicionar_genero(self, e):
        nome = self.nome_gen.value.strip()
        if not nome:
            return

        if Generos.add_gen(nome):
            self.nome_gen.value = ""
            self.carregar_generos()
            self.pagina.update()