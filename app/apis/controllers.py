def create_area_controller(query: dict) -> dict:
    """建立新的地區資訊的控制器函式"""

    from app.apis.usecases.create_areas.parameters import CreateAreaParams
    from app.apis.usecases.create_areas.usecase import CreateAreaUseCase

    parameters = CreateAreaParams().load(query)
    usecase = CreateAreaUseCase()
    result = usecase.main(parameters)
    
    return result

def get_jobs_in_area():
    pass