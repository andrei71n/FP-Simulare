from datetime import datetime

from Domain.species import Species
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
            if spec.get_date() < s_date:
                result.append(spec)

        if not result:
            raise NoSpeciesException

        return result

    def most_recent_species_by_type(self):
        all_species = self.__repo.get_all()
        groups = {}
        for species in all_species:
            s_type = species.get_species_type()
            if s_type not in groups:
                groups[s_type] = []
            groups[s_type].append(species)

        result = []
        for types, species in groups.items():
            most_recent = species[0]
            total = 0
            for specie in species:
                total += specie.get_lifespan()
                if specie.get_date() > most_recent.get_date():
                    most_recent = specie

            media = int(total / len(species))
            result.append((types, most_recent.get_name(), media))
        return result




