from Service.service import SpeciesService, NoSpeciesException

class UI:
    def __init__(self, service: SpeciesService):
        self.__service = service

    def print_menu(self):
        print("1. Show all species discovered before a specific date.")
        print("2. smth")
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

    def run(self):
        while True:
            try:
                self.print_menu()
                choice = int(input("Enter choice: "))
                match choice:
                    case 1:
                        self.ui_search_species_discovered_before_date()
                    case 2:
                        pass
                    case 0:
                        print("Bye")
                        break
                    case _:
                        print("Invalid input")
            except Exception as e:
                print(e)