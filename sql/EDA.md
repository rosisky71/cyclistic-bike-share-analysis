# SQL Queries with Results saved in view

## Total, average, min, max, percentage rides by user type
```sql
CREATE VIEW ride_composition_analysis AS
SELECT member_casual, COUNT(*) AS total_rides,
    ROUND(MIN(ride_length),2) min_ride_length_in_min, 
    ROUND(MAX(ride_length),2) AS max_ride_length_in_min,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM all_trips_v2), 2) AS percentage_of_total,
    ROUND(AVG(ride_length), 2) AS avg_ride_length_in_mins
FROM all_trips_v2
GROUP BY member_casual;
```

## Rides by month
```sql
CREATE VIEW rides_by_month AS
SELECT 
    c.month,
    c.month_name,
    c.total_casual_count,
    m.total_member_count,
    c.avg_casual_ride_by_month,
    m.avg_member_ride_by_month

FROM
    (
        SELECT 
            month,
            month_name, 
            COUNT(*) AS total_casual_count, 
            ROUND(AVG(ride_length), 2) AS avg_casual_ride_by_month
        FROM all_trips_v2
        WHERE member_casual = 'casual'
        GROUP BY month
        ORDER BY month
    ) AS c
JOIN 
    (
        SELECT 
            month, 
            COUNT(*) AS total_member_count, 
            ROUND(AVG(ride_length), 2) AS avg_member_ride_by_month
        FROM all_trips_v2
        WHERE member_casual = 'member'
        GROUP BY month
        ORDER BY month
    ) AS m
ON c.month = m.month;
```
## Rides by weekday
```sql
CREATE VIEW rides_by_weekday AS
SELECT 
    c.week_day,
    c.total_casual_count,
    m.total_member_count,
    c.avg_casual_ride_by_week_day,
    m.avg_member_ride_by_week_day

FROM
    (
        SELECT 
            week_day, 
            COUNT(*) AS total_casual_count, 
            ROUND(AVG(ride_length), 2) AS avg_casual_ride_by_week_day
        FROM all_trips_v2
        WHERE member_casual = 'casual'
        GROUP BY week_day
        ORDER BY day
    ) AS c
JOIN 
    (
        SELECT 
            week_day, 
            COUNT(*) AS total_member_count, 
            ROUND(AVG(ride_length), 2) AS avg_member_ride_by_week_day
        FROM all_trips_v2
        WHERE member_casual = 'member'
        GROUP BY week_day
        ORDER BY day
    ) AS m
ON c.week_day = m.week_day;
```

## Rides by hour
```sql
CREATE VIEW rides_by_hour AS 
SELECT 
    c.hour,
    c.total_casual_count,
    c.avg_casual_ride_by_hour,
    m.total_member_count,
    m.avg_member_ride_by_hour
FROM 
    (
        SELECT 
            hour, 
            COUNT(*) AS total_casual_count, 
            ROUND(AVG(ride_length), 2) AS avg_casual_ride_by_hour
        FROM all_trips_v2
        WHERE member_casual = 'casual'
        GROUP BY hour
    ) AS c
JOIN 
    (
        SELECT 
            hour, 
            COUNT(*) AS total_member_count, 
            ROUND(AVG(ride_length), 2) AS avg_member_ride_by_hour
        FROM all_trips_v2
        WHERE member_casual = 'member'
        GROUP BY hour
    ) AS m
ON c.hour = m.hour
ORDER BY c.hour;
```

## Yearly trends

```sql
CREATE VIEW rides_by_year AS
SELECT 
    c.year,
    c.total_casual_count,
    m.total_member_count,
    c.avg_casual_ride_by_year_in_mins,
    m.avg_member_ride_by_year_in_mins

FROM
    (
        SELECT 
            year, 
            COUNT(*) AS total_casual_count, 
            ROUND(AVG(ride_length), 2) AS avg_casual_ride_by_year_in_mins
        FROM all_trips_v2
        WHERE member_casual = 'casual'
        GROUP BY year
        ORDER BY year
    ) AS c
JOIN 
    (
        SELECT 
            year, 
            COUNT(*) AS total_member_count, 
            ROUND(AVG(ride_length), 2) AS avg_member_ride_by_year_in_mins
        FROM all_trips_v2
        WHERE member_casual = 'member'
        GROUP BY year
        ORDER BY year
    ) AS m
ON c.year = m.year
ORDER BY c.year;
```

## Rideable type usage
```sql
CREATE VIEW rides_by_rideable_type_usage AS
SELECT
    rideable_type,
    member_casual,
    COUNT(*) AS total_rides,
    ROUND(AVG(ride_length), 2) AS avg_ride_length_in_mins
FROM all_trips_V2
GROUP BY rideable_type, member_casual;
```

## Popular start station amongst casual riders top 10
```sql
CREATE VIEW start_station_popularity AS
SELECT
    start_station_name,
    member_casual,
    COUNT(*) AS tota_rides,
    ROUND(AVG(ride_length), 2) AS avg_ride_length_in_mins
FROM all_trips_v2
WHERE member_casual = 'casual'
GROUP BY start_station_name
ORDER BY COUNT(*) DESC;

```

## Popular end station amongst casual riders 
```sql
CREATE VIEW end_station_popularity AS
SELECT
    end_station_name AS start_station_name,
    member_casual,
    COUNT(*) AS tota_rides,
    ROUND(AVG(ride_length), 2) AS avg_ride_length_in_mins
FROM all_trips_v2
WHERE member_casual = 'casual'
GROUP BY end_station_name
ORDER BY COUNT(*) DESC; 
LIMIT 5;


```