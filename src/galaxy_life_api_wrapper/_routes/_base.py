from abc import ABC
from .._services import Connection

class Route(ABC):
    _name: str

    def __init__(
        self,
        connection: Connection,
    ) -> None:

        self._connection = connection
