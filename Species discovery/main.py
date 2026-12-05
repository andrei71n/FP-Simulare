from Service.service import SpeciesService
from Repository.repository import Repository
from UI.ui import UI

def run():
    repo = Repository("species")
    service = SpeciesService(repo)
    ui = UI(service)
    ui.run()

if __name__ == '__main__':
    run()