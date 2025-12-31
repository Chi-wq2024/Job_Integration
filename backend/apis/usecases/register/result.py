class RegisterResult:
    @staticmethod
    def _process_register_info(raw_result: dict) -> dict:
        if "message" in raw_result.keys():
            result = {"success": False, "message": raw_result["message"]}
        if "data" in raw_result.keys():
            result = {"success": True, "data": raw_result["data"]}

        return result

    def main(self, raw_data: dict) -> dict:
        result = RegisterResult._process_register_info(raw_data)
        return result
