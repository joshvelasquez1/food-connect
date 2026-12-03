from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from tests.base_test import BASE_URL, BaseSeleniumTest


class RecipeSearchTests(BaseSeleniumTest):
    def test_04_recipes_page_loads(self):
        self.login()
        self.driver.get(f"{BASE_URL}/recipes/")
        heading = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "h1"))
        )
        self.assertIn("Find Recipes", heading.text)

    def test_05_search_recipes_by_name_updates_ui(self):
        self.login()
        self.driver.get(f"{BASE_URL}/recipes/")
        query_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "recipeQuery"))
        )
        query_input.clear()
        query_input.send_keys("chicken")
        self.driver.find_element(
            By.CSS_SELECTOR, "#recipeSearchForm button[type='submit']"
        ).click()

        self.wait.until(
            lambda d: d.find_element(By.ID, "message").text.strip() != ""
            or len(d.find_elements(By.CSS_SELECTOR, "#recipeResults .card")) > 0
        )

    def test_06_search_recipes_by_ingredient_updates_ui(self):
        self.login()
        self.driver.get(f"{BASE_URL}/recipes/")
        ingredient_input = self.wait.until(
            EC.presence_of_element_located((By.ID, "ingredientQuery"))
        )
        ingredient_input.clear()
        ingredient_input.send_keys("chicken")
        self.driver.find_element(
            By.CSS_SELECTOR, "#ingredientSearchForm button[type='submit']"
        ).click()

        self.wait.until(
            lambda d: d.find_element(By.ID, "message").text.strip() != ""
            or len(d.find_elements(By.CSS_SELECTOR, "#recipeResults .card")) > 0
        )