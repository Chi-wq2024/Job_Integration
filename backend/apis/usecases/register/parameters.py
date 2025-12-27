from marshmallow import Schema, fields
from passlib.hash import bcrypt

class RegisterParam(Schema):
    username = fields.Str(required=True)
    email = fields.Email(required=True)
    password = fields.Str(required=True)

    def hash_password(self, data, **kwargs) -> str:
        password = bcrypt.hash(data["password"])
        data["password"] = password
        return data