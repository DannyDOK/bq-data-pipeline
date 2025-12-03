import boto3
import json
import logging
import os
from botocore.exceptions import ClientError
from datetime import date, datetime, timedelta
from time import sleep
from io import StringIO


class S3:
    def __init__(self, bucket):
        self.bucket_name = bucket
        self.bucket = boto3.resource('s3').Bucket(bucket)

    def upload(self, key, query_results):
        with dataframe_to_file(query_results) as file_like:
            self.__push_to_s3(file_like, key)
        sleep(5)  # avoids concurrency issues

    def delete_object(self, s3_object):
        self.bucket.delete_objects(Delete={"Objects": [{"Key": s3_object}]})

    def __push_to_s3(self, file_like, key):
        try:
            self.bucket.put_object(ACL="bucket-owner-full-control",
                                   Body=file_like.read(),
                                   Key=key)
        except Exception as e:
            print(e)


class SystemManager:
    def __init__(self, key_name):
        self.client = boto3.client('ssm', region_name='us-east-1')
        self.key_name = key_name

    def get_private_key(self):
        response = self.client.get_parameter(Name=self.key_name,
                                             WithDecryption=True)
        return response['Parameter']['Value']


def get_secret(secret_name, region_name):
    # Create a Secrets Manager client
    session = boto3.session.Session()
    client = session.client(
        service_name='secretsmanager',
        region_name=region_name
    )

    try:
        get_secret_value_response = client.get_secret_value(
            SecretId=secret_name
        )
    except ClientError as e:
        # For a list of exceptions thrown, see
        # https://docs.aws.amazon.com/secretsmanager/latest/apireference/API_GetSecretValue.html
        raise e

    # Decrypts secret using the associated KMS key.
    secret = get_secret_value_response["SecretString"]
    return json.loads(secret)


def dataframe_to_file(df):
    file_like = StringIO()
    df.to_csv(file_like, index=False, header=False)
    file_like.seek(0)
    return file_like


def partition_by_date(df, date_column):
    partitions = df.groupby(date_column)
    return partitions


def convert_to_date(date_to_convert, date_format):
    if type(date_to_convert) == datetime:
        return date_to_convert.date()
    elif type(date_to_convert) == str:
        return datetime.strptime(date_to_convert, date_format).date()
    else:
        return date_to_convert


def get_end_date(end_date):
    return date.today() - timedelta(days=1) if end_date is None else convert_to_date(end_date, '%Y-%m-%d')


def get_month_range(start_date, end_date):
    current_date = start_date
    while current_date <= end_date:
        if current_date == start_date:
            first_day = start_date
            mid_month = first_day.replace(day=15)
            if first_day > mid_month:
                if first_day.month == 12:
                    mid_month = date(first_day.year + 1, 1, 1) - timedelta(days=1)
                else:
                    mid_month = first_day.replace(day=1, month=first_day.month + 1) - timedelta(days=1)
        else:
            first_day = current_date.replace(day=1)
            mid_month = first_day.replace(day=15)

        if current_date.month == 12:
            # next_month = date(current_date.year + 1, 1, 1)
            next_month = date(current_date.year + 1, 1, 1)
        else:
            # next_month = date(current_date.year, current_date.month + 1, 1)
            next_month = date(current_date.year, current_date.month + 1, 1)
        last_day = next_month - timedelta(days=1)

        if current_date.month == end_date.month and current_date.year == end_date.year:
            last_day = end_date
        # yield (first_day, last_day)
            if mid_month > last_day:
                mid_month = last_day

        yield (first_day, min(mid_month, last_day))
        if mid_month < last_day:
            yield (mid_month + timedelta(days=1), last_day)

        current_date = next_month.replace(day=1)


def get_environment_variables(env_name):
    try:
        return os.environ.get(env_name).lower()
    except Exception as e:
        logging.error(e)
        raise
