import unittest
from selenium import webdriver

class TestNavigation(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.base_url = "https://absent-tracker-isept.lovable.app"

    def test_home_redirects(self):
        driver = self.driver
        driver.get(self.base_url)
        self.assertIn("Absent Tracker", driver.title)

    def test_login_link(self):
        driver = self.driver
        driver.get(self.base_url)
        login_link = driver.find_element("link text", "Connexion")
        login_link.click()
        self.assertIn("/login", driver.current_url)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
