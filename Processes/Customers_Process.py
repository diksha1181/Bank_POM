from Functions.Customers_Functions import CustomersFunctions

class CustomerProcess :

    def __init__(self, cust:CustomersFunctions):
        self.cust = cust

    def run_process(self):
        self.cust.click_customers()
        self.cust.read_first_name_from_config()
        self.cust.search_customers()
        self.cust.verify()
        self.cust.go_home()
       
     
