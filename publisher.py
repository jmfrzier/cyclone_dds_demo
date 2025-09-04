# publisher.py

import time
import os
import random
from cyclonedds.domain import DomainParticipant
from cyclonedds.topic import Topic
from cyclonedds.pub import DataWriter
from cyclonedds.core import Qos, Policy
from datatypes import ChatMessage

participant = DomainParticipant()
topic = Topic(
    participant,
    "ChatChannel",
    ChatMessage,
    qos=Qos(Policy.Reliability.Reliable(0))
)
writer = DataWriter(participant, topic)

sender = os.getenv("USER", "Publisher")
count = 0

while True:
    msg = ChatMessage(sender=sender, message="Hello from Python!", count=count)
    writer.write(msg)
    print(f"[Publisher] Sent: {msg}")
    count += 1
    time.sleep(random.uniform(0.5, 1.5))

