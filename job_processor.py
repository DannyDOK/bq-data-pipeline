import logging
import sys
import os
lib_path = os.getcwd()
sys.path.append(lib_path)
sys.path.append(os.path.join(lib_path, "db"))
from util import S3, partition_by_date, get_month_range, get_end_date
from db_factory import factory
from datetime import date, timedelta
from handler.source import Source
from handler.destination import get_last_update_date
from util import get_environment_variables
from job_config import JobConfig


class JobProcessor:
    def __init__(self, job: JobConfig):
        self.env = get_environment_variables("ENV")
        self.snowflake_env = get_environment_variables("SNOWFLAKE_ENV")
        self.source = job.source
        self.destination = job.destination
        self.source_db = Source(job.source.name, job.source.sql_file, job.source.watermark)
        self.s3_snowflake = S3(self.destination.s3)
        self.last_update_date = get_last_update_date(factory.create(self.destination.name),
                                                     self.destination.database,
                                                     self.destination.schema,
                                                     self.destination.table_name,
                                                     self.destination.watermark,
                                                     self.destination.watermark_pattern)

    def process_job(self):
        logging.info(f"Starting job {self.destination.table_name}...")
        loading_start_date = self.__adjust_start_date()
        self.__process_data(loading_start_date)

    def __process_data(self, loading_start_date):
        end_date = get_end_date(self.source.end_date)
        for first_day, last_day in get_month_range(loading_start_date, end_date):
            data = self.source_db.get_data(first_day, last_day)
            logging.info(f"Data {first_day}-{last_day} has been loaded from Bigquery.")
            print(f"Data {first_day}-{last_day} has been loaded from Bigquery.")
            if data.empty:
                break
            else:
                if self.destination.partition:
                    partitions = partition_by_date(data, self.destination.partition_column)
                    for partition_name, partition_df in partitions:
                        object_key = f"xade/INGRESS/bigquery_export/{self.destination.table_name}/dt={partition_name}/data.csv"
                        self.__load_to_s3(object_key, partition_df)
                else:
                    object_key = f"xade/INGRESS/bigquery_export/{self.destination.table_name}/data.csv"
                    self.__load_to_s3(object_key, data)

    def __adjust_start_date(self):
        if self.destination.reload or (self.last_update_date is None):
            return self.source.start_date
        elif self.destination.truncate_window > 0 and self.last_update_date != self.source.start_date:
            return date.today() - timedelta(days=self.destination.truncate_window)
        else:
            return self.last_update_date + timedelta(days=1)

    def __load_to_s3(self, object_key, data):
        self.s3_snowflake.upload(object_key, data)
        logging.info(f"{self.destination.table_name} has been written to S3 {self.destination.s3}")
        print(f"{self.destination.table_name} has been written to S3 {self.destination.s3}")
