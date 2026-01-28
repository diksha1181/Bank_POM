from pydantic import BaseModel
  
class CustomerData(BaseModel):
    first : str
    last : str
    code : int  
   
class CustomerDetailsModel(BaseModel):
    CustomerData: CustomerData