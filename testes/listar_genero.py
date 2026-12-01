from src.model.genero_model import Generos
generos = Generos.listar()

if generos:
    print("=== GÊNEROS CADASTRADOS ===")
    for gen in generos:
        print(f"ID: {gen['id_genero']} | Gênero: {gen['genero']}")

else:
    print("Nenhum gênero cadastrado ou erro ao buscar.")