from abc import ABC, abstractmethod
from typing import Type


class Customer:
    
    def __init__(self,
                 firstName=None,
                 middleName=None,
                 lastName=None,
                 primaryEmail=None,
                 secondaryEmail=None,
                 primaryPhoneNumber=None,
                 secondaryPhoneNumber=None):
        self._firstName = firstName
        self._lastName = lastName
        self._middleName = middleName
        self._primaryEmail = primaryEmail
        self._secondaryEmail = secondaryEmail
        self._primaryPhoneNumber = primaryPhoneNumber
        self._secondaryPhoneNumber = secondaryPhoneNumber
        
    def __str__(self):
        descr = "Customer Information:\n"
        for attr, value in self.__dict__.items():
            if value:
                descr += f"{attr}: {value}\n"
        return descr
        
        

class CustomBuilder(ABC):

    @abstractmethod
    def firstName(self, firstName) -> None:
        pass
    
    @abstractmethod
    def lastName(self, lastName) -> None:
        pass
    
    def middleName(self, middleName) -> None:
        pass
    
    @abstractmethod
    def primaryEmail(self, primaryEmail) -> None:
        pass
    
    def secondaryEmail(self, secondaryEmail) -> None:
        pass
    
    @abstractmethod
    def primaryPhoneNumber(self, primaryPhoneNumber) -> None:
        pass
    
    def secondaryPhoneNumber(self, secondaryPhoneNumber) -> None:
        pass
    

class WebAppBuilder(CustomBuilder):
    
    def __init__(self):
        self._firstName            = None
        self._lastName             = None
        self._middleName           = None
        self._primaryEmail         = None
        self._secondaryEmail       = None
        self._primaryPhoneNumber   = None
        self._secondaryPhoneNumber = None

    def firstName(self, firstName):
        self._firstName = firstName
        return self
    
    def lastName(self, lastName):
        self._lastName = lastName
        return self
    
    def middleName(self, middleName):
        self._middleName = middleName
        return self
    
    def primaryEmail(self, primaryEmail):
        self._primaryEmail = primaryEmail
        return self
    
    def secondaryEmail(self, secondaryEmail):
        self._secondaryEmail = secondaryEmail
        return self
    
    def primaryPhoneNumber(self, primaryPhoneNumber):
        self._primaryPhoneNumber = primaryPhoneNumber
        return self
    
    def secondaryPhoneNumber(self, secondaryPhoneNumber):
        self._secondaryPhoneNumber = secondaryPhoneNumber
        return self
    
    def create(self) -> Customer:
        customer = Customer(
            self._firstName,
            self._middleName,
            self._lastName,
            self._primaryEmail,
            self._secondaryEmail,
            self._primaryPhoneNumber,
            self._secondaryPhoneNumber
        )
        return customer
    
    
class MobileAppBuilder(CustomBuilder):
    
    def __init__(self):
        self._firstName          = None
        self._lastName           = None
        self._primaryPhoneNumber = None
        self._primaryEmail       = None
        
        self._middleName           = None
        self._secondaryEmail       = None
        self._secondaryPhoneNumber = None
    
    def firstName(self, firstName):
        self._firstName = firstName
        return self
    
    def lastName(self, lastName):
        self._lastName = lastName
        return self
    
    def primaryEmail(self, primaryEmail):
        self._primaryEmail = primaryEmail
        return self
    
    def primaryPhoneNumber(self, primaryPhoneNumber):
        self._primaryPhoneNumber = primaryPhoneNumber
        return self
        
    def create(self) -> Customer:
        customer = Customer(
            self._firstName,
            self._middleName,
            self._lastName,
            self._primaryEmail,
            self._secondaryEmail,
            self._primaryPhoneNumber,
            self._secondaryPhoneNumber
        )
        return customer



def main():
    pass
    print("Ex. Web App Build:")
    web_builder = WebAppBuilder()
    (web_builder
        .firstName("Kaile")
        .middleName("H.")
        .lastName("Jones")
        .primaryEmail("something@outlook.com")
        .secondaryEmail("somethingelse@outlook.com")
        .primaryPhoneNumber("7801234567")
        .secondaryPhoneNumber("3021234567")
    )
    
    web_customer = web_builder.create()
    print(web_customer)
    
    
    print("Ex. Mobile App Build:")
    mobile_builder = MobileAppBuilder()
    (mobile_builder
        .firstName("Kaile")
        .lastName("Jones")
        .primaryEmail("something@outlook.com")
        .primaryPhoneNumber("7801234567")
    )
    
    mobile_customer = mobile_builder.create()
    print(mobile_customer)
    
    
main()