import flet as ft
from src.views.cadastro_view import CadastroUsuarioView
from src.views.login_view import LoginUsuarioView
from src.views.principal_view import Principal
from src.views.genero_view import CadastroGeneroView
from src.views.plataformas_view import CadastroPlataformaView
from src.views.cadastro_jogos import CadastroJogosView
from src.views.lista_jogos_view import ListarJogosView
from src.views.estatisicas_view import EstatisticaView


def main(pagina: ft.Page):
    pagina.window.width = 900
    pagina.window.height = 800

    def navegacao(e):
        item_clicado = e.control.selected_index     
        if item_clicado == 0:
            pagina.navigate("/principal")
        if item_clicado == 1:
            pagina.navigate("/genero")
        elif item_clicado == 2:
            pagina.navigate("/plataformas")
        elif item_clicado == 3:
            pagina.navigate("/jogos")
        elif item_clicado == 4:
            pagina.navigate("/lista")
        elif item_clicado == 5:
            pagina.navigate("/stats_jogos")
        elif item_clicado == 6:
            pagina.navigate("/login")



    barra_navegacao = ft.NavigationBar(
    bgcolor="#4B0082",
    indicator_color="#4B0082",
    destinations=[
        ft.NavigationBarDestination(
            icon=ft.Icon(ft.Icons.HOME_OUTLINED, color="#DC143C"),
            label="Início"
        ),
        ft.NavigationBarDestination(
            icon=ft.Icon(ft.Icons.CIRCLE, color="#DC143C"),
            label="Adicionar Gênero"
        ),
        ft.NavigationBarDestination(
            icon=ft.Icon(ft.Icons.ADD_BOX_OUTLINED, color="#DC143C"),
            label="Adicionar Plataforma"
        ),
        ft.NavigationBarDestination(
            icon=ft.Icon(ft.Icons.DONE_ALL_ROUNDED, color="#DC143C"),
            label="Adicionar Jogos"
        ),
        ft.NavigationBarDestination(
            icon=ft.Icon(ft.Icons.EXPLORE, color="#DC143C"),
            label="Listar Jogos"
        ),
        ft.NavigationBarDestination(
            icon=ft.Icon(ft.Icons.QUERY_STATS_ROUNDED, color="#DC143C"),
            label="Estatísticas"
        ),
        ft.NavigationBarDestination(
            icon=ft.Icon(ft.Icons.EXIT_TO_APP, color="#DC143C"),
            label="Sair"
        ),
    ],

    on_change=navegacao
)


    def roteamento(e=None):
        pagina.views.clear()

       
        if pagina.route == "/login":
            tela_login_usuario = LoginUsuarioView(pagina)
            pagina.views.append(tela_login_usuario)
        elif pagina.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(pagina)
            pagina.views.append(tela_cadastro_usuario)
        elif pagina.route == "/principal":
            tela_principal = Principal(pagina)
            tela_principal.navigation_bar = barra_navegacao
            pagina.views.append(tela_principal)
        elif pagina.route == "/genero":
            tela_genero = CadastroGeneroView(pagina)
            tela_genero.navigation_bar = barra_navegacao
            pagina.views.append(tela_genero)
        elif pagina.route == "/plataformas":
            tela_plataforma = CadastroPlataformaView(pagina)
            tela_plataforma.navigation_bar = barra_navegacao
            pagina.views.append(tela_plataforma)
        elif pagina.route == "/jogos":
            tela_jogos = CadastroJogosView(pagina)
            tela_jogos.navigation_bar = barra_navegacao
            pagina.views.append(tela_jogos)
        elif pagina.route == "/lista":
            tela_lista = ListarJogosView(pagina)
            tela_lista.navigation_bar = barra_navegacao
            pagina.views.append(tela_lista)
        elif pagina.route == "/stats_jogos":
            tela_stats = EstatisticaView(pagina)
            tela_stats.navigation_bar = barra_navegacao
            pagina.views.append(tela_stats)
        


        pagina.update()

    pagina.on_route_change = roteamento
    roteamento()
    
    
    pagina.navigate("/login")

ft.run(main)