from ._routes import (
    _Alliances,
    _Users,
)

class APIWrapper():

    def __init__(self) -> None:

        # Routes initialization
        self.alliances = _Alliances()
        self.users = _Users()
