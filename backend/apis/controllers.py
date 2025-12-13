def create_area_controller(query: dict)->dict:
    """建立新的地區資訊的控制器函式"""

    from backend.apis.usecases.create_areas.parameters import CreateAreaParams
    from backend.apis.usecases.create_areas.usecase import CreateAreaUseCase

    parameters = CreateAreaParams().load(query)
    usecase = CreateAreaUseCase()
    usecase.main(parameters)
    result = {"status": "success", "data": ""}
    
    return result

def get_jobs_in_area(query: dict)->dict:
    """獲得地區的所有工作"""
    from backend.apis.usecases.get_jobs.parameters import GetJobParams
    from backend.apis.usecases.get_jobs.usecase import GetJobUseCase
    from backend.apis.usecases.get_jobs.results import GetJobResult

    parameters = GetJobParams().load(query)
    jobs = GetJobUseCase().main(parameters)
    result = GetJobResult().main(jobs)
    result = {"status": "success", "data": result}

    return result

def get_jobs_with_keyword(query: dict)->dict:
    """根據使用者輸入的關鍵字搜尋對應職缺"""
    from backend.apis.usecases.get_jobs.parameters import GetJobWithKeyword
    from backend.apis.usecases.get_jobs.usecase import GetJobUseCase
    from backend.apis.usecases.get_jobs.results import GetJobResult

    parameters = GetJobWithKeyword().load(query)
    jobs = GetJobUseCase().main(parameters)
    result = GetJobResult().main(jobs)
    result = {"status": "success", "data": result}
    
    return result

def get_members(query: dict={})->dict:
    """獲取所有成員資訊"""
    from backend.apis.usecases.get_members.usecase import GetMemberUseCase
    from backend.apis.usecases.get_members.result import GetMemberResult

    members = GetMemberUseCase().main(query)
    result = GetMemberResult().main(members)
    result = {"status": "success", "data": result}

    return result

def execute_sql_command(query: dict)->dict:
    """根據使用者輸入的 SQL 指令進行資料庫操作"""
    from backend.apis.usecases.sql_query.parameters import QueryParams
    from backend.apis.usecases.sql_query.usecase import SQLQueryUseCase
    from backend.apis.usecases.sql_query.result import SQLQueryResult
    print(query)
    parameters = QueryParams().load(query)
    execute_result = SQLQueryUseCase().main(parameters)
    result = SQLQueryResult().main(execute_result)

    return result

