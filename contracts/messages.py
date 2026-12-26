import json
import uuid
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat()


def new_id() -> str:
    return str(uuid.uuid4())


@dataclass(frozen=True)
class Reading:
    machine_id: str
    signal: str
    value: float
    unit: str
    timestamp: str = field(default_factory=now_utc)
    message_id: str = field(default_factory=new_id)

    def to_json(self) -> str:
        return json.dumps(asdict(self))

    @classmethod
    def from_json(cls, text: str) -> "Reading":
        return cls(**json.loads(text))