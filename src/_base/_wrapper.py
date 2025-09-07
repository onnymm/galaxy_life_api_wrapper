from ._base import _BaseRoute
from ._url import API_URL

class _BaseAPIWrapper():

    URL = API_URL

    @classmethod
    async def get(
        cls,
        route: _BaseRoute,
        action: str,
        params: dict,
    ):
        ...
