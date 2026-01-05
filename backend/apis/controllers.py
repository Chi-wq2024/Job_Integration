def create_area_controller(query: dict)->dict:
    """建立新的地區資訊的控制器函式"""

    from apis.usecases.create_areas.parameters import CreateAreaParams
    from apis.usecases.create_areas.usecase import CreateAreaUseCase

    parameters = CreateAreaParams().load(query)
    usecase = CreateAreaUseCase()
    usecase.main(parameters)
    result = {"status": "success", "data": ""}
    
    return result

def get_jobs_in_area(query: dict)->dict:
    """獲得地區的所有工作"""
    from apis.usecases.get_jobs.parameters import GetJobParams
    from apis.usecases.get_jobs.usecase import GetJobUseCase
    from apis.usecases.get_jobs.results import GetJobResult

    parameters = GetJobParams().load(query)
    jobs = GetJobUseCase().main(parameters)
    result = GetJobResult().main(jobs)
    result = {"status": "success", "data": result}

    return result

def get_jobs_with_keyword(query: dict)->dict:
    """根據使用者輸入的關鍵字搜尋對應職缺"""
    from apis.usecases.get_jobs.parameters import GetJobWithKeyword
    from apis.usecases.get_jobs.usecase import GetJobUseCase
    from apis.usecases.get_jobs.results import GetJobResult

    parameters = GetJobWithKeyword().load(query)
    jobs = GetJobUseCase().main(parameters)
    result = GetJobResult().main(jobs)
    result = {"status": "success", "data": result}
    
    return result

def add_job_as_user_favorite(query: dict)->dict:
    """使用者將職缺加入收藏"""
    from apis.usecases.add_job_as_user_favorite.parameter import AddJobAsUserFavoriteParameter
    from apis.usecases.add_job_as_user_favorite.usecase import AddJobAsUserFavoriteUseCase
    parameters = AddJobAsUserFavoriteParameter().load(query)
    result = AddJobAsUserFavoriteUseCase().main(parameters)

    return result


def get_members(query: dict={})->dict:
    """獲取所有成員資訊"""
    from apis.usecases.get_members.usecase import GetMemberUseCase
    from apis.usecases.get_members.result import GetMemberResult

    members = GetMemberUseCase().main(query)
    result = GetMemberResult().main(members)
    result = {"status": "success", "data": result}

    return result

def get_member_favorite_jobs(member_id: int):
    """獲取使用者的收藏職缺資訊"""
    from apis.usecases.get_member_favorite_jobs.parameter import GetMemberFavoriteJobsParameter
    from apis.usecases.get_member_favorite_jobs.usecase import GetMemberFavUsecase
    from apis.usecases.get_member_favorite_jobs.result import GetMemberFavResult

    query = {"member_id": member_id}
    parameter = GetMemberFavoriteJobsParameter().load(query)
    raw_result = GetMemberFavUsecase().main(parameter)
    result = GetMemberFavResult().main(raw_result)

    return result

def execute_sql_command(query: dict)->dict:
    """根據使用者輸入的 SQL 指令進行資料庫操作"""
    from apis.usecases.sql_query.parameters import QueryParams
    from apis.usecases.sql_query.usecase import SQLQueryUseCase
    from apis.usecases.sql_query.result import SQLQueryResult

    parameters = QueryParams().load(query)
    execute_result = SQLQueryUseCase().main(parameters)
    result = SQLQueryResult().main(execute_result)

    return result

def login(query: dict)->dict:
    """使用者登入"""
    from apis.usecases.login.parameters import LoginParam
    from apis.usecases.login.usecase import LoginUsecase
    from apis.usecases.login.result import LoginResult

    parameters = LoginParam().load(query)
    raw_result = LoginUsecase().main(parameters)
    result = LoginResult().main(raw_result)

    return result

def register(query: dict)->dict:
    """使用者註冊"""
    from apis.usecases.register.parameters import RegisterParam
    from apis.usecases.register.usecase import RegisterUsecase
    from apis.usecases.register.result import RegisterResult

    parameters = RegisterParam().load(query)
    raw_result = RegisterUsecase().main(parameters)
    result = RegisterResult().main(raw_result)

    return result

def get_user_info(token: str)->dict:
    """獲取使用者資訊"""
    from apis.usecases.get_user_info.usecase import GetUserInfoUsecase

    result = GetUserInfoUsecase().main(token)

    return result