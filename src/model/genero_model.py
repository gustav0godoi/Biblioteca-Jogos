from src.database.conexao import Conexao

class Generos:
    def __init__(self):
        pass

    @staticmethod
    def add_gen(genero:str) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
                    print("Erro ao tentar conectar!")
                    return False
            
        try:
                cursor.execute("""
                                INSERT INTO tb_generos (genero)
                                VALUES (%s);
                                """,
                                [genero])
                id_generoo = cursor.lastrowid
                conexao.commit()
                conexao.close()

                return {"id_genero": id_generoo, "genero": genero}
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
            cursor.execute("SELECT * FROM tb_generos;")
            return cursor.fetchall()

        except Exception as e:
            print(f"ERRO AO LISTAR: {e}")
            return []