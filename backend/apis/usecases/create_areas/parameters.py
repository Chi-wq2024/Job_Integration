from marshmallow import Schema, fields


class CreateAreaParams(Schema):
    continent = fields.String(required=True)
    country = fields.String(required=False)
    city = fields.String(required=False)

