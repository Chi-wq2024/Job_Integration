from db.models.jobs import Job
from db.models.members import Member
from db.connector import db
from db.models.member_job_fav import MemberJobFavorite


class GetMemberFavUsecase:

    def main(self, parameter):
        favorite_jobs = db.session.query(MemberJobFavorite, Job)\
                        .join(Job, MemberJobFavorite.job_id == Job.id)\
                        .join(Member, MemberJobFavorite.member_id == Member.id)\
                        .filter(MemberJobFavorite.member_id == parameter.get("member_id"))\
                        .all()

        return favorite_jobs