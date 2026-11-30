from src.model.jogos_model import Jogo

cadastrou = Jogo.cadastrar("God of War", 1, 1, 1, 1)
print("Cadastrou?", cadastrou)

for jogo in Jogo.listar(1):
    print(jogo)