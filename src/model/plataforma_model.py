from src.database.conexao import Conexao

class Plataformas:
    def __init__(self):
        pass

    @staticmethod
    def add_plataforma(plataforma:str) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
                    print("Erro ao tentar conectar!")
                    return False
            
        try:
                cursor.execute("""
                                INSERT INTO tb_plataformas (plataforma)
                                VALUES (%s);
                                """,
                                [plataforma])
                id_plataforma = cursor.lastrowid
                conexao.commit()
                conexao.close()

                return {"id_plataforma": id_plataforma, "plataforma": plataforma}
        except Exception as e:
                print(f"ERRO AO INSERIR {e}")
                return False


    @staticmethod
    def listar() -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar!")
            return []

        try:
            cursor.execute("SELECT * FROM tb_plataformas;")
            return cursor.fetchall()

        except Exception as e:
            print(f"ERRO AO LISTAR: {e}")
            return []