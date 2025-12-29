from marshmallow import Schema, fields, pre_load
from passlib.hash import bcrypt

class RegisterParam(Schema):
    username = fields.Str(required=True)
    email = fields.Email(required=True)
    password = fields.Str(required=True)

    @pre_load
    def hash_password(self, data, **kwargs) -> str:
        password = data["password"]
        hashed_password = bcrypt.hash(password)
        data["password"] = hashed_password
        return data