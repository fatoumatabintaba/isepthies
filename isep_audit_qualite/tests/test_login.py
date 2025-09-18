import unittest
from selenium import webdriver
import time

class TestLogin(unittest.TestCase):

    def setUp(self):
        self.start_time = time.time()   # début du test
        self.driver = webdriver.Chrome()
        self.base_url = "https://absent-tracker-isept.lovable.app"

    def test_login_success(self):
        driver = self.driver
        driver.get(self.base_url + "/login")
        driver.find_element("id", "email").send_keys("diabesow47@gmail.com")
        driver.find_element("id", "password").send_keys("782144997")
        driver.find_element("id", "loginBtn").click()
        self.assertIn("/dashboard", driver.current_url)

    def test_login_failure(self):
        driver = self.driver
        driver.get(self.base_url + "/login")
        driver.find_element("id", "email").send_keys("wrong@isep.sn")
        driver.find_element("id", "password").send_keys("badpass")
        driver.find_element("id", "loginBtn").click()
        error_message = driver.find_element("id", "error").text
        self.assertIn("incorrect", error_message.lower())

    def tearDown(self):
        elapsed = time.time() - self.start_time
        print(f"\n⏱ Temps du test {self.id()}: {elapsed:.2f} secondes")
        self.driver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=2)
