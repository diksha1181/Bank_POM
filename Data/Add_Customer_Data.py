import os
import dotenv
from faker import Faker
from Model.Add_Customer_Model import CustomerData, CustomerDetailsModel

class AddCustomerPageMother:

    def __init__(self):
        dotenv.load_dotenv()
        self.fake = Faker()
        self.first = self.fake.first_name()
        self.last = self.fake.last_name()
        self.code = self.fake.random_int(min=1000, max=9999)
     

    def get(self) -> CustomerDetailsModel:
        return CustomerDetailsModel(
            CustomerData = CustomerData(
                first=self.first,
                last=self.last,
                code=self.code,
               
            )
        )