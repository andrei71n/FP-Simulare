from Domain.species import Species
from datetime import datetime

class RepoException(Exception):
    pass

class Repository:
    def __init__(self, filename:str):
        self.__filename = filename
        self.__elements = {}
        self.__read_from_file()

    def __read_from_file(self):
        try:
            with open(self.__filename, "r") as file:
                lines = file.readlines()
                for line in lines:
                    s_id, name, date, location, s_type, lifespan = line.strip().split(",")
                    s_id = int(s_id)
                    lifespan = int(lifespan)
                    year, month, day = date.split("/")
                    s_date = datetime(int(year), int(month), int(day))
                    self.__elements[s_id] = Species(s_id, name, s_date, location, s_type, lifespan)
        except IOError:
            raise RepoException

    def get_all(self):
        return list(self.__elements.values())
