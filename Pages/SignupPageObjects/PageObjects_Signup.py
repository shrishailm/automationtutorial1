from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Signup:
    def __init__(self, driver):
        self.driver = driver
        self.pageTitle = (By.CLASS_NAME,"logo pull-left")
        self.signupButton = (By.CSS_SELECTOR, "a[href='/login']")
        self.signupName = (By.CSS_SELECTOR, "input[data-qa='signup-name']")
        self.signupEmail = (By.CSS_SELECTOR, "input[data-qa='signup-email']")
        self.singupButton = (By.CSS_SELECTOR, "button[data-qa='signup-button']")
        self.signupTitle = (By.NAME,"title")
        self.singupPassword = (By.NAME,"password")
        self.days =(By.ID,"days")
        self.months = (By.ID,"months")
        self.years = (By.ID,"years")
        self.firstName = (By.NAME,"first_name")
        self.lastName = (By.NAME,"last_name")
        self.address = (By.ID,"address1")
        self.countrySelection = (By.ID,"country")
        self.state = (By.ID,"state")
        self.city = (By.ID,"city")
        self.zipcode = (By.ID,"zipcode")
        self.mobileNumber = (By.ID,"mobile_number")
        self.createAccount = (By.XPATH,"//button[text()='Create Account']")
        self.message = (By.XPATH,"//b[text()='Account Created!']")
        self.Continue = (By.XPATH,"//a[text()='Continue']")


    def UIAssertions(self):
        #assert self.driver.current_url == "https://www.automationexercise.com"
        #PageTitle = self.driver.find_element(*self.pageTitle).text
        #assert PageTitle == "Automation Exercise"
        assert self.driver.find_element(By.CLASS_NAME,"fa fa-home").is_clickable


    def signupUser(self, usersingup):
        self.driver.find_element(*self.signupButton).click()
        self.driver.find_element(*self.signupName).send_keys(usersingup["Name"])
        self.driver.find_element(*self.signupEmail).send_keys(usersingup["Email"])
        self.driver.find_element(*self.singupButton).click()

    def AccountInformation(self,accountdata):
        self.driver.find_element(*self.signupTitle).click()
        self.driver.find_element(*self.singupPassword).send_keys(accountdata["password"])
        Select(self.driver.find_element(*self.days)).select_by_value("8")
        Select(self.driver.find_element(*self.months)).select_by_value("12")
        Select(self.driver.find_element(*self.years)).select_by_value("1998")
        self.driver.find_element(*self.firstName).send_keys(accountdata["firstName"])
        self.driver.find_element(*self.lastName).send_keys(accountdata["lastName"])
        self.driver.find_element(*self.address).send_keys(accountdata["address"])
        Select(self.driver.find_element(*self.countrySelection)).select_by_value("India")
        self.driver.find_element(*self.state).send_keys(accountdata["state"])
        self.driver.find_element(*self.city).send_keys(accountdata["city"])
        self.driver.find_element(*self.zipcode).send_keys(accountdata["zipcode"])
        self.driver.find_element(*self.mobileNumber).send_keys(accountdata["mobileNumber"])
        wait = WebDriverWait(self.driver,10)
        wait.until(EC.element_to_be_clickable(self.createAccount))
        self.driver.find_element(*self.createAccount).click()
        AccountStatus = self.driver.find_element(*self.message).text
        assert "CREATED!" in AccountStatus
        self.driver.find_element(*self.Continue).click()



