from ._wrapper import _BaseAPIWrapper
from abc import ABC

class Route(ABC):
    _name: str

    def __init__(
        self,
        main: _BaseAPIWrapper,
    ) -> None:

        self._main = main