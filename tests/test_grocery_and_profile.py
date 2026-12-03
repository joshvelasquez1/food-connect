from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from tests.base_test import BASE_URL, TEST_EMAIL, BaseSeleniumTest


class GroceryAndProfileTests(BaseSeleniumTest):
    def test_10_grocery_list_page_renders(self):
        self.login()
        self.driver.get(f"{BASE_URL}/list/")
        body_text = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        ).text
        self.assertIn("My Grocery List", body_text)
        self.assertIn("Shopping Items", body_text)

    def test_11_profile_shows_user_and_saves_preferences(self):
        self.login()
        self.driver.get(f"{BASE_URL}/profile-page/")

        email_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "email"))
        )
        self.assertEqual(email_input.get_attribute("value"), TEST_EMAIL)

        checkboxes = self.driver.find_elements(
            By.CSS_SELECTOR, "input[type='checkbox'][name='dietary_restrictions']"
        )
        self.assertTrue(len(checkboxes) > 0)

        first_box = checkboxes[0]
        box_id = first_box.get_attribute("id")
        original_state = first_box.is_selected()

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();",
            first_box,
        )

        save_btn = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();",
            save_btn,
        )

        refreshed_box = self.wait.until(
            EC.presence_of_element_located((By.ID, box_id))
        )
        self.assertEqual(refreshed_box.is_selected(), not original_state)

        # Restore original checkbox state so the test account stays clean
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();",
            refreshed_box,
        )

        restore_btn = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();",
            restore_btn,
        )
        self.wait.until(EC.presence_of_element_located((By.ID, "email")))