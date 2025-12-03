from datetime import datetime, timedelta, date
from db_factory import factory


class Source:
    def __init__(self, db_connector, sql_file, watermark):
        self.db_connector = factory.create(db_connector)
        self.sql_file = sql_file
        self.watermark = watermark

    def get_data(self, start_date, end_date):
        df = self.db_connector.pull_data(self.__parse_query(start_date, end_date))
        df["load_timestamp"] = datetime.now()
        return df

    def __get_date_range(self, start_date, end_date):
        start_date = datetime.strptime(start_date, '%Y-%m-%d').date() if type(start_date) == str else start_date
        if start_date == end_date:
            return f"= '{self.__get_watermark_format(start_date)}'"
        else:
            return f"between '{self.__get_watermark_format(start_date)}' and '{self.__get_watermark_format(end_date)}'"

    def __get_watermark_format(self, watermark):
        if self.watermark["data_type"] == "string":
            return watermark.strftime(self.watermark["pattern"])
        elif self.watermark["data_type"] in ["date", "datetime"]:
            return watermark

    def __parse_query(self, start_date, end_date):
        with open(self.sql_file, "r") as sql:
            query = sql.read()
        return (query.replace("$watermark", self.watermark["name"])
                .replace("$condition", self.__get_date_range(start_date, end_date)))
