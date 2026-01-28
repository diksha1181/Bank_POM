from selenium.webdriver.common.by import By

class AddCustomerObjects:
    login = (By.CSS_SELECTOR,"button[ng-click='manager()']")
    add = (By.CSS_SELECTOR,".btn.btn-lg.tab[ng-class='btnClass1']")
    first = (By.CSS_SELECTOR,"input[placeholder='First Name']")
    last = (By.CSS_SELECTOR,"input[placeholder='Last Name']")
    code = (By.CSS_SELECTOR,"input[placeholder='Post Code']")
    submit = (By.CSS_SELECTOR,"button[type='submit']")
    
