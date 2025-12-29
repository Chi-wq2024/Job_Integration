from marshmallow import Schema, fields, post_load

class AddJobAsUserFavoriteParameter(Schema):
    job_id = fields.Integer(required=True)
    token = fields.String(required=True)

    @post_load
    def process_raw_token(self, data, **kwargs) -> str:
        """處理前端傳來的原始 token，去除 'Bearer ' 前綴"""
        raw_token = data.get("token")
        if raw_token.startswith("Bearer "):
            data["token"] = raw_token.replace("Bearer ", "")
        
        return data