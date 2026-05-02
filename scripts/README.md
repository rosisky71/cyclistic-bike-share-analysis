# Python Data Ingestion Script Summary

## Functions Overview

### 1. get_csv_files

**Parameters:** - folder (str)

**Description:** Recursively retrieves all CSV files from a specified
directory and its subdirectories.

**Key Features:** - Automatically scans nested folders - Returns file
paths as a list


### 2. validate_csv_files

**Parameters:** - csv_files (list\[Path\]) - header (tuple)

**Description:** Validates that all CSV files share the same column
structure.

**Key Features:** - Ensures schema consistency - Detects invalid files
early


### 3. load_csv_to_sqlite

**Parameters:** - csv_files (list\[Path\]) - db_name (str) - table_name
(str)

**Description:** Loads CSV data into a SQLite database using chunk
processing for efficiency.

**Key Features:** - Handles large datasets - Uses chunking for
performance - Appends data to database


### Workflow

1.  Retrieve all CSV files from the data directory
2.  Validate file headers for consistency
3.  Load validated data into SQLite database


### Use Case

-   Data ingestion pipelines
-   ETL processes
-   Preparing large datasets for analysis\
-   Automating database population from multiple CSV files

```

------------------------------------------------------------------------
