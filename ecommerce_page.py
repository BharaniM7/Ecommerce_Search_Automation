from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time

class EcommercePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # Locators
        self.search_input = (By.ID, "searchInput")
        self.search_button = (By.ID, "searchButton")
        self.no_results = (By.ID, "noResults")
        self.products_list = (By.CSS_SELECTOR, "#productList .product-card")
        
    def load_page(self, file_path):
        """Loads the local HTML file."""
        self.driver.get(file_path)
        
    def search_product(self, product_name):
        """Inputs the product name into the search box and clicks search."""
        search_field = self.wait.until(EC.presence_of_element_located(self.search_input))
        search_field.clear()
        # Handle string conversion natively in case float passed
        search_field.send_keys(str(product_name))
        
        button = self.wait.until(EC.element_to_be_clickable(self.search_button))
        button.click()
        
        # Slow down 5 seconds for every product search
        time.sleep(5)
        
    def verify_results_exist(self):
        """
        Validates the search results.
        Returns check on whether matching products were found.
        """
        # Give JS a moment to filter results (it's instant but let's be safe)
        time.sleep(0.5)
        
        # Check if the "No products found" message is displayed
        try:
            no_results_elem = self.driver.find_element(*self.no_results)
            # The CSS handles display: none/block
            if no_results_elem.is_displayed():
                return False
        except NoSuchElementException:
            pass # Element doesn't exist

        return True
        
    def scroll_page(self):
        """Scrolls down the page smoothly from first to last product."""
        # Ensure we start at the top
        self.driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(0.5)
        
        # Scroll down incrementally
        total_height = self.driver.execute_script("return document.body.scrollHeight")
        current_scroll = 0
        step = 300
        
        while current_scroll < total_height:
            self.driver.execute_script(f"window.scrollBy(0, {step});")
            current_scroll += step
            time.sleep(0.3)
            # Update total height in case dynamic content loads
            total_height = self.driver.execute_script("return document.body.scrollHeight")
