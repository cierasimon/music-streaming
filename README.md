# Music Pulse: Real-Time Music Streaming Analytics

A live music analytics dashboard that tracks simulated listening activity using Apache Kafka, PostgreSQL, and Streamlit. Music events are generated continuously, stored in a database, and processed into genre-level statistics.

**Live dashboard:** https://superior-dresses-indication-burner.trycloudflare.com/?utm_source=chatgpt.com

## How to Run

1. Install and open Docker Desktop.
2. In the `music-streaming` folder, run:

   ```bash
   docker compose up --build
   ```

3. Open `http://localhost:8501` to view the dashboard.
4. Watch the metrics and charts update every two seconds.
5. To stop the containers, press `Ctrl+C` and run `docker compose down`.

## Dataset

The project uses synthetic music listening data. The producer generates one event per second from a fictional catalog of six tracks across R&B, Pop, Afrobeats, and Hip-Hop.

| Field | Description |
|---|---|
| `event_id` | Unique event ID |
| `timestamp` | Time of listening event |
| `listener_id` | Simulated listener ID |
| `track` | Song title |
| `artist` | Artist name |
| `genre` | Music genre |
| `duration_seconds` | Full track duration |
| `played_seconds` | Seconds listened |
| `skipped` | Whether the track was skipped |

## Architecture

```text
Python producer
       |
       v
Kafka (music-streams)
    /          \
   v            v
Raw consumer   Processing consumer
   |            |
   v            v
PostgreSQL     PostgreSQL
(events)       (genre_stats)
    \          /
     v        v
  Streamlit dashboard
```

- The producer generates and sends listening events to Kafka every second.
- The `listener_id` is used as the message key to preserve the order of events from the same listener within a partition.
- Two separate consumer groups allow both consumers to receive the same events independently.
- The raw consumer stores individual events in PostgreSQL.
- The processing consumer calculates cumulative streams, listening time, and skips by genre.
- The `processed_events` table prevents duplicate events from being counted.
- Streamlit queries PostgreSQL and refreshes every two seconds.

## Dashboard

### Summary Metrics

- Total streams
- Total listening minutes
- Skip rate

### Visualizations

- Streams per minute
- Track popularity
- Streams by genre

The dashboard also displays genre statistics and recent listening events.

## File Structure

```text
├── producer.py        # generates music events
├── consumer.py        # stores and processes events
├── dashboard.py       # displays live analytics
├── schema.sql         # creates database tables
├── compose.yaml       # configures Docker services
├── Dockerfile         # sets up the Python container
├── requirements.txt   # Python dependencies
└── README.md          # project documentation
```

## Setup

Docker Compose starts all the services needed for this project:

- Apache Kafka
- PostgreSQL
- Python producer
- Raw consumer
- Processing consumer
- Streamlit dashboard

All dependencies are installed through Docker, so no separate Python, Kafka, or PostgreSQL installation is required.

## What I Learned

- **Consumer groups:** Separate consumer groups allow the same stream of events to be used for different purposes.
- **Message keys:** Kafka message keys determine partition assignment and help preserve event ordering within partitions.
- **Stream processing:** Raw events can be processed into aggregate statistics as they arrive.
- **Containerization:** Docker Compose allows multiple services to communicate and run together without installing each dependency locally.
- **Real-time analytics:** A dashboard can continuously query a database to display updated metrics as new events are processed.
