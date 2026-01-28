from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Objects.Add_Customer_Objects import AddCustomerObjects
from Data.Add_Customer_Data import AddCustomerPageMother
import time


class AddCustomerFunctions(AddCustomerObjects):

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,30)
        self.customer_data = AddCustomerPageMother().get()



    def open_login(self):
        time.sleep(4)
        self.wait.until(EC.presence_of_element_located(self.login))
        self.wait.until(EC.element_to_be_clickable(self.login)).click()
        time.sleep(3)


    def add_customer(self):
        time.sleep(4)
        self.wait.until(EC.element_to_be_clickable(self.add)).click()
        time.sleep(3)
        print("Form opened")


    def enter_first(self):
        self.first_name = self.customer_data.CustomerData.first
        self.driver.find_element(*self.first).send_keys(self.first_name)
        time.sleep(3)

    def enter_last(self):
        last_name = self.customer_data.CustomerData.last
        self.driver.find_element(*self.last).send_keys(last_name)
        time.sleep(3)

        full_name = self.first_name + " " + last_name
        with open("config.txt", "w") as f:
            f.write(full_name)

    def enter_code(self):
        self.driver.find_element(*self.code).send_keys(self.customer_data.CustomerData.code)
        time.sleep(3)

    def click_submit(self):
        self.driver.find_element(*self.submit).click()
        time.sleep(2)

    def verify(self):
        self.wait.until(EC.alert_is_present())
        alert= self.driver.switch_to.alert
        print("Alert Text :", alert.text)
        alert.accept()
        time.sleep(3)

    

           


