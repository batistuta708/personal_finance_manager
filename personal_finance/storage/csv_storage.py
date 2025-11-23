import csv
from personal_finance.exceptions import StorageError



class CSVStorage:

    @staticmethod
    def save(file_name, data, headers):
        try:
            with open(file_name, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=headers)
                writer.writeheader()
                writer.writerows(data)
        except Exception:
            raise StorageError("Could not save CSV file.")

    @staticmethod
    def load(file_name):
        try:
            with open(file_name, "r") as f:
                reader = csv.DictReader(f)
                return list(reader)
        except Exception:
            raise StorageError("Could not load CSV file.")
