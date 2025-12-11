from backend.db.models.areas import Area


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
    from backend.apis.usecases.get_jobs.parameters import GetJobWithKeyword
    from backend.apis.usecases.get_jobs.usecase import GetJobUseCase
    from backend.apis.usecases.get_jobs.results import GetJobResult

    parameters = GetJobWithKeyword().load(query)
    jobs = GetJobUseCase().main(parameters)
    result = GetJobResult().main(jobs)
    result = {"status": "success", "data": result}
    
    return result