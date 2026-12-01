from src.database.conexao import Conexao



class Jogo:

    @staticmethod
    def cadastrar(titulo: str, id_genero: int, id_plataforma: int, id_status: int, id_usuario: int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar!")
            return False

        try:
            cursor.execute(
                """
                INSERT INTO tb_jogos (titulo, id_genero, id_plataforma, id_status, id_usuario)
                VALUES (%s, %s, %s, %s, %s);
                """,
                [titulo, id_genero, id_plataforma, id_status, id_usuario]
            )
            conexao.commit()
            return True

        except Exception as e:
            print(f"ERRO AO CADASTRAR JOGO: {e}")
            return False



    @staticmethod
    def listar(id_usuario: int) -> list:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar!")
            return []

        try:
            cursor.execute(
                """
                SELECT 
                    tb_jogos.id_jogo,
                    tb_jogos.titulo,
                    tb_generos.genero,
                    tb_plataformas.plataforma,
                    tb_status.descricao AS status
                FROM tb_jogos
                INNER JOIN tb_generos ON tb_jogos.id_genero = tb_generos.id_genero
                INNER JOIN tb_plataformas ON tb_jogos.id_plataforma = tb_plataformas.id_plataforma
                INNER JOIN tb_status ON tb_jogos.id_status = tb_status.id_status
                WHERE tb_jogos.id_usuario = %s;
                """,
                [id_usuario]
            )
            return cursor.fetchall()

        except Exception as e:
            print(f"ERRO AO LISTAR JOGOS: {e}")
            return False


    @staticmethod
    def excluir(id_jogo: int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            return False

        try:
            cursor.execute("DELETE FROM tb_jogos WHERE id_jogo = %s;", [id_jogo])
            conexao.commit()
            return True
        except Exception as e:
            print(f"ERRO AO EXCLUIR JOGO: {e}")
            return False    
