## 1. Data Processing (SQL)

### Confirtm and Understand Table Structue

``` sql
.tables
.schema all_trips
```


### Record Count
-   Total records: 20524340

  User Type   Count
  ----------- ------------
  Member      12,247,549
  Casual      8,276,791


``` sql
SELECT COUNT(*) FROM all_trips;
```

### User Distribution

``` sql
SELECT member_casual, COUNT(*) 
FROM all_trips 
GROUP BY member_casual;
```


### Remove Whitespace

``` sql
UPDATE all_trips
SET
    ride_id = TRIM(ride_id),
    started_at = TRIM(started_at),
    ended_at = TRIM(ended_at),
    start_station_name = TRIM(start_station_name),
    end_station_name = TRIM(end_station_name),
    rideable_type = TRIM(rideable_type);
```

### Check for null values

``` sql
SELECT COUNT(*) FROM all_trips WHERE started_at is null;
SELECT COUNT(*) FROM all_trips WHERE ended_at is null;
SELECT COUNT(*) FROM all_trips WHERE start_station_name is null;
SELECT COUNT(*) FROM all_trips WHERE end_station_name is null;
```

------------------------------------------------------------------------

## 2. Feature Engineering

### Add Columns

``` sql
ALTER TABLE all_trips ADD COLUMN ride_length NUMERIC;
ALTER TABLE all_trips ADD COLUMN year NUMERIC;
ALTER TABLE all_trips ADD COLUMN month NUMERIC;
ALTER TABLE all_trips ADD COLUMN day NUMERIC;
ALTER TABLE all_trips ADD COLUMN hour NUMERIC;
ALTER TABLE all_trips ADD COLUMN month_name TEXT;
ALTER TABLE all_trips ADD COLUMN week_day TEXT;
```

### Populate Columns

``` sql
UPDATE all_trips
SET
    ride_length = (julianday(ended_at)* 24 * 60) - (julianday(started_at)* 24 * 60),
    year = strftime('%Y', started_at),
    month = strftime('%m', started_at),
    day = strftime('%d', started_at),
    hour = strftime('%H', started_at),
    month_name=
CASE strftime('%m', datetime(started_at))
WHEN '01' THEN 'January'
WHEN '02' THEN 'February'
WHEN '03' THEN 'March'
WHEN '04' THEN 'April'
WHEN '05' THEN 'May'
WHEN '06' THEN 'June'
WHEN '07' THEN 'July'
WHEN '08' THEN 'August'
WHEN '09' THEN 'September'
WHEN '10' THEN 'October'
WHEN '11' THEN 'November'
WHEN '12' THEN 'December'
END,
    week_day = 
CASE STRFTIME('%w', started_at)
    WHEN '0' THEN 'Sunday'
    WHEN '1' THEN 'Monday'
    WHEN '2' THEN 'Tuesday'
    WHEN '3' THEN 'Wednesday'
    WHEN '4' THEN 'Thursday'
    WHEN '5' THEN 'Friday'
    WHEN '6' THEN 'Saturday'
END;
```
Note: The function strftime('%w', datetime(started_at)) returns numeric values ranging from 0 to 6, representing days of the week from Sunday to Saturday. The query maps these values to their corresponding weekday names for improved readability. Similarly, the month values extracted using strftime('%m', datetime(started_at)) are mapped to their respective month names to enhance interpretability in analysis.
------------------------------------------------------------------------

## 3. Data Cleaning

### Remove Outliers

``` sql
CREATE VIEW all_trips_v2 AS
SELECT *
FROM all_trips
WHERE NOT (
    ride_length < 1
    OR hour > 24
    OR start_station_name = 'HQ QR'
    OR start_station_name IS NULL
    OR end_station_name IS NULL
);
```
Note: This query creates a view (all_trips_v2) that isolates records considered invalid or anomalous based on defined criteria. Specifically, it filters entries where the ride duration is less than 1 minute, the recorded hour exceeds valid time bounds (greater than 24), or the start station is identified as 'HQ QR' or has a null value and the end_station_name is null. This view is useful for auditing, data quality checks, and identifying records that may need to be excluded from the final analysis.
rewrite this statement 
Also, creating a view preserves the original data for when need arises
------------------------------------------------------------------------

## 8. Final Dataset Summary

-   Total records: 16,398,858

  User Type   Count
  ----------- ------------
  Member      9,853,364
  Casual      6,545,494 

------------------------------------------------------------------------

## 9. Summary Query

``` sql
SELECT t.total_count, g.member_count, g.member_casual
FROM 
    (SELECT COUNT(*) AS total_count FROM all_trips_V2) t
CROSS JOIN 
    (SELECT COUNT(*) AS member_count, member_casual 
     FROM all_trips_V2 
     GROUP BY member_casual) g;
```

------------------------------------------------------------------------
