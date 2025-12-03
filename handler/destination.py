from query import common
from db_factory import factory
from util import convert_to_date


def get_last_update_date(db_connector, database, schema, table, watermark, pattern):
    try:
        last_update_query = common.last_update.substitute(database=database,
                                                      schema=schema,
                                                      table=table,
                                                      watermark=watermark)
        return convert_to_date(db_connector.pull_data(last_update_query)[0][0], pattern)
    except Exception as e:
        return None

def is_up_to_date(last_update_date, start_date):
    return last_update_date >= start_date


class Destination:
    def __init__(self, db_connector, schema, table, reload, truncate_window, watermark):
        self.db_connector = factory.create(db_connector)
        self.schema = schema
        self.table = table
        self.reload = reload
        self.truncate_window = truncate_window
        self.watermark = watermark

    def load_data(self, data, df):
        if self.db_connector.table_exists(self.schema, self.table):
            if self.reload:
                self.__reload_data()
            if self.truncate_window > 0:
                self.__delete_data()
        else:
            header = self.__get_table_header(df)
            self.__create_table(header)
        self.db_connector.push_data(f"prd.{self.schema}.{self.table}", data)

    def __delete_data(self):
        delete_data_query = common.delete_data.substitute(schema=self.schema,
                                                          table=self.table,
                                                          condition=self.__get_delete_condition())
        self.db_connector.run_query(delete_data_query)

    def __reload_data(self):
        truncate_table_query = common.truncate_table.substitute(schema=self.schema,
                                                                table=self.table)
        self.db_connector.run_query(truncate_table_query)

    def __create_table(self, header):
        create_table_query = common.create_table.substitute(schema=self.schema,
                                                            table=self.table,
                                                            columns=header)
        create_index_query = common.create_index.substitute(schema=self.schema,
                                                            table=self.table,
                                                            column=self.watermark)
        grant_select_query = common.grant_select.substitute(schema=self.schema,
                                                            table=self.table)
        self.db_connector.run_query(create_table_query)
        self.db_connector.run_query(create_index_query)
        self.db_connector.run_query(grant_select_query)

    def __get_delete_condition(self):
        return f"{self.watermark} >= current_date - interval'{self.truncate_window} day'"

    @staticmethod
    def __get_table_header(df):
        dtype_mapping_dict = {
            "int64": "integer",
            "object": "varchar",
            "datetime64[ns]": "timestamp",
            "datetime64[ns, utc]": "timestamp",
            "float64": "float4",
        }

        dtypes_dict = dict(df.dtypes)
        for k, v in dtypes_dict.items():
            if str(v).lower() in ["float64", "int64"]:
                df.loc[:, k] = df[k].fillna(0).astype(int)
            df.loc[:, k] = df[k].fillna("").astype(str)
            if k == "date":
                dtypes_dict[k] = "date"
            else:
                dtypes_dict[k] = dtype_mapping_dict[str(v).lower()]

        header_list = []
        for k, v in dtypes_dict.items():
            header_list.append(f"{str(k)} {str(v)}")
        header = ",".join(header_list)
        return header
