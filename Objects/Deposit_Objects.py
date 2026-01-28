from selenium.webdriver.common.by import By

class DepositObjects:
    customer = (By.CSS_SELECTOR,"button[ng-click='customer()']")
    name = (By.CSS_SELECTOR,"#userSelect")
    login = (By.CSS_SELECTOR,"button[type='submit']")
    deposit = (By.CSS_SELECTOR,".btn.btn-lg.tab[ng-class='btnClass2']")
    amount = (By.CSS_SELECTOR,"input[placeholder='amount']")
    deposit_btn = (By.CSS_SELECTOR,"button[type='submit']")
    

    
