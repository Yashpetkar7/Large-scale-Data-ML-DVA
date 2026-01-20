# Type stubs for fastapi.responses
from typing import Any

class JSONResponse:
    def __init__(self, content: Any, status_code: int = 200, **kwargs: Any) -> None: ...
