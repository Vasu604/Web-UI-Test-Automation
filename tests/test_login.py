from utils.driver_setup import get_driver
from pages.login_page import LoginPage
from datetime import datetime


def test_login():

    driver = get_driver() # Creates the browser driver

    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)

    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    assert "inventory" in driver.current_url
    
    # real time screenshot of the login success
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    driver.save_screenshot(f"screenshots/login_{timestamp}.png")
    # driver.save_screenshot("screenshots/login_success.png")

    driver.quit()