from Service.service import SpeciesService, NoSpeciesException

class UI:
    def __init__(self, service: SpeciesService):
        self.__service = service

    def print_menu(self):
        print("1. Show all species discovered before a specific date.")
        print("2. Print the most recent species from each species type and the average lifespan of all species of that type.")
        print("0. Exit")

    def ui_search_species_discovered_before_date(self):
        try:
            given_date = input("Enter date (YYYY/MM/DD): ")

            species = self.__service.search_species_discovered_before_date(given_date)
            print('\n')
            for spec in species:
                print(spec)
            print('\n')
        except NoSpeciesException:
            print("No species found.")

    def ui_most_recent_species_by_type(self):
        for types, name, media in self.__service.most_recent_species_by_type():
            print(f"{types} | {name} | {media}")

    def run(self):
        while True:
            try:
                self.print_menu()
                choice = int(input("Enter choice: "))
                match choice:
                    case 1:
                        self.ui_search_species_discovered_before_date()
                    case 2:
                        self.ui_most_recent_species_by_type()
                    case 0:
                        print("Bye")
                        break
                    case _:
                        print("Invalid input")
            except Exception as e:
                print(e)