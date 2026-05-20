import io
import zipfile
from datetime import datetime, timedelta

import pandas as pd
import requests

from .models import BhavcopyRecord


BASE_URL = (
    "https://archives.nseindia.com/archives/equities/bhavcopy/pr/PR{date}.zip"
)


class BhavcopyService:

    @staticmethod
    def get_last_7_dates():

        today = datetime.today().date()

        return [
            today - timedelta(days=i)
            for i in range(7)
        ]

    @staticmethod
    def build_url(trade_date):

        formatted_date = trade_date.strftime("%d%m%y")

        return BASE_URL.format(date=formatted_date)

    @staticmethod
    def download_zip(url):

        response = requests.get(url, timeout=30)

        if response.status_code != 200:
            return None

        return response.content

    @staticmethod
    def extract_csv(zip_content):

        with zipfile.ZipFile(io.BytesIO(zip_content)) as zf:

            csv_files = [
                file for file in zf.namelist()
                if file.lower().startswith("pd")
            ]

            if not csv_files:
                return None

            with zf.open(csv_files[0]) as csv_file:

                df = pd.read_csv(csv_file)

                return df

    @staticmethod
    def clean_decimal(value):

        if pd.isna(value):
            return 0

        value = str(value).strip()

        if value == "":
            return 0

        try:
            return float(value)

        except:
            return 0

    @classmethod
    def save_data(cls, df, trade_date):

        for _, row in df.iterrows():

            BhavcopyRecord.objects.update_or_create(

                symbol=row.get("SYMBOL"),

                trade_date=trade_date,

                defaults={

                    "series": row.get("SERIES", ""),

                    "open_price": cls.clean_decimal(
                        row.get("OPEN_PRICE")
                    ),

                    "high_price": cls.clean_decimal(
                        row.get("HIGH_PRICE")
                    ),

                    "low_price": cls.clean_decimal(
                        row.get("LOW_PRICE")
                    ),

                    "close_price": cls.clean_decimal(
                        row.get("CLOSE_PRICE")
                    ),
                }
            )

    @classmethod
    def ingest_last_7_days(cls):

        for trade_date in cls.get_last_7_dates():

            url = cls.build_url(trade_date)

            print(f"Downloading: {url}")

            zip_content = cls.download_zip(url)

            if not zip_content:

                print(f"No file for {trade_date}")

                continue

            df = cls.extract_csv(zip_content)

            if df is None:

                print(f"CSV not found for {trade_date}")

                continue

            cls.save_data(df, trade_date)

            print(f"Saved data for {trade_date}")