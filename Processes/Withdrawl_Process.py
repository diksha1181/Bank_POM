from Functions.Withdrawl_Functions import WithdrawlFunctions

class WithdrawlProcess :

    def __init__(self, wid:WithdrawlFunctions):
        self.wid = wid

    def run_process(self):
        self.wid.click_withdrawl()
        self.wid.withdraw_amount()
               
     
