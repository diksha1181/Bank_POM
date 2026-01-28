from Functions.Deposit_Functions import DepositFunctions

class DepositProcess :

    def __init__(self, dep:DepositFunctions):
        self.dep = dep

    def run_process(self):
        self.dep.open_login()
        self.dep.search_name()
        self.dep.click_login()
        self.dep.deposit_money()
       
     
