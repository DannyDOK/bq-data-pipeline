from enum import Enum
from db.bigquery_connector import BigQueryConnector
from db.snowflake_connector import SnowflakeConnector

class Db(Enum):
    # AnalystDb = "analystdb"
    Bigquery = "bigquery"
    Snowflake = "snowflake"


class DbFactory:
    def __init__(self):
        self._db = {}

    def register_db(self, key, db):
        self._db[key] = db

    def create(self, key, **kwargs):
        db = self._db.get(key)
        if not db:
            raise ValueError(key)
        return db(**kwargs)


factory = DbFactory()
# factory.register_db(Db.AnalystDb.value, analystdb_connector.AnalystDbConnector)
factory.register_db(Db.Bigquery.value, BigQueryConnector)
factory.register_db(Db.Snowflake.value, SnowflakeConnector)
