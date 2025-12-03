from base_db import BaseDb
import pyodbc
from query import common


class AnalystDbConnector(BaseDb):
    def __init__(self):
        self.dsn = "ds-prd-analystdb"
        self.engine = self._authenticate()
        self.cursor = self.engine.cursor()

    def _authenticate(self):
        return pyodbc.connect(f'DSN={self.dsn}')

    def pull_data(self, query):
        self.run_query(query)
        result = self.cursor.fetchall()
        return result

    def push_data(self, table, s3_object):
        copy_statement = common.copy_statement.substitute(table=table,
                                                          object_key=s3_object)
        return self.run_query(copy_statement)

    def run_query(self, query):
        self.cursor.execute(query)
        self.engine.commit()

    def table_exists(self, schema, table):
        return self.cursor.tables(schema=schema, table=table).fetchone()
