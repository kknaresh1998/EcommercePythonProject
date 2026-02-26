import time

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class UserRegistrationPage:

    def __init__(self, driver: WebDriver):
        self.driver = driver
        #self.user_title = (By.XPATH,"//label/div/span/input")
        self.password = (By.ID,"password")
        self.days = (By.ID,"days")
        self.months = (By.ID,"months")
        self.years = (By.ID,"years")
        self.checkbox_newsletter = (By.ID,"newsletter")
        self.checkbox_specialOffers = (By.ID,"optin")
        self.first_name = (By.ID,"first_name")
        self.last_name = (By.ID, "last_name")
        self.address = (By.ID,"address1")
        self.country = (By.ID,"country")
        self.state = (By.ID,"state")
        self.city = (By.ID,"city")
        self.zipcode = (By.ID,"zipcode")
        self.mobileNo = (By.ID,"mobile_number")
        self.create_account = (By.XPATH,"(//button[@class='btn btn-default'])[1]")
        self.confirmation = (By.XPATH,"//h2[@data-qa='account-created']/b")
        self.continue_button = (By.XPATH,"//a[@data-qa='continue-button']")



    def signup_Form(self, userTitle, create_password, day, month, year, firstName, lastName, address, country, state, city, zipcode, mobileNo):
        #genderId = self.driver.find_elements(*self.user_title)
        self.driver.find_element(
            By.XPATH, f"//label[normalize-space()='{userTitle}']"
        ).click()
        self.driver.find_element(*self.password).send_keys(create_password)
        wait = WebDriverWait(self.driver, 5) #from selenium.webdriver.support.ui import WebDriverWait.
        day_element = wait.until(EC.element_to_be_clickable(self.days))#from selenium.webdriver.support import expected_conditions as EC
        Select(day_element).select_by_visible_text(str(day))
        month_element = wait.until(EC.element_to_be_clickable(self.months))
        Select(month_element).select_by_visible_text(str(month))
        year_element = wait.until(EC.element_to_be_clickable(self.years))
        Select(year_element).select_by_visible_text(str(year))
        self.driver.find_element(*self.checkbox_newsletter).click()
        self.driver.find_element(*self.checkbox_specialOffers).click()
        self.driver.find_element(*self.first_name).send_keys(firstName)
        self.driver.find_element(*self.last_name).send_keys(lastName)
        self.driver.find_element(*self.address).send_keys(address)
        country_element = wait.until(EC.element_to_be_clickable(self.country))
        Select(country_element).select_by_visible_text(str(country))
        self.driver.find_element(*self.state).send_keys(state)
        self.driver.find_element(*self.city).send_keys(city)
        self.driver.find_element(*self.zipcode).send_keys(zipcode)
        self.driver.find_element(*self.mobileNo).send_keys(mobileNo)
        #self.driver.find_element(*self.create_account).click()
        wait.until(EC.element_to_be_clickable(self.create_account)).click()
        confirm_msg = self.driver.find_element(*self.confirmation).text
        print(confirm_msg)
        assert "ACCOUNT CREATED!" == confirm_msg
        self.driver.find_element(*self.continue_button).click()














