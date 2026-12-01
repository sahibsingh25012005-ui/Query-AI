from sqlalchemy import create_engine,text
import os
from pandas import read_sql_query

from sqlalchemy import create_engine, text
from dotenv import load_dotenv


# Database connection URL
engine = create_engine(
    "mysql+pymysql://root:3964sql@localhost:3306/student"
)
load_dotenv()
def execute_query(sql):

    with engine.connect() as connection:
        df = read_sql_query(text(sql), connection)

    return df


