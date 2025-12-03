from abc import ABC, abstractmethod


class BaseDb(ABC):
    def __int__(self, *args , **kwargs):
        for k, v in kwargs.items():
            self.__setattr__(k, v)

    @abstractmethod
    def _authenticate(self):
        pass

    @abstractmethod
    def pull_data(self, *args, **kwargs):
        pass

    @abstractmethod
    def push_data(self, *args, **kwargs):
        pass

    @abstractmethod
    def run_query(self, *args, **kwargs):
        pass
