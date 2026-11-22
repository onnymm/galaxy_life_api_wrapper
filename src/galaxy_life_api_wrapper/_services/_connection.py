import aiohttp
import json
from json import JSONDecodeError
from typing import Any
from .._constants import API_URL
from .._contracts import (
    _Contract_Connection,
    _Contract_Route as Route,
)

class Connection(_Contract_Connection):
    _URL = API_URL

    @classmethod
    async def get(
        cls,
        route: Route,
        action: str,
        params: dict | None,
    ) -> Any:

        # Get route name
        route_name = route._name
        # Build complete URL
        url = f'{cls._URL}/{route_name}/{action}'

        # Start client session
        async with aiohttp.ClientSession() as session:
            # Get response from API
            async with session.get(url, params=params) as response:
                response.raise_for_status()
                response_body = await response.text()
                try:
                    return json.loads(response_body)
                except JSONDecodeError as error:
                    raise JSONDecodeError(
                        f'Expected JSON from {route_name}/{action} '
                        f'(HTTP {response.status}): {error.msg}',
                        error.doc,
                        error.pos,
                    ) from error
