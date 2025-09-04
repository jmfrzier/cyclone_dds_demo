# subscriber.py

from cyclonedds.domain import DomainParticipant
from cyclonedds.topic import Topic
from cyclonedds.sub import DataReader
from datatypes import ChatMessage

participant = DomainParticipant()
topic = Topic(participant, "ChatChannel", ChatMessage)
reader = DataReader(participant, topic)

print("[Subscriber] Waiting for messages...")

for msg in reader.take_iter():
    print(f"[Subscriber] Received from {msg.sender} [{msg.count}]: {msg.message}")

