from marshmallow import Schema, fields

class GetJobParams(Schema):
    city = fields.String(required=False)
        