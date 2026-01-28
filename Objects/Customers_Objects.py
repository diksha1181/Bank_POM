from selenium.webdriver.common.by import By

class CustomersObjects:
    customers = (By.XPATH,"//button[normalize-space()='Customers']")
    search = (By.CSS_SELECTOR,"input[placeholder='Search Customer']")
    home = (By.XPATH,"//button[normalize-space()='Home']")

    
