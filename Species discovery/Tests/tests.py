from Repository.repository import Repository
from unittest import TestCase
from Service.service import SpeciesService

class test_repository(TestCase):
    def setUp(self) -> None:
        self.test_file_name = "test_species"
        self.repo = Repository(self.test_file_name)

    def test_get_all(self):
        all_species = self.repo.get_all()
        assert len(all_species) == 3
        assert all_species[0].get_id() == 1
        assert all_species[1].get_name() == "Bird"
        assert all_species[2].get_location() == "France"
        assert all_species[0].get_lifespan() == 10
        assert all_species[1].get_species_type() == "bird"

class test_service(TestCase):
    def setUp(self) -> None:
        self.test_file_name = "test_species"
        self.repo = Repository(self.test_file_name)
        self.service: SpeciesService = SpeciesService(self.repo)

    def test_search(self):
        result = self.service.search_species_discovered_before_date("2022/03/02")
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0].get_id(), 1)
        self.assertEqual(result[1].get_id(), 2)

