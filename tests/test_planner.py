from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from tests.base_test import BASE_URL, BaseSeleniumTest


class MealPlannerTests(BaseSeleniumTest):
    def test_07_planner_loads_days_and_ingredient_section(self):
        self.login()
        self.driver.get(f"{BASE_URL}/home-page/planner/")
        body_text = self.wait.until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        ).text
        self.assertIn("Weekly Meal Planner", body_text)
        self.assertIn("Breakfast", body_text)
        self.assertIn("Lunch", body_text)
        self.assertIn("Dinner", body_text)
        self.assertIn("Weekly Ingredient List", body_text)

    def test_08_week_navigation_changes_displayed_week(self):
        self.login()
        self.driver.get(f"{BASE_URL}/home-page/planner/")
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        initial_url = self.driver.current_url

        next_links = self.driver.find_elements(
            By.CSS_SELECTOR, "a[href*='?week=']"
        )
        self.assertTrue(len(next_links) > 0)
        next_links[-1].click()
        self.wait.until(lambda d: d.current_url != initial_url)
        self.assertIn("week=", self.driver.current_url)

    def test_09_add_custom_ingredient_to_weekly_list(self):
        self.login()
        self.driver.get(f"{BASE_URL}/home-page/planner/")
        name_input = self.wait.until(
            EC.presence_of_element_located((By.NAME, "new_name"))
        )
        qty_input = self.driver.find_element(By.NAME, "new_quantity")
        unit_input = self.driver.find_element(By.NAME, "new_unit")

        test_ingredient = "Selenium Test Olive Oil"
        name_input.clear()
        name_input.send_keys(test_ingredient)
        qty_input.clear()
        qty_input.send_keys("2")
        unit_input.clear()
        unit_input.send_keys("tbsp")

        parent_form = name_input.find_element(By.XPATH, "./ancestor::form[1]")
        submit_btn = parent_form.find_element(
            By.CSS_SELECTOR, "button[type='submit'], input[type='submit']"
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'}); arguments[0].click();",
            submit_btn,
        )

        self.wait.until(
            lambda d: any(
                (inp.get_attribute("value") or "").strip() == test_ingredient
                for inp in d.find_elements(By.CSS_SELECTOR, "input[name^='name_']")
            )
        )
