from src.model.genero_model import Generos

resultado = Generos().add_gen("ciencia")

if resultado:
    print(f"ID: {resultado['id_genero']} | Gênero: {resultado['genero']}")
