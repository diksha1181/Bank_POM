from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from Objects.Customers_Objects import CustomersObjects
import time

class CustomersFunctions(CustomersObjects):

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,15)



    def click_customers(self):
        time.sleep(4)
        self.wait.until(EC.visibility_of_element_located(self.customers)).click()
        time.sleep(3)

    def read_first_name_from_config(self):
        with open("config.txt", "r") as f:
            full_name = f.read().strip()
            return full_name.split()[0]


    def search_customers(self):
        time.sleep(4)
        first_name = self.read_first_name_from_config()
        search_box = self.driver.find_element(*self.search)
        search_box.clear()
        search_box.send_keys(first_name)
        search_box.send_keys(Keys.RETURN)
        time.sleep(3)

    

    def verify(self):
        time.sleep(4)
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "table tbody tr")))
        time.sleep(3)
        print("Entry Found")
        

    def go_home(self):
        time.sleep(2)
        self.wait.until(EC.visibility_of_element_located(self.home)).click()
        time.sleep(3)


           


