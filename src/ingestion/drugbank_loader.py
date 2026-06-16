import pandas as pd

class DrugBankLoader:

    def load(self):

        df = pd.read_csv(
            "data/raw/drugbank/drugs.csv"
        )

        return df
    