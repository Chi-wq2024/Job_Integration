class SQLQueryResult:
    def main(self, execute_result: dict):

        if execute_result.get("success"):
            result = {"status": "success", "data": execute_result.get("data")}
        elif not execute_result.get("success"):
            result = {"status": "fail", "reason": execute_result.get("message")}
        else:
            result = {"status": "fail", "reason": "Situation can't identify."}
        
        return result