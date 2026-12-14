from marshmallow import Schema, fields


class PaginacaoSchema(Schema):
    page = fields.Int()
    perPage = fields.Int()
    size = fields.Int()
