import psycopg2

from helpers.database import getConnection
from models.instituicaoEncino import InstituicaoEnsino

class InstituicaoEnsinoRepository:

    def row_to_IE(self, row):
        if row is None:
            return None

        return InstituicaoEnsino(
            id=row[0],
            no_entidade=row[1],
            co_entidade=row[2],
            no_uf=row[3],
            sg_uf=row[4],
            co_uf=row[5],
            no_municipio=row[6],
            co_municipio=row[7],
            nu_ano_censo=row[8],
            qt_mat_bas=row[9],
            qt_mat_inf=row[10],
            qt_mat_fund=row[11],
            qt_mat_med=row[12],
            qt_mat_prof=row[13],
            qt_mat_eja=row[14],
            qt_mat_esp=row[15],
            created=row[16]
        )

    def getInstituicoes(self, page=1, perPage=100):
        connection = getConnection()

        try:
            offset = (page - 1) * perPage
            
            cursor = connection.cursor()
            
            cursor.execute("""
                                SELECT
                                    i.id,
                                    i.no_entidade,
                                    i.co_entidade,

                                    u.no_uf,
                                    u.sg_uf,
                                    u.co_uf,

                                    m.no_municipio,
                                    m.co_municipio,

                                    i.nu_ano_censo,
                                    i.qt_mat_bas,
                                    i.qt_mat_inf,
                                    i.qt_mat_fund,
                                    i.qt_mat_med,
                                    i.qt_mat_prof,
                                    i.qt_mat_eja,
                                    i.qt_mat_esp,

                                    i.in_internet,
                                    i.in_biblioteca,
                                    i.in_laboratorio_informatica,
                                    i.in_quadra_esportes,
                                    i.in_esgoto_inexistente,
                                    i.in_esgoto_rede_publica

                                FROM tb_instituicao_encino i

                                LEFT JOIN tb_municipio m
                                    ON i.id_municipio = m.id

                                LEFT JOIN tb_uf u
                                    ON m.id_uf = u.id

                                WHERE i.deleted IS NULL

                                ORDER BY i.id

                                LIMIT %s OFFSET %s;
                            """,
                            (perPage, offset)
                        )

            instituicoesEnsino = [self.row_to_IE(row) for row in cursor.fetchall()]

            return instituicoesEnsino

            """
            {
                "data": [
                    { "id": 1, "nome": "Item 1" },
                    { "id": 2, "nome": "Item 2" }
                ],
                "pagination": {
                    "page": 1,
                    "per_page": 10
                }
            """

        except psycopg2.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    def getInstituicao(self, id):
        connection = getConnection()

        try:
            cursor = connection.cursor()
            
            cursor.execute("""
                SELECT
                    i.id, i.no_entidade, i.co_entidade,
                    u.no_uf, u.sg_uf, u.co_uf,
                    m.no_municipio, m.co_municipio,
                    i.nu_ano_censo,
                    i.qt_mat_bas, i.qt_mat_inf, i.qt_mat_fund,
                    i.qt_mat_med, i.qt_mat_prof, i.qt_mat_eja,
                    i.qt_mat_esp,
                    i.in_internet, i.in_biblioteca,
                    i.in_laboratorio_informatica, i.in_quadra_esportes,
                    i.in_esgoto_inexistente, i.in_esgoto_rede_publica,
                    i.created
                FROM tb_instituicao_encino i
                LEFT JOIN tb_municipio m ON i.id_municipio = m.id
                LEFT JOIN tb_uf u ON m.id_uf = u.id
                WHERE i.id = %s AND i.deleted IS NULL;
            """, (id,))

            return self.row_to_IE(cursor.fetchone())

        except psycopg2.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    def postData(self, data):
        connection = getConnection()
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO tb_instituicao_encino (
                        co_entidade,
                        no_entidade,
                        id_municipio,
                        nu_ano_censo,
                        qt_mat_bas,
                        qt_mat_inf,
                        qt_mat_fund,
                        qt_mat_med,
                        qt_mat_prof,
                        qt_mat_eja,
                        qt_mat_esp,
                        in_internet,
                        in_biblioteca,
                        in_laboratorio_informatica,
                        in_quadra_esportes,
                        in_esgoto_inexistente,
                        in_esgoto_rede_publica
                    )
                    VALUES (
                        %s, %s, %s, %s, %s, %s, %s, %s, %s,
                        %s, %s, %s, %s, %s, %s, %s, %s
                    )
                    RETURNING id;
                    """,
                    (
                        data['co_entidade'],
                        data['no_entidade'],
                        data['no_uf'],
                        data['sg_uf'],
                        data['co_uf'],
                        data['no_municipio'],
                        data['co_municipio'],
                        data['nu_ano_censo'],
                        data['qt_mat_bas'],
                        data['qt_mat_inf'],
                        data['qt_mat_fund'],
                        data['qt_mat_med'],
                        data['qt_mat_prof'],
                        data['qt_mat_eja'],
                        data['qt_mat_esp'],
                    ),
                )
                novo_id = cursor.fetchone()[0]

            connection.commit()
            return self.getInstituicao(novo_id)
        except psycopg2.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    def deleteInstituicao(self, id):
        connection = getConnection()

        try:
            
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE tb_instituicao_encino
                SET deleted = CURRENT_TIMESTAMP
                WHERE id = %s AND deleted IS NULL;
            """, (id,))

            if cursor.rowcount == 0:
                return None

            connection.commit()
            
            cursor.execute("""
                            SELECT id, no_entidade, co_entidade, no_uf, sg_uf, 
                            co_uf, no_municipio, co_municipio, nu_ano_censo, 
                            qt_mat_bas, qt_mat_inf, qt_mat_fund, qt_mat_med, 
                            qt_mat_prof, qt_mat_eja, qt_mat_esp, created
                            FROM tb_instituicao_encino WHERE id = %s
                        """, (id,))

            return self.row_to_IE(
                cursor.fetchone()
            )

        except psycopg2.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    def putData(self, id, data):
        connection = getConnection()

        try:
            
            cursor = connection.cursor()

            cursor.execute("""
                UPDATE tb_instituicao_encino
                    SET
                        co_entidade = %s,
                        no_entidade = %s,
                        id_municipio = %s,
                        nu_ano_censo = %s,
                        qt_mat_bas = %s,
                        qt_mat_inf = %s,
                        qt_mat_fund = %s,
                        qt_mat_med = %s,
                        qt_mat_prof = %s,
                        qt_mat_eja = %s,
                        qt_mat_esp = %s,
                        in_internet = %s,
                        in_biblioteca = %s,
                        in_laboratorio_informatica = %s,
                        in_quadra_esportes = %s,
                        in_esgoto_inexistente = %s,
                        in_esgoto_rede_publica = %s
                    WHERE id = %s AND deleted IS NULL;
            """,(
                data['co_entidade'],
                data['no_entidade'],
                data['no_uf'],
                data['sg_uf'],
                data['co_uf'],
                data['no_municipio'],
                data['co_municipio'],
                data['nu_ano_censo'],
                data['qt_mat_bas'],
                data['qt_mat_inf'],
                data['qt_mat_fund'],
                data['qt_mat_med'],
                data['qt_mat_prof'],
                data['qt_mat_eja'],
                data['qt_mat_esp'],
                id
            ))

            if cursor.rowcount == 0:
                return None

            connection.commit()

            cursor.execute("""
                SELECT id, no_entidade, co_entidade, no_uf, sg_uf,
                    co_uf, no_municipio, co_municipio, nu_ano_censo,
                    qt_mat_bas, qt_mat_inf, qt_mat_fund, qt_mat_med,
                    qt_mat_prof, qt_mat_eja, qt_mat_esp, created
                FROM tb_instituicao_encino
                WHERE id = %s
            """, (id,))

            return self.row_to_IE(cursor.fetchone())

        except psycopg2.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    def countInstituicoes(self):
        connection = getConnection()
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT COUNT(*) FROM tb_instituicao_encino WHERE deleted IS NULL"
                )
                return cursor.fetchone()[0]
        except psycopg2.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    def instituicao_existe(self, id_instituicao):
        connection = getConnection()
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT 1
                    FROM tb_instituicao_encino
                    WHERE id = %s AND deleted IS NULL
                    """,
                    (id_instituicao,),
                )
                return cursor.fetchone() is not None
        except psycopg2.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    def listar_cursos_por_instituicao(self, id_instituicao):
        connection = getConnection()
        try:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, id_instituicao, co_curso, no_curso, nu_ano_censo
                    FROM tb_instituicao_curso
                    WHERE id_instituicao = %s
                      AND nu_ano_censo = 2025
                    ORDER BY no_curso
                    """,
                    (id_instituicao,),
                )
                colunas = [coluna.name for coluna in cursor.description]
                return [dict(zip(colunas, linha)) for linha in cursor.fetchall()]
        except psycopg2.Error:
            connection.rollback()
            raise
        finally:
            connection.close()
