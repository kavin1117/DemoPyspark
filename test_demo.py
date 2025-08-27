import pytest
from lib.dataReader import read_customers
from lib.dataReader import read_loans
from lib.dataManipulation import filter_state
from lib.confReader import get_app_config
from lib.dataManipulation import grouping_states
from lib.dataManipulation import state_test

def test_customers_count(spark):
    customers_count=read_customers(spark,"LOCAL").count()
    assert customers_count == 22

def test_loans_count(spark):
    loans_count=read_loans(spark,"LOCAL").count()
    assert loans_count == 23

def test_filter_state(spark):
    customers_count=read_customers(spark,"LOCAL")
    filter_count=filter_state(customers_count).count()
    assert filter_count == 21

def test_read_conf():
    configuration=get_app_config("LOCAL")
    assert configuration["loans.file.path"]=="data/loans.csv"

def test_state_results(spark,expected_results):
    customers_data_count=read_customers(spark,"LOCAL") 
    final_state_comparison=state_test(customers_data_count)
    assert sorted(final_state_comparison.collect()) == sorted(expected_results.collect())
    

