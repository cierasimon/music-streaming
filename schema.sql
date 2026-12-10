CREATE TABLE events (event_id text PRIMARY KEY, timestamp timestamptz, listener_id text, track text, artist text, genre text, duration_seconds integer, played_seconds integer, skipped boolean);
CREATE TABLE processed_events (event_id text PRIMARY KEY);
CREATE TABLE genre_stats (genre text PRIMARY KEY, streams bigint NOT NULL, seconds bigint NOT NULL, skips bigint NOT NULL);
