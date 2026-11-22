import aiohttp
import json
from contextvars import ContextVar
from json import JSONDecodeError
from typing import Any, Awaitable, Callable
from .._constants import API_URL
from .._contracts import (
    _Contract_Connection,
    _Contract_Route as Route,
)

from ..typing import (
    P,
    T,
)

class Connection(_Contract_Connection):
    _URL = API_URL

    def __init__(self) -> None:
        self._session: ContextVar[aiohttp.ClientSession | None] = ContextVar(
            'session', default=None,
        )

    async def execute(
        self,
        operation: Callable[P, Awaitable[T]],
        /,
        *args: P.args,
        **kwargs: P.kwargs,
    ) -> T:
        async with aiohttp.ClientSession() as session:
            token = self._session.set(session)
            try:
                return await operation(*args, **kwargs)
            finally:
                self._session.reset(token)

    async def get(
        self,
        route: Route,
        action: str,
        params: dict | None,
    ) -> Any:
        session = self._session.get()
        if session is not None:
            return await self._get(session, route, action, params)
        async with aiohttp.ClientSession() as session:
            return await self._get(session, route, action, params)

    async def _get(
        self,
        session: aiohttp.ClientSession,
        route: Route,
        action: str,
        params: dict | None,
    ) -> Any:
        path = f'{route._name}/{action}'
        async with session.get(f'{self._URL}/{path}', params=params) as response:
            response.raise_for_status()
            response_body = await response.text()
            try:
                return json.loads(response_body)
            except JSONDecodeError as error:
                raise JSONDecodeError(
                    f'Expected JSON from {path} '
                    f'(HTTP {response.status}): {error.msg}',
                    error.doc,
                    error.pos,
                ) from error
