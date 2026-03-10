import pytest

from Pages.SignupPageObjects.PageObjects_Signup import Signup
from Tests.SignupPageTests.conftest import singupData, AccountData

def test_UICheck(browser_instance):
    driver = browser_instance

    UIassert = Signup(driver)
    UIassert.UIAssertions()


@pytest.mark.parametrize("usersingup",singupData)
def test_userSignup(browser_instance,usersingup):
    driver = browser_instance

    userSignUp = Signup(driver)
    userSignUp.signupUser(usersingup)

@pytest.mark.parametrize("accountdata",AccountData)
def test_userAccountInfo(browser_instance,accountdata):
    driver = browser_instance

    AccountCreation = Signup(driver)
    AccountCreation.AccountInformation(accountdata)


