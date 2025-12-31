from marshmallow import Schema, fields

class LoginParam(Schema):
    email = fields.Email(required=True)