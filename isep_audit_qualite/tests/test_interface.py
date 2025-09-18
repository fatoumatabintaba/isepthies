import unittest
from selenium import webdriver

class TestInterface(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.base_url = "https://absent-tracker-isept.lovable.app"

    def test_login_button_disabled(self):
        driver = self.driver
        driver.get(self.base_url + "/login")
        button = driver.find_element("id", "loginBtn")
        self.assertTrue(button.is_enabled())  # ou False si bouton désactivé avant saisie

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
