from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Objects.Deposit_Objects import DepositObjects
from selenium.webdriver.support.ui import Select
import time


class DepositFunctions(DepositObjects):

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,30)
        

    def open_login(self):
        time.sleep(4)
        self.wait.until(EC.presence_of_element_located(self.customer))
        self.wait.until(EC.element_to_be_clickable(self.customer)).click()
        time.sleep(3)


    def search_name(self):

        elem1 = self.wait.until(EC.visibility_of_element_located(self.name))
        time.sleep(3)
        elem1.click()
        select = Select(elem1)
        time.sleep(3)
        with open("config.txt", "r") as f:
            full_name = f.read().strip()
        select.select_by_visible_text(full_name)


    def click_login(self):
        time.sleep(4)
        self.wait.until(EC.presence_of_element_located(self.login))
        self.wait.until(EC.element_to_be_clickable(self.login)).click()
        time.sleep(3)


    def deposit_money(self):
        time.sleep(4)
        self.driver.find_element(*self.deposit).click()
        time.sleep(2)
        self.wait.until(EC.presence_of_element_located(self.amount))
        self.driver.find_element(*self.amount).send_keys("1000")
        time.sleep(3)
        self.wait.until(EC.element_to_be_clickable(self.deposit_btn)).click()


           


