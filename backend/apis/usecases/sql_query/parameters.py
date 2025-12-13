from marshmallow import Schema, fields

class QueryParams(Schema):
    sql_query = fields.String(required=True)