from selenium.webdriver.common.by import By

class TransactionObjects:
    trx = (By.CSS_SELECTOR,".btn.btn-lg.tab[ng-class='btnClass1']")
    entries = (By.XPATH,"//body//div[@class='ng-scope']//div[@class='ng-scope']//div[2]")
    logout = (By.XPATH,"//button[normalize-space()='Logout']")
    
    

    
