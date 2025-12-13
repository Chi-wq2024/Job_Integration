import psycopg2

from backend.config import config

class SQLConnector:
    @classmethod
    def get_connection(cls):
        return psycopg2.connect(
            host=config.DB_HOST,
            user=config.DB_USERNAME,
            password=config.DB_PASSWORD,
            dbname=config.DB_NAME,
        )
    
class SQLHelper:

    def query(self, sql_command: str):
        """執行 SELECT 操作"""

        db_conn = SQLConnector.get_connection()
        try:
            with db_conn.cursor() as cursor:
                cursor.execute(sql_command)
                result = {
                    "success": True,
                    "data": {
                        "rows": cursor.rowcount,
                        "headers": [col[0] for col in cursor.description],
                        "data":cursor.fetchall()
                    }
                }
                return result
        except Exception as err:
            db_conn.rollback()
            result = {
                "success": False,
                "message": err
            }
            return result
        finally:
            db_conn.close()

    def execute(self, sql_command: str):
        """用於執行 UPDATE, DELETE, DROP 等操作"""

        db_conn = SQLConnector.get_connection()
        try:
            with db_conn.cursor() as cursor:
                cursor.execute(sql_command)
                db_conn.commit()
                result = {
                    "success": True,
                    "data": cursor.rowcount
                }
                return result
        except Exception as err:
            db_conn.rollback()
            result = {
                "success": False,
                "message": err
            }
        finally:
            db_conn.close()