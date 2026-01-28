from Functions.Transaction_Functions import TransactionFunctions

class TransactionProcess :

    def __init__(self, tr:TransactionFunctions):
        self.tr = tr

    def run_process(self):
        self.tr.click_trx()
        self.tr.listing()
        self.tr.do_logout()
               
     
