from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from tests.base_test import BASE_URL, BaseSeleniumTest


class AuthAndHomeTests(BaseSeleniumTest):
    def test_01_valid_login_redirects_to_home(self):
        self.login()
        heading = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )
        self.assertIn("Welcome", heading.text)

    def test_02_invalid_login_shows_error(self):
        self.driver.get(f"{BASE_URL}/")
        email_input = self.wait.until(
            EC.presence_of_element_located((By.NAME, "email"))
        )
        password_input = self.driver.find_element(By.NAME, "password")
        submit_btn = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        email_input.clear()
        email_input.send_keys("test@example.com")
        password_input.clear()
        password_input.send_keys("WrongPassword999!")
        self.wait.until(EC.element_to_be_clickable(submit_btn)).click()

        alert = self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, ".alert-danger"))
        )
        self.assertIn("Invalid email or password", alert.text)
        self.assertNotIn("/home/", self.driver.current_url)

    def test_03_home_cards_and_recent_recipes_render(self):
        self.login()
        body_text = self.driver.find_element(By.TAG_NAME, "body").text
        self.assertIn("Find Recipes", body_text)
        self.assertIn("Plan Meals", body_text)
        self.assertIn("View Grocery List", body_text)
        self.assertIn("Your Recent Recipes", body_text)