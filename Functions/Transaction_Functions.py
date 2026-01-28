from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Objects.Transaction_Objects import TransactionObjects
import time


class TransactionFunctions(TransactionObjects):

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,30)
        
    def click_trx(self):
        time.sleep(4)
        self.wait.until(EC.presence_of_element_located(self.trx))
        self.wait.until(EC.element_to_be_clickable(self.trx)).click()
        time.sleep(3)


    def listing(self):
        time.sleep(4)
        self.wait.until(EC.presence_of_element_located(self.entries))
        print("Printing the details of transactions")

        elements = self.driver.find_elements(*self.entries)

        for element in elements :
            print(element.text)

    def do_logout(self):
        time.sleep(4)
        self.wait.until(EC.presence_of_element_located(self.logout))
        self.wait.until(EC.element_to_be_clickable(self.logout)).click()
        time.sleep(3)

       

    


           


