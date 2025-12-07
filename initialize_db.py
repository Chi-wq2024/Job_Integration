# 匯入連線引擎和 Base
from app.db.connector import db, DECLARATIVE_BASE 

# 匯入所有模型，確保它們被 SQLAlchemy 追蹤
# 這裡使用 app.db.models 的 __init__.py 來一次性匯入所有模型
from app.db.models import Area, Job, Member, MemberJobFavorite 

def create_database_tables():
    """
    執行 create_all 來建立所有定義在 Base 上的資料表
    """
    # 執行所有繼承自 DECLARATIVE_BASE 的模型來建立資料表
    DECLARATIVE_BASE.metadata.create_all(bind=db.engine)
    print("資料表結構 (包含 members 和 favorites) 已成功建立或更新。")


if __name__ == "__main__":
    # 只有當直接執行這個檔案時，才會執行資料表創建
    create_database_tables()