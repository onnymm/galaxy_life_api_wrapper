from typing import Any
from ..._constants import API_URL
from .._route import _Contract_Route as Route

class _Contract_Connection():
    _URL = API_URL

    async def get(
        self,
        route: Route,
        action: str,
        params: dict | None,
    ) -> Any:
        ...
