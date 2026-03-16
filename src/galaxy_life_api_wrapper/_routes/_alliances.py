from ._base import Route
from ..typing import AllianceAttributes

class _Alliances(Route):
    _name = 'Alliances'

    async def get(
        self,
        name: str
    ) -> AllianceAttributes:

        return await self._connection.get(self, 'get', {'name': name})

    async def search(
        self,
        name: str,
    ) -> list[AllianceAttributes]:

        return await self._connection.get(self, 'search', {'name': name})
