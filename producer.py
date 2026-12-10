import json, random, time, uuid
from datetime import datetime, timezone
from kafka import KafkaProducer
from kafka.admin import KafkaAdminClient, NewTopic
from kafka.errors import TopicAlreadyExistsError

admin = KafkaAdminClient(bootstrap_servers='kafka:9092')
try:
    admin.create_topics([NewTopic('music-streams', 1, 1)])
except TopicAlreadyExistsError:
    pass
admin.close()
producer = KafkaProducer(bootstrap_servers='kafka:9092', value_serializer=lambda x: json.dumps(x).encode())
catalog = [('Midnight Drive','Nova','R&B',210), ('Blue Hour','Luna','Pop',195), ('Island Sun','Kaya','Afrobeats',230), ('City Lights','Atlas','Hip-Hop',180), ('Soft Rain','Nova','R&B',245), ('Golden Coast','Kaya','Afrobeats',205)]
while True:
    track, artist, genre, duration = random.choices(catalog, weights=[25,20,18,15,12,10])[0]
    skipped = random.random() < 0.22
    played = random.randint(5, min(45,duration)) if skipped else random.randint(int(duration*.8),duration)
    event = dict(event_id=str(uuid.uuid4()), timestamp=datetime.now(timezone.utc).isoformat(), listener_id=f'L{random.randint(1,100):03}', track=track, artist=artist, genre=genre, duration_seconds=duration, played_seconds=played, skipped=skipped)
    producer.send('music-streams', key=event['listener_id'].encode(), value=event).get(timeout=10)
    print(event, flush=True)
    time.sleep(1)
