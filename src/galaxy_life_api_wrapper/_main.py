from typing import (
    Awaitable,
    Callable,
    Concatenate,
)
from ._routes import (
    _Alliances,
    _Users,
)
from ._services import Connection
from .typing import (
    P,
    T,
)

class APIWrapper():

    def __init__(self) -> None:

        self._connection = Connection()
        self.alliances = _Alliances(self._connection)
        self.users = _Users(self._connection)

    async def execute(
        self,
        operation: Callable[Concatenate['APIWrapper', P], Awaitable[T]],
        /,
        *args: P.args,
        **kwargs: P.kwargs,
    ) -> T:
        """Run an operation with one HTTP session for all its awaited queries."""
        return await self._connection.execute(operation, self, *args, **kwargs)
