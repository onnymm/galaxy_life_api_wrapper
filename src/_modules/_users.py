from src import Route
from src.types import (
    User,
    PlayerStats,
)

class _Users(Route):
    _name = 'Users'

    async def name(
        self,
        name: str,
    ) -> User:

        return await self._main.get(self, 'name', {'name': name})

    async def get(
        self,
        id_: str,
    ) -> User:

        return await self._main.get(self, 'get', {'id': id_})

    async def search(
        self,
        name: str,
    ) -> list[User]:

        return await self._main.get(self, 'search', {'name': name})

    async def steam(
        self,
        id_: str,
    ) -> User:

        return await self._main.get(self, 'steam', {'steamId': id_})

    async def platform_id(
        self,
        user_id: str,
    ) -> str:

        return await self._main.get(self, 'platformId', {'userId': user_id})

    async def stats(
        self,
        id_: str,
    ) -> PlayerStats:

        return await self._main.get(self, 'stats', {'id': id_})

    async def users_count(
        self,
    ) -> int:

        return await self._main.get(self, 'count', None)