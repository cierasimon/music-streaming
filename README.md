# Music Pulse

Dashboard URL: **Replace with your public deployment URL before submitting.**

Music Pulse explores listening patterns and skips using a continuous synthetic music event stream. The fictional catalog and weighted listening choices simulate different track popularity and listening behavior. Events arrive every second indefinitely. No real user information is collected.

## Architecture

```mermaid
flowchart TD
 P[Python producer] --> K[Kafka: music-streams]
 K --> C[Raw consumer: music-raw]
 K --> A[Processing consumer: music-aggregate]
 C --> D[(PostgreSQL events)]
 A --> S[(PostgreSQL genre_stats)]
 D --> V[Streamlit dashboard]
 S --> V
```

The Kafka message key is listener_id so events for a given listener are routed to the same partition, preserving their order within that partition. Independent consumer groups receive the same stream. The processor maintains cumulative stream counts, listening seconds and skips by genre. Event IDs prevent duplicate inserts and duplicate aggregation on replay.

## Run

Install Docker with Compose and run `docker compose up --build`. Open http://localhost:8501. The dashboard refreshes every two seconds. Leave it running for at least five minutes and confirm the row count and genre statistics increase. Stop with `docker compose down`.

## Outcome

The intended dashboard displays total streams, listening minutes, skip rate, streams per minute, track popularity and live genre aggregates. Verify these outputs on your deployment before submission.

## Public deployment

Run the full Compose stack on a Docker-capable host, or expose the running dashboard through an HTTPS tunnel if permitted. Keep the stack and tunnel running for grading. Only expose port 8501; Kafka and PostgreSQL remain internal.
