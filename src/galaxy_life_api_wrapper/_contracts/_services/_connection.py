from typing import Any
from ..._constants import API_URL

class Route:
    ...

class _Contract_Connection():
    _URL = API_URL

    @classmethod
    async def get(
        cls,
        route: Route,
        action: str,
        params: dict,
    ) -> Any:
        ...
