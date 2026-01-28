from selenium.webdriver.common.by import By

class OpenAccountObjects:
    acc = (By.CSS_SELECTOR,".btn.btn-lg.tab[ng-class='btnClass2']")
    customer = (By.CSS_SELECTOR,"#userSelect")
    currency = (By.CSS_SELECTOR,"#currency")
    process = (By.CSS_SELECTOR,"button[type='submit']")
    
