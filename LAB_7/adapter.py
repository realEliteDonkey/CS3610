from abc import ABC, abstractmethod
from typing import Type
import json
import csv
import xml.etree.ElementTree as ET
import io



class Adaptor(ABC):
    @abstractmethod
    def get_json(data) -> str:
        pass

# reads csv and returns json
class CSVAdaptor(Adaptor):
    def get_json(self, data):
        file = io.StringIO(data)
        reader = csv.DictReader(file)
        data = list(reader)
        return json.dumps(data, indent = 4)
    
# reads xml and returns json
class XMLAdaptor(Adaptor):
    def get_json(self, data):
        root = ET.fromstring(data)
        
        data_str = {}
        for child in root:
            key = child.tag
            val = (child.text or '').strip()
            
            data_str[key] = val
        
        return json.dumps(data_str, indent=4)
    
# reads and returns json
class JSONAdaptor(Adaptor):
    def get_json(self, data):
        obj = json.loads(data)
        return json.dumps(obj, indent=4)
    
class TaxCalculator:
    @staticmethod
    def get_tax_info(data=None) -> str:
        # use csv adaptor to extract json
        if data is None:
            return """
        key,value
        income,200000
        marital_status,false
        investments,50000
            """
        else:
            return data
    
class AccountingModule:
    @staticmethod
    def get_acc_module(data=None) -> str:
        # use xml adaptor to extract json
        if data is None:
            return """
        <company>
            <accounts_payable>
                175000
            </accounts_payable>
            <accounts_receivable>
                250000
            </accounts_receivable>
        </company>
            """.strip()
        else:
            return data
    
class CreditAuth:
    @staticmethod
    def get_credit_auth(data=None) -> str:
        # use json adaptor to extract json
        if data is None:
            return """
        {
            "cardholder_name": "kimjongun",
            "card_no": 54646396753,
            "exp_date_mm_dd_yyyy": 11012028,
            "csv": 901
        }
            """
        else:
            return data
    
class FFModelingModule:
    def data_output(self, data, adaptor: Adaptor) -> str:
        return adaptor.get_json(data)
        

def main():
    csv_adaptor = CSVAdaptor()
    xml_adaptor = XMLAdaptor()
    json_adaptor = JSONAdaptor()
    
    data_list = [
        TaxCalculator.get_tax_info(), 
        AccountingModule.get_acc_module(), 
        CreditAuth.get_credit_auth()
    ]
    
    modeler = FFModelingModule()
    print(modeler.data_output(TaxCalculator.get_tax_info(), csv_adaptor))
    print(modeler.data_output(AccountingModule.get_acc_module(), xml_adaptor))
    print(modeler.data_output(CreditAuth.get_credit_auth(), json_adaptor))
    


main()
