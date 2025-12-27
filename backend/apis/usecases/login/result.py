class LoginResult:

    @staticmethod
    def _process_login_info(raw_result: dict) -> dict:
        if "message" in raw_result.keys() and raw_result["message"] == "Email not found.":
            result = {"success": True, "message": raw_result["message"]}
        if "token" in raw_result.keys():
            result = {"success": True, "token": raw_result["token"]}

        return result
    
    def main(self, raw_data: dict) -> dict:
        result = LoginResult._process_login_info(raw_data)
        return result