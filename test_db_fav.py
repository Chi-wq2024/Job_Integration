# test_db_fav.py

from sqlalchemy.orm import Session
from app.db.connector import db 
from app.db.models.members import Member 
from app.db.models.member_job_fav import MemberJobFavorite
from app.db.models.jobs import Job 

# ----------------- 測試資料寫入 -----------------

def test_data_insertion(session: Session) -> int:
    # 插入一個會員
    new_member = Member(
        username="test_user_01",
        email="test_01@example.com",
        password_hash="hashedpassword123" 
    )

    try:
        session.add(new_member)
        session.commit()
        print(f"✅ 會員創建成功，ID: {new_member.id}")
        print(f"   created_at 欄位：{new_member.created_at}") 
        
        # 插入收藏紀錄 (假設 Job ID 為 1)
        TEST_JOB_ID = 1 
        new_favorite = MemberJobFavorite(
            member_id=new_member.id,
            job_id=TEST_JOB_ID
        )
        session.add(new_favorite)
        session.commit()
        print(f"✅ 收藏紀錄創建成功：會員 {new_member.id} 收藏了 職缺 {TEST_JOB_ID}")
        
        return new_member.id
    
    except Exception as e:
        session.rollback()
        print(f"❌ 資料插入失敗，請檢查模型和資料庫連線: {e}")
        return 0

# ----------------- 驗證多對多關聯 -----------------

def test_relationships(session: Session, member_id: int):
    
    # 1. 透過會員 (Member) 查詢收藏的職缺
    member = session.query(Member).get(member_id)
    print(f"\n--- 測試關聯 1: 會員查詢收藏 ---")
    if member and member.job_favorites:
        print(f"✅ 會員 {member.username} 成功查詢到 {len(member.job_favorites)} 筆收藏。")
        for fav in member.job_favorites:
            print(f"   - 收藏了 Job ID: {fav.job_id} (收藏時間: {fav.favorited_at})")
    else:
        print("❌ 透過會員模型查詢收藏失敗或無資料。")

    # 2. 透過職缺 (Job) 查詢收藏它的會員
    TEST_JOB_ID = 1 
    job = session.query(Job).get(TEST_JOB_ID)
    print(f"\n--- 測試關聯 2: 職缺查詢被收藏情況 ---")
    if job and job.member_favorites:
        print(f"✅ 職缺 ID {job.id} 成功被 {len(job.member_favorites)} 位會員收藏。")
        for fav in job.member_favorites:
            print(f"   - 被 會員 ID: {fav.member_id} 收藏。")
    else:
        print("❌ 透過職缺模型查詢被收藏情況失敗或無資料。")

# ----------------- 主執行函數 -----------------

if __name__ == "__main__":
    session: Session = db.session_factory()
    
    # 執行插入測試，並獲取測試會員 ID
    member_id = test_data_insertion(session)
    session.close()

    if member_id > 0:
        session = db.session_factory()
        # 執行關聯性測試
        test_relationships(session, member_id)
        session.close()
    
    print("\n--- 測試完成 ---")