from flask_restful import Resource


class IndexResource(Resource):
    def get(self):
        return {"versao": "1.0.0", "orm": "SQLAlchemy"}, 200


class HealthResource(Resource):
    def get(self):
        return {"health": "ok"}, 200
