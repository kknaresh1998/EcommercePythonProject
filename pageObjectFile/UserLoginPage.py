from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from util.BrowserUtil import BrowserUtils


class UserLoginPage(BrowserUtils):

    def __init__(self, driver: WebDriver):
        self.driver = driver
        super().__init__(driver)
        self.login_signup = (By.CSS_SELECTOR, "a[href='/login']")
        self.email = (By.XPATH,"//input[@data-qa='login-email']")
        self.password = (By.XPATH,"//input[@data-qa='login-password']")
        self.login_btn = (By.XPATH,"//button[@data-qa='login-button']")
        self.login_error = (By.XPATH,"//p[normalize-space()='Your email or password is incorrect!']")
        self.logout = (By.XPATH,"(//ul[@class='nav navbar-nav']/li/a)[4]")

    def login(self, user_Email, User_password):
        self.driver.find_element(*self.login_signup).click()
        self.driver.find_element(*self.email).send_keys(user_Email)
        self.driver.find_element(*self.password).send_keys(User_password)
        self.driver.find_element(*self.login_btn).click()

    def loginErrorValidation(self):
        wait = WebDriverWait(self.driver, 5)
        loginError =wait.until(EC.visibility_of_element_located(self.login_error)).text
        assert "Your email or password is incorrect!" == loginError

   # def logoutUser(self):





