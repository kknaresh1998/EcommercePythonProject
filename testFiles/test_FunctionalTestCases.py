import json
import os.path

import pytest
from selenium.webdriver.common.by import By
from pageObjectFile.UserSignUpPage import UserSignUpPage
from pageObjectFile.UserRegistrationPage import UserRegistrationPage
from pageObjectFile.UserDeletePage import UserDeletePage
from pageObjectFile.UserLoginPage import UserLoginPage

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
test_data_path = os.path.join(base_dir,'Data', 'test_FunctionalTestData.json')
#test_data_path = '../Data/test_FunctionalTestData.json' # ../ this will redirected to the main project level.
with open(test_data_path) as f:
    test_data = json.load(f)
    test_list = test_data["data"]


@pytest.mark.parametrize("test_list_items", test_list)
def test_userRegistration(browserInstance, test_list_items):
    driver = browserInstance
    driver.implicitly_wait(5)
    signup = UserSignUpPage(driver)
    signup.signUp(test_list_items["username"], test_list_items["emailid"])
    signup = UserRegistrationPage(driver)
    signup.signup_Form("Mr.", "Qewjksd@1234", "6", "April",
                       "1998", "Rahul", "Patil", "Ulwe, Navi Mumbai",
                       "India", "Maharashtra", "Navi Mumbai", "410206", "9884654822")
    #DeleteUser = UserDeletePage(driver)
    #DeleteUser.user_Delete()

@pytest.mark.parametrize("test_list_items", test_list)
def test_loginUser(browserInstance, test_list_items):
    driver = browserInstance
    driver.implicitly_wait(5)
    login = UserLoginPage(driver)
    print(login.get_title())
    login.login(test_list_items["emailid"], test_list_items["user_password"])


@pytest.mark.parametrize("test_list_items", test_list)
def test_loginUserDelete(browserInstance, test_list_items):
    driver = browserInstance
    driver.implicitly_wait(5)
    login = UserLoginPage(driver)
    login.login(test_list_items["emailid"], test_list_items["user_password"])
    delete_user = UserDeletePage(driver)
    delete_user.user_Delete()

@pytest.mark.smoke
def test_loginInvalidUser(browserInstance):
    driver = browserInstance
    driver.implicitly_wait(5)
    login = UserLoginPage(driver)
    login.login("Test2s@test.com", "test")
    login.loginErrorValidation()













