from marshmallow import Schema, fields, post_load, pre_load

class GetJobParams(Schema):
    token = fields.String(required=False)
    city = fields.String(required=False)

    @pre_load
    def process_token(self, data, **kwargs):
        if not data.get("token"):
            return data
        
        data["token"] = data["token"].replace("Bearer ", "")
        return data

class GetJobWithKeyword(Schema):
    token = fields.String(required=False)
    search = fields.String(required=True)

    @pre_load
    def process_token(self, data, **kwargs):
        if not data.get("token"):
            return data
        
        data["token"] = data["token"].replace("Bearer ", "")
        return data
    
    @post_load
    def add_prefix(self, data, **kwargs):
        data["search"] = f"%{data['search']}%"
        return data

        