import csv
import sqlite3


# download summary tables from database
def download_tables_to_csv(db_name: str, tables: list[str], folder_path: str):

    # Connect to the database
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    for table in tables:
        # Execute query
        cursor.execute(f"SELECT * FROM {table}")

        # Fetch all rows
        rows = cursor.fetchall()

        # Get column names (headers)
        headers = [description[0] for description in cursor.description]

        # Create CSV file with table name
        with open(f"{folder_path}/{table}.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Write headers
            writer.writerow(headers)

            # Write data rows
            writer.writerows(rows)

        print(f"Exported {table} to {table}.csv")

    # Close connection
    conn.close()


if __name__ == '__main__':
    tables = ['rides_by_year', 'rides_by_rideable_type_usage', 'start_station_popularity',
              'end_station_popularity', 'rides_by_weekday', 'rides_by_hour', 'rides_by_month', 'ride_composition_analysis']
    download_tables_to_csv('cyclistic.db', tables, '../reports/csv_files')
