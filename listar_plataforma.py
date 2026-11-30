from src.model.plataforma_model import Plataformas

plataformas = Plataformas().listar()

if plataformas:
    print("=== Plataformas ===")
    for pla in plataformas:
        print(f"ID: {pla['id_plataforma']} | Plataforma: {pla['plataforma']}")

else:
    print("Nenhum gênero cadastrado ou erro ao buscar.")

