import unittest
from aims.dvd import DigitalVideoDisc
from aims.search import search_by_category, search_by_title


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.items = [
            DigitalVideoDisc(title="The Lion King", category="Animation", cost=19.95),
            DigitalVideoDisc(title="Star Wars", category="Science Fiction", cost=24.95),
            DigitalVideoDisc(title="Aladdin", category="Animation", cost=18.99),
        ]

    def test_search_by_category_found(self):
        result = search_by_category(self.items, "animation")
        self.assertEqual([d.title for d in result], ["The Lion King", "Aladdin"])

    def test_search_by_category_not_found(self):
        result = search_by_category(self.items, "horror")
        self.assertEqual(result, [])

    def test_search_by_title_multiple_spaces(self):
        result = search_by_title(self.items, "the  lion")
        self.assertEqual([d.title for d in result], ["The Lion King"])

if __name__ == "__main__":
    unittest.main()
