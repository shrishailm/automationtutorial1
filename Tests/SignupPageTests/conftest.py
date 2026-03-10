import json

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

Data = 'SignupData.json'
with open(Data)as f:
    signupdata = json.load(f)

singupData = signupdata["Singup"]
AccountData = signupdata["Account"]


@pytest.fixture(scope='session')
def browser_instance():
    driver = webdriver.Chrome()
    driver.get("https://www.automationexercise.com/")
    driver.maximize_window()
    yield driver
    driver.quit()
