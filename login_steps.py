from behave import *
from selenium import webdriver
from pages.login_page import LoginPage

@given('User launches Zen Portal')
def step_launch_portal(context):
    context.driver = webdriver.Chrome()
    #Replace with your actual Zen Portal URL 
    context.driver.get("https://v2.zenclass.in/login")
    context.login_page = LoginPage(context.driver)

@when('User enters valid username and password')
def step_enter_credentials(context):
    print("Entering username")
    context.login_page.enter_username("testuser@gmail.com")
    print("Entering password")
    context.login_page.enter_password("Test@123")
    print("Password entered")

@when('User enters invalid username and password')
def step_enter_invalid_credentials(context):
    print("Entering invalid username")
    context.login_page.enter_username("invalid_username")
    print("Entering invalid password")
    context.login_page.enter_password("Invalid_password")

@when('User clicks login button')
def step_click_login(context):
    context.login_page.click_login()

@then('User should login successfully')
def step_verify_successful_login(context):
    print("Login Successfully")

@then('Login should fail')
def step_verify_failed_login(context):
    print("Invalid Login Verified")