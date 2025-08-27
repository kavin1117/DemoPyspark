import sys
import os
from lib import utility,confReader,dataReader,dataManipulation
from pyspark.sql.functions import *
from logger import Log4j

from lib.utility import get_spark_session
if __name__ == '__main__':
  if len(sys.argv) < 2:
      print("Please specify the environment")
      sys.exit(-1)
  
  job_run_env = sys.argv[1]
  spark=utility.get_spark_session(job_run_env)
  logger = Log4j(spark)
  logger.warn("Created Spark Session")
  df1=dataReader.read_customers(spark,job_run_env)
  df2=dataReader.read_loans(spark,job_run_env)
  df3=dataManipulation.filter_state(df1)
  df4=dataManipulation.join_customer_loans(df3,df2)
  df5=dataManipulation.grouping_states(df4)
  df5.show()
  print("The end")
  

