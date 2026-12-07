from src.model.genero_model import Generos

resultado = Generos().add_gen("RolePlay")

if resultado:
    print(f"ID: {resultado['id_genero']} | Gênero: {resultado['genero']}")
