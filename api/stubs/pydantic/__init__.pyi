# Type stubs for pydantic
from typing import Any, Dict, Type, Optional

class BaseModel:
    def __init__(self, **data: Any) -> None: ...
    def dict(self) -> Dict[str, Any]: ...
    def json(self) -> str: ...
    
    class Config:
        pass
