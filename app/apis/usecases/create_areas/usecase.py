from app.db.models.areas import Area


class CreateAreaUseCase:
    def check_exist(self, parameters: dict)->bool:
        """確認地區是否已存在於資料庫中"""
        area_exists = bool(Area.get_area(**parameters))
        return area_exists 
    
    def create_area(self, parameters: dict)->None:
        """建立新的地區資訊到資料庫中"""
        Area.insert_area(**parameters)

    def main(self, parameters: dict) -> dict:
        """建立新的地區資訊"""

        # 1. 確定該地區尚未建立到資料庫中
        if self.check_exist(parameters):
            return {"status": "failed", "message": "Area already exists."}
        
        # 2. 建立新的地區資訊
        self.create_area(parameters)

        # 3. 回傳建立結果
        return {"status": "success", "message": "Area created successfully."}