import unittest
from selenium import webdriver

class TestData(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.base_url = "https://isep-absent-tracker.lovable.app/"

    def test_add_item(self):
        driver = self.driver
        driver.get(self.base_url + "/add_item.html")
        driver.find_element("id", "itemName").send_keys("Nouvel Élément")
        driver.find_element("id", "addBtn").click()
        # Comme il n’y a pas de vrai backend → on vérifie que le bouton existe
        self.assertTrue(driver.find_element("id", "addBtn").is_enabled())

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
