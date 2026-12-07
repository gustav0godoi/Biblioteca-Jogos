import flet as ft
from src.model.plataforma_model import Plataformas

class CadastroPlataformaView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/plataformas"
        self.bgcolor = "#9370DB"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        self.titulo = ft.Text(
            value="Adicione uma plataforma!",
            font_family="Times New Roman",
            size=30,
            color="#DC143C",
        )

        self.plataforma = ft.TextField(
            label="Sua plataforma (Console ou PC):",
            width=300,
            border_color="#DC143C",
            color="#FFFFFF",
            label_style=ft.TextStyle(
                color="#FFFFFF",
                size=14,
            ),
            on_submit=self.adicionar_plataforma
        )

        self.texto01 = ft.Text(
            value="Plataformas registradas:",
            font_family="Times New Roman",
            size=30,
            color="#DC143C",
        )

        self.botao01 = ft.Button(
            content="Adicionar",
            width=120,
            color="#FFFFFF",
            bgcolor="#DC143C",
            on_click= self.adicionar_plataforma
        )

        self.coluna = ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER)

        self.controls = [
            self.titulo,
            self.plataforma,
            self.botao01,
            self.texto01,
            self.coluna,
        ]

        # Carrega as plataformas já registradas no bd
        self.carregar_plataformas()

    def carregar_plataformas(self):
        self.coluna.controls.clear()
        plataformas = Plataformas.listar()

        for pla in plataformas:
            self.coluna.controls.append(
                ft.Text(value=f"• {pla['plataforma']}", color="#ffffff", size=18)
            )

    def adicionar_plataforma(self, e):
        plataforma = self.plataforma.value.strip()
        if not plataforma:
            return

        if Plataformas.add_plataforma(plataforma):
            self.plataforma.value=""
            self.carregar_plataformas()
            self.pagina.update()