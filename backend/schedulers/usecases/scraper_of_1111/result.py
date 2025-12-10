from marshmallow import Schema, fields


class ScraperResultSchema(Schema):
    title = fields.String(required=True)
    job_link = fields.String(required=True)
    company = fields.String(required=True)
    content = fields.String(required=True)
    address = fields.String(required=True)
    salary = fields.String(required=True)
    edu_condition = fields.String(required=True)
    exp_condition = fields.String(required=True)
    applyer_count = fields.Int(required=True)