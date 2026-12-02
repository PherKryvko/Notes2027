from datetime import UTC, datetime
import json
from uuid import uuid4

message = {
    "id": str(uuid4()),
    
    "created_at": datetime.now(UTC).isoformat(),
}

body = json.dumps(message)

back = json.loads(body)
