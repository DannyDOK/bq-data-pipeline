import os
from google.cloud import bigquery
from google.oauth2 import service_account
from db.base_db import BaseDb
from util import get_secret


class BigQueryConnector(BaseDb):
    secret_name = "ga_auth_key"
    region_name = os.environ.get("AWS_REGION").lower()
    secret = get_secret(secret_name, region_name)

    def __init__(self):
        for k, v in self.secret.items():
            self.__setattr__(k, v)
        self.client = self._authenticate()

    def _authenticate(self):
        auth_json = {"private_key": self.private_key.replace('\\n', '\n'),
                     "type": self.type,
                     "project_id": self.project_id,
                     "private_key_id": self.private_key_id,
                     "client_email": self.client_email,
                     "client_id": self.client_id,
                     "auth_uri": self.auth_uri,
                     "token_uri": self.token_uri,
                     "auth_provider_x509_cert_url": self.auth_provider_x509_cert_url,
                     "client_x509_cert_url": self.client_x509_cert_url}
        credential = service_account.Credentials.from_service_account_info(
            auth_json,
            scopes=["https://www.googleapis.com/auth/cloud-platform"],
        )
        return bigquery.Client(project=credential.project_id, credentials=credential)

    def pull_data(self, query):
        df = self.client.query(query).result().to_dataframe()
        return df

    def push_data(self, table, data):
        pass

    def run_query(self, query):
        pass
