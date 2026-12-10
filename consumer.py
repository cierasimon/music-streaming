import json, sys
import psycopg2
from kafka import KafkaConsumer
mode = sys.argv[1]
consumer = KafkaConsumer('music-streams', bootstrap_servers='kafka:9092', group_id='music-'+mode, auto_offset_reset='earliest', enable_auto_commit=False, value_deserializer=lambda x: json.loads(x.decode()))
conn = psycopg2.connect(host='db', dbname='music', user='music', password='music')
for message in consumer:
    e = message.value
    with conn:
        with conn.cursor() as cur:
            if mode == 'raw':
                cur.execute('INSERT INTO events VALUES (%(event_id)s,%(timestamp)s,%(listener_id)s,%(track)s,%(artist)s,%(genre)s,%(duration_seconds)s,%(played_seconds)s,%(skipped)s) ON CONFLICT DO NOTHING', e)
            else:
                cur.execute('INSERT INTO processed_events VALUES (%s) ON CONFLICT DO NOTHING', (e['event_id'],))
                if cur.rowcount:
                    cur.execute('INSERT INTO genre_stats VALUES (%s,1,%s,%s) ON CONFLICT (genre) DO UPDATE SET streams=genre_stats.streams+1, seconds=genre_stats.seconds+EXCLUDED.seconds, skips=genre_stats.skips+EXCLUDED.skips', (e['genre'],e['played_seconds'],int(e['skipped'])))
    consumer.commit()
    print(mode, e['event_id'], flush=True)
