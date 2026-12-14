from helpers.application import app
from helpers.api import api
from helpers.logger import logger

# Importar os módulos registra os Resources na instância compartilhada de Api.
from controllers.indexControler import IndexResource, HealthResource
import controllers.instituicaoEnsinoControler  # noqa: F401
import controllers.instituicaoEnsinoCursosController  # noqa: F401
import controllers.municipioController  # noqa: F401

api.add_resource(IndexResource, "/", "/v1/")
api.add_resource(HealthResource, "/health", "/v1/health")

# Conecta a API Flask-RESTful à aplicação Flask somente após registrar os Resources.
api.init_app(app)


def main():
    logger.info("Iniciando censoApi com SQLAlchemy...")
    app.run(debug=True)


if __name__ == "__main__":
    main()
