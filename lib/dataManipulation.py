from pyspark.sql.functions import *

def filter_state(df):
    return df.filter("country=='USA'")

def join_customer_loans(customer,loans):
    return customer.join(loans,"customer_id")

def grouping_states(joined_results):
    return joined_results.groupBy("state").count().orderBy("count",ascending=False)

def state_test(results):
    return results.groupBy("state").count()