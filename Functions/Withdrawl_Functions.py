from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Objects.Withdrawl_Objects import WithdrawlObjects
import time


class WithdrawlFunctions(WithdrawlObjects):

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,30)
        
    def click_withdrawl(self):
        time.sleep(4)
        self.wait.until(EC.presence_of_element_located(self.withdrawl))
        self.wait.until(EC.element_to_be_clickable(self.withdrawl)).click()
        time.sleep(3)


    def withdraw_amount(self):
        time.sleep(4)
        self.wait.until(EC.presence_of_element_located(self.amount))
        self.driver.find_element(*self.amount).click()
        self.driver.find_element(*self.amount).send_keys("500")
        time.sleep(3)
        self.wait.until(EC.element_to_be_clickable(self.withdraw)).click()

    


           


