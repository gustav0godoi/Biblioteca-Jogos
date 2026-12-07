import flet as ft
from src.model.jogos_model import Jogo


class EstatisticaView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/stats_jogos"

        # Recupera o usuário salvo na sessão durante o login
        dados_usuario = self.pagina.session.store.get("usuario_logado")
        self.id_usuario = dados_usuario.get("id_usuario")
        self.nome_usuario = dados_usuario.get("login")

        self.bgcolor = "#9370DB"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.vertical_alignment = ft.MainAxisAlignment.START
        self.scroll = ft.ScrollMode.AUTO

        self.titulo = ft.Text(
            value="Estatísticas da Biblioteca",
            font_family="Times New Roman",
            size=30,
            color="#DC143C",
            weight=ft.FontWeight.BOLD,
        )

        # Textos
        self.txt_total_jogos = ft.Text("0", size=36, weight=ft.FontWeight.BOLD, color="#FFFFFF")
        self.txt_porcentagem = ft.Text("0.0%", size=36, weight=ft.FontWeight.BOLD, color="#FFFFFF")
        self.txt_detalhe_zerados = ft.Text("0 de 0 zerados", size=13, color="#F3E8FF")
        self.barra_zerados = ft.ProgressBar(
            value=0,
            color="#DC143C",
            bgcolor="#4B0082",
            height=8,
            border_radius=4,
        )

        # Cartão 1: Total de Jogos
        card_total = ft.Container(
            width=260,
            height=150,
            bgcolor="#4B0082",
            border=ft.Border.all(2, "#DC143C"),
            border_radius=10,
            padding=16,
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(ft.Icons.VIDEOGAME_ASSET, color="#DC143C", size=22),
                            ft.Text("Total de Jogos", size=16, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    self.txt_total_jogos,
                    ft.Text("cadastrados na conta", size=13, color="#F3E8FF"),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=6,
            ),
        )

        # Cartão 2: Porcentagem Zerada
        card_zerados = ft.Container(
            width=260,
            height=150,
            bgcolor="#4B0082",
            border=ft.Border.all(2, "#DC143C"),
            border_radius=10,
            padding=16,
            content=ft.Column(
                [
                    ft.Row(
                        [
                            ft.Icon(ft.Icons.EMOJI_EVENTS, color="#DC143C", size=22),
                            ft.Text("Percentagem Zerada", size=16, weight=ft.FontWeight.BOLD, color="#FFFFFF"),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    self.txt_porcentagem,
                    self.barra_zerados,
                    self.txt_detalhe_zerados,
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=6,
            ),
        )

        self.linha_cards = ft.Row(
            controls=[card_total, card_zerados],
            alignment=ft.MainAxisAlignment.CENTER,
            wrap=True,
            spacing=20,
        )

        self.subtitulo_plat = ft.Text(
            value="Contagem por Plataforma",
            font_family="Times New Roman",
            size=24,
            color="#DC143C",
            weight=ft.FontWeight.BOLD,
        )

        # Tabela
        self.tabela_plataformas = ft.DataTable(
            width=540,
            bgcolor="#B19CD9",
            border_radius=8,
            heading_row_color="#4B0082",
            columns=[
                ft.DataColumn(ft.Text("Plataforma", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Quantidade", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Representatividade", color="#FFFFFF", weight=ft.FontWeight.BOLD)),
            ],
            rows=[],
        )

        self.controls = [
            ft.Container(height=20),
            self.titulo,
            ft.Container(height=10),
            self.linha_cards,
            ft.Container(height=20),
            self.subtitulo_plat,
            self.tabela_plataformas,
            ft.Container(height=20),
        ]

        self.carregar_estatisticas()

    def carregar_estatisticas(self):
        if not self.id_usuario:
            return

        dados = Jogo.obter_estatisticas(self.id_usuario)
        total = dados["total"]
        zerados = dados["zerados"]
        plataformas = dados["plataformas"]

        # Calcula a porcentagem evitando divisão por zero
        proporcao_zerada = (zerados / total) if total > 0 else 0.0

        self.txt_total_jogos.value = str(total)
        self.txt_porcentagem.value = f"{proporcao_zerada * 100:.1f}%"
        self.barra_zerados.value = proporcao_zerada
        self.txt_detalhe_zerados.value = f"{zerados} de {total} jogos zerados"

        # Preenche a tabela de plataformas
        self.tabela_plataformas.rows.clear()

        if not plataformas:
            self.tabela_plataformas.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text("Nenhum jogo cadastrado", color="#FFFFFF")),
                        ft.DataCell(ft.Text("0", color="#FFFFFF")),
                        ft.DataCell(ft.Text("0%", color="#FFFFFF")),
                    ]
                )
            )
        else:
            for item in plataformas:
                nome_plat = item["plataforma"]
                qtd = item["quantidade"]
                perc_plat = (qtd / total * 100) if total > 0 else 0.0

                self.tabela_plataformas.rows.append(
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(nome_plat, color="#FFFFFF", weight=ft.FontWeight.BOLD)),
                            ft.DataCell(ft.Text(f"{qtd} jogo(s)", color="#FFFFFF")),
                            ft.DataCell(
                                ft.Row(
                                    [
                                        ft.ProgressBar(
                                            value=perc_plat / 100,
                                            width=80,
                                            color="#DC143C",
                                            bgcolor="#4B0082",
                                            height=8,
                                        ),
                                        ft.Text(f"{perc_plat:.1f}%", color="#FFFFFF", size=12),
                                    ],
                                    spacing=8,
                                )
                            ),
                        ]
                    )
                )