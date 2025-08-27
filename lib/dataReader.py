#defining schema
from lib import confReader


def get_customer_schema():
    customers_schema="customer_id long,customer_name string,state string,country string"
    return customers_schema

#creating customer df
def read_customers(spark,env):
    conf=confReader.get_app_config(env)
    customer_path=conf["customers.file.path"]
    return spark.read\
    .format("csv")\
    .option("Header",True)\
    .schema(get_customer_schema())\
    .load(customer_path)

def get_loan_schema():
    loan_schema="loan_id long,customer_id long,loan_amount long,loan_type string"
    return loan_schema

#creating loans df
def read_loans(spark,env):
    conf=confReader.get_app_config(env)
    loans_path=conf["loans.file.path"]
    return spark.read\
    .format("csv")\
    .option("Header",True)\
    .schema(get_loan_schema())\
    .load(loans_path) 