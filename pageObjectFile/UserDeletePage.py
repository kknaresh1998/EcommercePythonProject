from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.common.by import By


class UserDeletePage:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.user_delete = (By.XPATH,"//a[@href='/delete_account']")
        self.dismissAds = (By.ID,"dismiss-button")
        self.confirm_msg =(By.XPATH,f"//b[normalize-space()='Account Deleted!']")
        self.continur_button =(By.XPATH,"//a[@class='btn btn-primary']")

    def user_Delete(self):
        self.driver.implicitly_wait(10)
        self.driver.find_element(*self.user_delete).click()
        #self.driver.find_element(*self.dismissAds).click()
        #self.driver.switch_to.frame("ad_iframe")
        #shadow_host = self.driver.find_element(By.CSS_SELECTOR,"div#large-banner-rda-vanilla")
        #shadow_root = self.driver.execute_script("return arguments[0].shadowRoot", shadow_host)
        #shadow_root.find_element(By.CSS_SELECTOR, "#dismiss-button").click()
        #self.driver.switch_to.default_content()
        message_confirm = self.driver.find_element(*self.confirm_msg).text
        assert "ACCOUNT DELETED!" == message_confirm
        self.driver.find_element(*self.continur_button).click()


