import logging
import sys
import os
lib_path = os.getcwd()
sys.path.append(lib_path)
sys.path.append(os.path.join(lib_path, "db"))
from base_db import BaseDb
import snowflake.connector
from snowflake.connector import errors
from util import get_secret


class SnowflakeConnector(BaseDb):
    secret_name = "bq_xade_egress_sa"
    region_name = os.environ.get("AWS_REGION").lower()
    secret = get_secret(secret_name, region_name)

    def __init__(self):
        for k, v in self.secret.items():
            self.__setattr__(k, v)
        self.conn = self._authenticate()
        self.cursor = self.conn.cursor()

    def _authenticate(self):
        return snowflake.connector.connect(
            user=self.snowflake_user,
            password=self.snowflake_pwd,
            account=self.snowflake_account
        )

    def pull_data(self, query):
        try:
            self.run_query(query)
            return self.cursor.fetchall()
        except Exception as e:
            return None

    def run_query(self, query):
        try:
            self.cursor.execute(query)
        except Exception as e:
            logging.error(e)

    def push_data(self, table):
        pass
