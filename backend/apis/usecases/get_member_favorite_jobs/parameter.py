from marshmallow import Schema, fields

class GetMemberFavoriteJobsParameter(Schema):
    member_id = fields.Integer(required=True)