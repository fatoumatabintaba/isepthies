import unittest
from selenium import webdriver

class TestAbsences(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.base_url = "https://absent-tracker-isept.lovable.app"
        driver = self.driver
        # Connexion
        driver.get(self.base_url + "/login")
        driver.find_element("id", "email").send_keys("admin@isep.sn")
        driver.find_element("id", "password").send_keys("12345")
        driver.find_element("id", "loginBtn").click()

    def test_add_absence(self):
        driver = self.driver
        driver.get(self.base_url + "/absences/add")
        driver.find_element("id", "student_name").send_keys("Test Student")
        driver.find_element("id", "date").send_keys("2025-09-18")
        driver.find_element("id", "addBtn").click()
        self.assertIn("Test Student", driver.page_source)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
