"""
============================================================
Dataset Loader
============================================================

Loads the raw dataset and performs basic loading validation.
"""

import pandas as pd

from src.config import RAW_DATA_PATH


def load_data():

    """
    Load the raw dataset.

    Returns
    -------
    pandas.DataFrame
    """

    try:

        df = pd.read_csv(RAW_DATA_PATH)

        print("=" * 60)
        print("DATASET LOADED SUCCESSFULLY")
        print("=" * 60)

        print(f"Rows    : {df.shape[0]:,}")

        print(f"Columns : {df.shape[1]}")

        return df

    except FileNotFoundError:

        raise FileNotFoundError(
            f"\nDataset not found:\n{RAW_DATA_PATH}"
        )

    except Exception as e:

        raise RuntimeError(
            f"\nUnable to load dataset.\n{e}"
        )