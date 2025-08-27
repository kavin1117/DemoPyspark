import pytest
from lib.utility import get_spark_session

@pytest.fixture
def spark():
    spark=get_spark_session("LOCAL")
    yield spark
    spark.stop()

@pytest.fixture
def expected_results(spark):
    schema="state string,count integer"
    return spark.read \
           .format("CSV") \
           .option("header",True) \
           .schema(schema) \
           .load("data/state_pyspark_results.csv")

