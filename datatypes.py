# datatypes.py

from dataclasses import dataclass
from cyclonedds.idl import IdlStruct
from cyclonedds.idl.annotations import key

@dataclass
class ChatMessage(IdlStruct):
    sender: str
    key("sender")
    message: str
    count: int

