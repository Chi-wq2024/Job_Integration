from marshmallow import Schema, fields, post_load

class GetJobParams(Schema):
    city = fields.String(required=False)

class GetJobWithKeyword(Schema):
    search = fields.String(required=True)

    @post_load
    def add_prefix(self, data, **kwargs):
        data["search"] = f"%{data['search']}%"
        return data

        