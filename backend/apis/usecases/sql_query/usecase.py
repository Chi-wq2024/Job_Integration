from backend.db.sql_helper import SQLHelper

class SQLQueryUseCase:
    def main(self, parameters: dict):
        sql_helper = SQLHelper()
        sql_command: str = parameters.get("sql_query", "")

        if not sql_command:
            result = {
                "success": True,
                "data": {}
            }
        elif sql_command.lower().strip().startswith("select"):
            result = sql_helper.query(sql_command)
        elif sql_command.lower().strip().startswith(("update", "delete", "drop")):
            sql_helper.execute(sql_command)
        else:
            result = {
                "success": False,
                "message": "Command is not valid."
            }
        
        return result
