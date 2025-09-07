from src import Route
from src.types import AllianceAttributes

class _Alliances(Route):
    _name = 'Alliances'

    async def get(
        self,
        name: str
    ) -> AllianceAttributes:

        return await self._main.get(self, 'get', {'name': name})

    async def search(
        self,
        name: str,
    ) -> list[AllianceAttributes]:

        return await self._main.get(self, 'search', {'name': name})
