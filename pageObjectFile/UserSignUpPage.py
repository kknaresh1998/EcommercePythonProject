from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from util.BrowserUtil import BrowserUtils


class UserSignUpPage(BrowserUtils):

    def __init__(self, driver: WebDriver):#use driver: WebDriver to activate action method driver.
        self.driver = driver
        self.login_signup = (By.CSS_SELECTOR, "a[href='/login']")
        super().__init__(driver) #-- To activate browser util file driver.
        self.username = (By.XPATH, "//input[@type='text']")
        self.emailid = (By.XPATH, "(//input[@data-qa='signup-email'])[1]")
        self.signup = (By.XPATH, "//button[@data-qa='signup-button']")

    def signUp(self, userName, emailId):
        self.driver.find_element(*self.login_signup).click()
        self.driver.find_element(*self.username).send_keys(userName)
        self.driver.find_element(*self.emailid).send_keys(emailId)
        self.driver.find_element(*self.signup).click()






