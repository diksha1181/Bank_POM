from Functions.Open_Account_Functions import OpenAccountFunctions

class OpenAccountProcess:

    def __init__(self, open: OpenAccountFunctions):
        self.open = open

    def run_process(self):
        self.open.open_account()
        self.open.select_cust()
        self.open.select_curr()
        self.open.click_submit()
        self.open.verify()
