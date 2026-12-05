from datetime import datetime

from Repository.repository import Repository

class NoSpeciesException(Exception):
    pass

class SpeciesService:
    def __init__(self, repo: Repository):
        self.__repo = repo

    def search_species_discovered_before_date(self, date: str):
        year, month, day = date.strip().split("/")
        s_date = datetime(int(year), int(month), int(day))

        all_species = self.__repo.get_all()
        result = []
        for spec in all_species:
            if spec.get_datee() < s_date:
                result.append(spec)

        if not result:
            raise NoSpeciesException

        return result


