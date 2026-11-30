from src.database.conexao import Conexao

class Status:
    def __init__(self):
        pass

    @staticmethod
    def listar() -> list:
           conexao, cursor = Conexao().conectar()
           if not conexao:
               print("Erro ao tentar conectar!")
               return []
   
           try:
               cursor.execute("SELECT * FROM tb_status;")
               return cursor.fetchall()
   
           except Exception as e:
               print(f"ERRO AO LISTAR: {e}")
               return []