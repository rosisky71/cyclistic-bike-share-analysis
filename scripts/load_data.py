from pathlib import Path
import pandas as pd
import sqlite3

# get all csv


def get_csv_files(folder) -> list[Path]:
    """Get all csv files in the given folder and its subfolders."""
    base = Path(folder)
    return list(base.rglob('*.csv'))


# VALIDATE CSV FILES HEADER
def validate_csv_files(csv_files: list[Path], header: tuple) -> list | bool:
    """Validate that all csv files have the same header."""
    invalid_files = []

    # compare the header of each csv file with the expected header
    for csv_file in csv_files:
        # read only the header
        df = pd.read_csv(csv_file, nrows=0)
        if tuple(df.columns) != header:
            invalid_files.append(csv_file)
    return invalid_files if invalid_files else True

# load data into sqlite database


def load_csv_to_sqlite(csv_files: list[Path], db_name: str, table_name: str):
    """Load csv files into sqlite database."""
    conn = sqlite3.connect(db_name)
    for csv_file in csv_files:
        df = pd.read_csv(csv_file)
        df.to_sql(table_name, conn, if_exists='append', index=False)
    conn.close()


if __name__ == '__main__':
    file_path_list = get_csv_files('./data')

    expected_header = ('ride_id', 'rideable_type', 'started_at', 'ended_at', 'start_station_name', 'start_station_id',
                       'end_station_name', 'end_station_id', 'start_lat', 'start_lng', 'end_lat', 'end_lng', 'member_casual')

    file_validity = validate_csv_files(file_path_list, expected_header)
    if type(file_validity) == bool:
        load_csv_to_sqlite(file_path_list, 'cyclistic.db', 'all_trips')
    else:
        print('The following files have invalid headers:')
        for file in file_validity:
            print(file)
