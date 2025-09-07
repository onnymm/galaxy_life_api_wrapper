import aiohttp
import json
from ._base import (
    _BaseAPIWrapper,
    _BaseRoute,
)
from ._modules import (
    _Alliances,
    _Users,
)

class APIWrapper(_BaseAPIWrapper):

    def __init__(self) -> None:

        self.alliances = _Alliances(self)
        self.users = _Users(self)

    async def get(self, route: _BaseRoute, action: str, params: dict):

        async with aiohttp.ClientSession() as session:

            async with session.get(f'{self.URL}/{route._name}/{action}', params=params) as response:

                data = json.loads(await response.text())

                return data
