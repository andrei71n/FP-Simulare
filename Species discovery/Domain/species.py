from datetime import date


from datetime import datetime

class Species:
    def __init__(self, species_id: int, name: str, date: datetime, location: str, species_type: str, lifespan: int):
        self.__species_id = species_id
        self.__name = name
        self.__date = date
        self.__location = location
        self.__species_type = species_type
        self.__lifespan = lifespan

    def get_id(self):
        return self.__species_id

    def get_name(self):
        return self.__name

    def get_datee(self):
        return self.__date

    def get_location(self):
        return self.__location

    def get_species_type(self):
        return self.__species_type

    def get_lifespan(self):
        return self.__lifespan

    def __str__(self) -> str:
        return f"Species ID: {self.__species_id} | Name: {self.__name} | Date: {self.__date} | Location: {self.__location} | Type: {self.__species_type} | Lifespan: {self.__lifespan}"
