from datetime import datetime
from util import get_environment_variables, get_end_date, convert_to_date


class SourceConfig:
    def __init__(self, name, sql_file, watermark, start_date, end_date=None):
        self.name = name
        self.sql_file = sql_file
        self.watermark = watermark
        self.start_date = convert_to_date(start_date, '%Y-%m-%d')
        self.end_date = get_end_date(end_date)


class DestinationConfig:
    snowflake_env = get_environment_variables("SNOWFLAKE_ENV")
    env = get_environment_variables("ENV")

    def __init__(self, name, database, schema, table_name, s3, watermark, watermark_pattern, reload, partition,
                 partition_column, truncate_window=0):
        self.name = name
        self.database = f'{database}{self.snowflake_env}'
        self.schema = schema
        self.table_name = table_name
        self.s3 = s3.replace("env", self.env)
        self.watermark = watermark
        self.watermark_pattern = watermark_pattern
        self.reload = reload
        self.partition = partition
        self.partition_column = partition_column
        self.truncate_window = truncate_window


class JobConfig:
    def __init__(self, name, source, destination):
        self.name = name
        self.source = SourceConfig(**source)
        self.destination = DestinationConfig(**destination)
