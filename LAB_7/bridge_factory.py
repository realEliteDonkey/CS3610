from abc import ABC, abstractmethod
from typing import Type

    
class PaymentProcessor(ABC):
    @abstractmethod
    def payment(self):
        pass
    
class BankTransfer(PaymentProcessor):
    def payment(self):
        print("Payment Made: (Bank Transfer)")

class Cheque(PaymentProcessor):
    def payment(self):
        print("Payment Made: (Cheque)")
    
class DigitalWallet(PaymentProcessor):
    def payment(self):
        print("Payment Made: (Digital Wallet)")
    
class PaymentProcessorFactory:
    
    payment_types = {
        1: BankTransfer,
        2: Cheque,
        3: DigitalWallet
    }
    
    def createPayment(self, payment_type: int) -> PaymentProcessor:
       return (self.payment_types[payment_type])()
   

class Employee(ABC):
    @abstractmethod
    def __init__(self, name: str, payment_type: PaymentProcessor):
        pass

    @abstractmethod 
    def process_payment(self):
        pass
        
        
class SalariedEmployee(Employee):
    def __init__(self, name: str, payment_type: PaymentProcessor):
        self.name = name
        self.payment_type = payment_type
        
    def process_payment(self):
        self.payment_type.payment()
    
class HourlyEmployee(Employee):
    def __init__(self, name: str, payment_type: PaymentProcessor):
        self.name = name
        self.payment_type = payment_type
        
    def process_payment(self):
        self.payment_type.payment()
    
class ContractedEmployee(Employee):
    def __init__(self, name: str, payment_type: PaymentProcessor):
        self.name = name
        self.payment_type = payment_type
        
    def process_payment(self):
        self.payment_type.payment()
    
class App:
    def __init__(self):
        self.AvailPaymentMethods = PaymentProcessorFactory()
        
def main():
    app = App()
    
    bank_transfer = app.AvailPaymentMethods.createPayment(1)
    cheque = app.AvailPaymentMethods.createPayment(2)
    digital_wallet = app.AvailPaymentMethods.createPayment(3)
    
    employee1 = SalariedEmployee("Zane", bank_transfer)
    employee2 = HourlyEmployee("Aryn", cheque)
    employee3 = ContractedEmployee("Chris", digital_wallet)
    
    print("EMPL_NAME: ", employee1.name, end=" -> ")
    employee1.process_payment()
    print("\nEMPL_NAME: ", employee2.name, end=" -> ")
    employee2.process_payment()
    print("\nEMPL_NAME: ", employee2.name, end=" -> ")
    employee3.process_payment()
    
main()