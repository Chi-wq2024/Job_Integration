from apscheduler.schedulers.blocking import BlockingScheduler

from schedulers.usecases.scraper_of_104.usecase import Scraper104Usecase
from schedulers.usecases.scraper_of_1111.usecase import Scraper1111Usecase

def scraper_of_104():
    usecase = Scraper104Usecase()
    usecase.execute()

def scraper_of_1111():
    usecase = Scraper1111Usecase()
    usecase.execute()

if __name__ == "__main__":
    # scraper_of_104()
    # scraper_of_1111()
    scheduler = BlockingScheduler()
    scheduler.add_job(scraper_of_104, 'interval', hours=0.5)
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()