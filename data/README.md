# Data Folder

Place the raw Cyclistic or Divvy trip data files in this folder.

Suggested organization:
```text
data/
├── 2020/
├── 2021/
├── 2022/
└── 2023/
```

Keep the original files unchanged and use scripts to load or process them.

## variables description


* ride_id: ID attached to each trip taken (string/text)
* rideable_type: Type of bike ride (string/text)
* started_at: Date and time trip started (string/timestamp)
* ended_at: Date and time trip ended (string/timestamp)
* start_station_name: name of station where trip originated
* start_station_id: ID of station where trip originated
* end_station_name: name of station where trip originated
* end_station_id: ID of station where trip terminated
* start_lat NUMERIC,
* start_lng NUMERIC,
* end_lat NUMERIC,
* end_lng NUMERIC,
* member_casual: 'casual' is a rider who purchased a 24-Hour Pass; 'member' is a rider who purchased an Annual Membership