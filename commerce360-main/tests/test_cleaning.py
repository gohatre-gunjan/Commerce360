import pandas as pd
from src.cleaning.pipeline import clean

def test_cleaning_excludes_non_sales_and_missing_customers():
    raw=pd.DataFrame({"Invoice":["1","C2","3","4"],"StockCode":["A"]*4,"Description":["A"]*4,"Quantity":[1,1,-1,1],"InvoiceDate":["2020-01-01"]*4,"Price":[10,10,10,10],"Customer ID":[1,1,1,None],"Country":["UK"]*4})
    cleaned,report=clean(raw)
    assert len(cleaned)==1 and report["removed_rows"]==3
    assert cleaned.gross_revenue.sum()==10

def test_duplicate_is_removed_once():
    row={"Invoice":"1","StockCode":"A","Description":"A","Quantity":1,"InvoiceDate":"2020-01-01","Price":10,"Customer ID":1,"Country":"UK"}
    cleaned,_=clean(pd.DataFrame([row,row])); assert len(cleaned)==1

