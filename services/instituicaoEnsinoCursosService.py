from repositories.institucaoEnsinoRepository import InstituicaoEnsinoRepository


class InstituicaoEnsinoCursosService:

    def __init__(self):
        self.repository = InstituicaoEnsinoRepository()

    def listar_cursos(self, id_instituicao):
        if not self.repository.instituicao_existe(id_instituicao):
            return None

        return self.repository.listar_cursos_por_instituicao(id_instituicao)
