class DataNormalizer:

    def normalize_text(self, df, column):

        df[column] = (
            df[column]
            .str.lower()
            .str.strip()
        )

        return df
    
    