from abc import ABC, abstractmethod

import pandas as pd


class BaseReader(ABC):

    @abstractmethod
    def read_data(self) -> pd.DataFrame:
        pass
