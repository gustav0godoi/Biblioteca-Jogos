from src.model.plataforma_model import Plataformas

resultado = Plataformas().add_plataforma("Switch Lite")

if resultado:
    print(f"ID: {resultado['id_plataforma']} | Plataforma: {resultado['plataforma']}")
