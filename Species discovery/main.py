from Service.service import SpeciesService
from Repository.repository import Repository
from UI.ui import UI
from Tests.tests import test_repository, test_service

def run():
    repo = Repository("species")
    service = SpeciesService(repo)
    ui = UI(service)
    ui.run()

def run_tests():
    test_repository.test_get_all()
    test_service.test_search()


if __name__ == '__main__':
    run()