from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Objects.Open_Account_Objects import OpenAccountObjects
from selenium.webdriver.support.ui import Select
import time

class OpenAccountFunctions(OpenAccountObjects):

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,30)    



    def open_account(self):
        time.sleep(4)
        self.wait.until(EC.element_to_be_clickable(self.acc)).click()
        time.sleep(3)


    def select_cust(self):
        time.sleep(3)
        elem1 = self.wait.until(EC.element_to_be_clickable(self.customer))
        select = Select(elem1)
        with open("config.txt", "r") as f:
            full_name = f.read().strip()
        select.select_by_visible_text(full_name)
        time.sleep(4)


    def select_curr(self):
        time.sleep(3)
        elem2 = self.wait.until(EC.element_to_be_clickable(self.currency))
        select = Select(elem2)
        select.select_by_visible_text("Rupee")
        time.sleep(4)

    def click_submit(self):
        self.wait.until(EC.element_to_be_clickable(self.process)).click()
        time.sleep(4)


    def verify(self):
        self.wait.until(EC.alert_is_present())
        alert= self.driver.switch_to.alert
        print("Alert Text :", alert.text)
        alert.accept()

           


