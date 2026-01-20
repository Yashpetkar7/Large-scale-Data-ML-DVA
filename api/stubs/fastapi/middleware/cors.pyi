# Type stubs for fastapi.middleware.cors
from typing import Any, List, Optional

class CORSMiddleware:
    def __init__(
        self,
        app: Any,
        allow_origins: List[str] = ...,
        allow_credentials: bool = False,
        allow_methods: List[str] = ...,
        allow_headers: List[str] = ...,
        **kwargs: Any
    ) -> None: ...
