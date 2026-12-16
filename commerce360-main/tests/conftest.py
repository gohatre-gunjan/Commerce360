import pandas as pd
import pytest

@pytest.fixture
def sample_lines():
    return pd.DataFrame({
        "transaction_id":range(1,8),"invoice_id":["1","1","2","3","4","5","6"],
        "stock_code":["A","B","A","B","A","C","C"],"description":["A","B","A","B","A","C","C"],
        "quantity":[1,2,1,3,2,1,2],"unit_price":[10,5,10,5,10,20,20],
        "customer_id":["1","1","1","2","2","3","3"],"country":["UK"]*7,
        "invoice_date":pd.to_datetime(["2020-01-01","2020-01-01","2020-02-01","2020-01-05","2020-02-05","2020-01-07","2020-03-07"]),
        "gross_revenue":[10,10,10,15,20,20,40],"is_cancelled":[False]*7,
    })

