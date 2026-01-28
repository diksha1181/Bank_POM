from Functions.Add_Customer_Functions import AddCustomerFunctions

class AddCustomerProcess :

    def __init__(self, add:AddCustomerFunctions):
        self.add = add

    def run_process(self):
        self.add.open_login()
        self.add.add_customer()
        self.add.enter_first()
        self.add.enter_last()
        self.add.enter_code()
        self.add.click_submit()
        self.add.verify()
