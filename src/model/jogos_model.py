from src.database.conexao import Conexao



class Jogo:

    @staticmethod
    def cadastrar(titulo: str, capa: str | None, id_genero: int, id_plataforma: int, id_status: int, id_usuario: int) -> bool:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar!")
            return False

        try:
            cursor.execute(
                """
                INSERT INTO tb_jogos (titulo, capa, id_genero, id_plataforma, id_status, id_usuario)
                VALUES (%s, %s, %s, %s, %s, %s);
                """,
                [titulo, capa, id_genero, id_plataforma, id_status, id_usuario]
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
                    tb_jogos.capa,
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

    @staticmethod
    def obter_estatisticas(id_usuario: int) -> dict:
        conexao, cursor = Conexao().conectar()
        if not conexao:
            print("Erro ao tentar conectar!")
            return {"total": 0, "zerados": 0, "plataformas": []}

        try:
            #Total de jogos e contagem de zerados usando COUNT
            cursor.execute(
                """
                SELECT 
                    COUNT(*) AS total,
                    COUNT(CASE WHEN tb_status.descricao = 'Zerado' THEN 1 END) AS zerados
                FROM tb_jogos
                INNER JOIN tb_status ON tb_jogos.id_status = tb_status.id_status
                WHERE tb_jogos.id_usuario = %s;
                """,
                [id_usuario]
            )
            resumo = cursor.fetchone()

            #Contagem por plataforma usando COUNT e GROUP BY
            cursor.execute(
                """
                SELECT 
                    tb_plataformas.plataforma,
                    COUNT(tb_jogos.id_jogo) AS quantidade
                FROM tb_jogos
                INNER JOIN tb_plataformas ON tb_jogos.id_plataforma = tb_plataformas.id_plataforma
                WHERE tb_jogos.id_usuario = %s
                GROUP BY tb_plataformas.plataforma
                ORDER BY quantidade DESC;
                """,
                [id_usuario]
            )
            plataformas = cursor.fetchall()

            return {
                "total": resumo["total"],
                "zerados": resumo["zerados"],
                "plataformas": plataformas
            }

        except Exception as e:
            print(f"ERRO AO OBTER ESTATÍSTICAS: {e}")
            return {"total": 0, "zerados": 0, "plataformas": []}
        finally:
            conexao.close()