import os
import logging
from utils.excel_reader import get_products
from utils.driver_setup import get_driver
from pages.ecommerce_page import EcommercePage

def setup_directories():
    for d in ['screenshots', 'reports', 'logs']:
        os.makedirs(d, exist_ok=True)

def setup_logging():
    logging.basicConfig(
        filename=os.path.join('logs', 'test_log.txt'),
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    return logging.getLogger()

def run_tests():
    setup_directories()
    logger = setup_logging()
    
    logger.info("Starting test execution.")
    print("Starting Main Execution Flow...")
    
    # 1. Read Product Data
    try:
        products = get_products(os.path.join('data', 'products.xlsx'))
        logger.info(f"Loaded {len(products)} products from Excel.")
    except Exception as e:
        logger.error(f"Failed to load products: {e}")
        return

    # 2. Setup WebDriver
    try:
        driver = get_driver()
        logger.info("WebDriver initialized.")
    except Exception as e:
        logger.error(f"Failed to initialize WebDriver: {e}")
        return

    # Clear/Create report file
    report_file = os.path.join('reports', 'report.txt')
    with open(report_file, 'w') as fh:
        fh.write("Ecommerce Test Execution Report\n")
        fh.write("="*30 + "\n")

    try:
        page = EcommercePage(driver)
        
        # Using relative to absolute path for the web app
        base_dir = os.path.dirname(os.path.abspath(__file__))
        file_url = f"file://{os.path.join(base_dir, 'web', 'index.html').replace(os.path.sep, '/')}"
        
        logger.info(f"Loading local web app: {file_url}")
        page.load_page(file_url)

        for product in products:
            logger.info(f"Searching for product: {product}")
            print(f"Testing search for: {product}")
            
            try:
                # Search
                page.search_product(product)
                
                # Scroll
                page.scroll_page()
                
                # Validate
                found = page.verify_results_exist()
                status = "PASS" if found else "FAIL"
                
                # Screenshot
                screenshot_path = os.path.join('screenshots', f"{product}_result.png")
                driver.save_screenshot(screenshot_path)
                
                # Log, Output, Report
                logger.info(f"Validation for {product}: {status}")
                print(f"Result for '{product}': {status}")
                
                with open(report_file, 'a') as fh:
                    fh.write(f"Product: {product} | Status: {status}\n")

            except Exception as e:
                # Error Handling: continue execution if one test fails
                logger.error(f"Error testing product {product}: {e}")
                print(f"Result for '{product}': ERROR")
                with open(report_file, 'a') as fh:
                    fh.write(f"Product: {product} | Status: ERROR\n")
                    
    finally:
        logger.info("Test execution finished. Closing browser.")
        print("Execution complete. Check logs/, reports/, and screenshots/ directories.")
        if driver:
            driver.quit()

if __name__ == '__main__':
    run_tests()
