from Libraries.libraries import ImportLibraries
from Data.Config_Data import ConfigData
from Functions.Add_Customer_Functions import AddCustomerFunctions
from Functions.Open_Account_Functions import OpenAccountFunctions
from Functions.Customers_Functions import CustomersFunctions
from Functions.Deposit_Functions import DepositFunctions
from Functions.Withdrawl_Functions import WithdrawlFunctions
from Functions.Transaction_Functions import TransactionFunctions



from Processes.Add_Customer_Process import AddCustomerProcess
from Processes.Open_Account_Process import OpenAccountProcess
from Processes.Customers_Process import CustomerProcess
from Processes.Deposit_Process import DepositProcess
from Processes.Withdrawl_Process import WithdrawlProcess
from Processes.Transaction_Process import TransactionProcess




data = ConfigData()
driver = ImportLibraries.initialize_driver()
driver.get(data.BASE_URL)


addcustomerfunctions = AddCustomerFunctions(driver)
openaccountfunctions = OpenAccountFunctions(driver)
customerfxn = CustomersFunctions(driver)
depositfxn = DepositFunctions(driver)
withdrawfxn = WithdrawlFunctions(driver)
trxfxn = TransactionFunctions(driver)


def test_add():
    add_customer = AddCustomerProcess(addcustomerfunctions)
    add_customer.run_process()


def test_open():
    Open_account = OpenAccountProcess(openaccountfunctions)
    Open_account.run_process()

def test_cust():
    cust_view = CustomerProcess(customerfxn)
    cust_view.run_process()

def test_deposit():
    depo = DepositProcess(depositfxn)
    depo.run_process()


def test_with():
    widr = WithdrawlProcess(withdrawfxn)
    widr.run_process()


def test_trx():
    test_trx = TransactionProcess(trxfxn)
    test_trx.run_process()
    
def test_driver_close():
    driver.quit()

