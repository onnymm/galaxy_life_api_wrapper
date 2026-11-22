# Galaxy Life API Wrapper

An asynchronous Python client for looking up Galaxy Life players, player statistics and alliances.

## Installation

With Python 3.10 or later and Git installed, run:

```bash
python -m pip install git+https://github.com/onnymm/galaxy_life_api_wrapper.git
```

----

## Index

- [Quick start](#quick-start)
- [Run several queries with `execute`](#shared-session)
- [Response types](#response-types)
- [Error handling](#error-handling)

**[Users](#users)**

- [`users.name` — Look up a player by name](#usersname--look-up-a-player-by-name)
- [`users.get` — Get a player by ID](#usersget--get-a-player-by-id)
- [`users.search` — Search for players](#userssearch--search-for-players)
- [`users.steam` — Find a player by Steam ID](#userssteam--find-a-player-by-steam-id)
- [`users.platform_id` — Get a platform ID](#usersplatform_id--get-a-platform-id)
- [`users.stats` — Read player statistics](#usersstats--read-player-statistics)
- [`users.users_count` — Count users](#usersusers_count--count-users)

**[Alliances](#alliances)**

- [`alliances.get` — Get an alliance by name](#alliancesget--get-an-alliance-by-name)
- [`alliances.search` — Search for alliances](#alliancessearch--search-for-alliances)

----

## Quick start

Create an `APIWrapper` and await a route method inside an async function. This script prints the total number of users:

```python
import asyncio

from galaxy_life_api_wrapper import APIWrapper


async def main():
    api = APIWrapper()
    count = await api.users.users_count()
    print(count)


if __name__ == "__main__":
    asyncio.run(main())
```

An application can keep one wrapper instance and pass it to the functions that need it. Each standalone route call opens an HTTP session and closes it after the request.

----

## Shared session

Use `await api.execute(operation, *args, **kwargs)` when several queries belong to one operation. Pass the async function itself. The wrapper supplies itself as the first argument, forwards the remaining arguments and returns the function's result.

```python
from galaxy_life_api_wrapper import APIWrapper
from galaxy_life_api_wrapper.typing import User


async def get_many_users(instance: APIWrapper, user_ids: list[str]) -> list[User]:
    return [await instance.users.get(id_) for id_ in user_ids]


async def load_players(api: APIWrapper, ids: list[str]) -> list[User]:
    return await api.execute(get_many_users, user_ids=ids)
```

Each invocation opens one session for its callback. Both `instance.users` and `instance.alliances` use that session. Await all queries before the callback returns. The wrapper closes the session when the callback finishes or raises an exception. Concurrent `execute()` calls on the same wrapper each have their own session.

The route examples below run inside an async function with an `api` instance. Replace the example names and IDs with values from the game. Import any response types used in annotations from `galaxy_life_api_wrapper.typing`.

----

## Users

### `users.name` — Look up a player by name

Use the player's in-game name.

```python
player: User = await api.users.name(name="PlayerName")
```

### `users.get` — Get a player by ID

Pass the Galaxy Life player ID, available as `player["Id"]` on a user record.

```python
player: User = await api.users.get(id_="PLAYER_ID")
```

### `users.search` — Search for players

Iterate over the matches to read each player's name or ID.

```python
matches: list[User] = await api.users.search(name="PlayerName")
```

### `users.steam` — Find a player by Steam ID

Pass the Steam account ID as a string.

```python
player: User = await api.users.steam(id_="STEAM_ID")
```

### `users.platform_id` — Get a platform ID

Pass the Galaxy Life player ID to retrieve its associated platform identifier.

```python
platform_id: str = await api.users.platform_id(user_id="PLAYER_ID")
```

### `users.stats` — Read player statistics

Use the Galaxy Life player ID. For example, `stats["TotalPlayTimeInMs"]` gives play time in milliseconds.

```python
stats: PlayerStats = await api.users.stats(id_="PLAYER_ID")
```

### `users.users_count` — Count users

Returns the total user count. This call takes no arguments.

```python
count: int = await api.users.users_count()
```

----

## Alliances

### `alliances.get` — Get an alliance by name

The returned dictionary includes the alliance level, war record and member list.

```python
alliance: AllianceAttributes = await api.alliances.get(name="AllianceName")
```

### `alliances.search` — Search for alliances

Iterate over the matching alliances to read their names and war points.

```python
matches: list[AllianceAttributes] = await api.alliances.search(name="AllianceName")
```

## Response types

The client returns decoded JSON. Its `TypedDict` annotations describe expected keys for editors and type checkers. Access fields by their original case, for example `player["Name"]`. The client does not validate response schemas at runtime.

| Type | Contents |
| --- | --- |
| `User` | Player ID, name, level, experience, alliance ID and a list of planets |
| `Planet` | Owner ID and headquarters level |
| `PlayerStats` | Counters for play time, combat, resources and social activity |
| `AllianceAttributes` | Alliance details, emblem, war statistics and members |
| `AlliancePlayer` | A member's name, level, role, avatar and war points |
| `AllianceEmblem` | Shape, pattern and icon identifiers |

The typing package also exports `P` and `T`, the type parameters that preserve a callback's arguments and result type in `execute()`.

### `User`

```python
class User(TypedDict):
    Id: str
    Name: str
    Avatar: str
    Level: int
    Experience: int
    TutorialCompleted: bool
    AllianceId: str
    Planets: list[Planet]
```

### `Planet`

```python
class Planet(TypedDict):
    OwnerId: str
    HQLevel: Literal[1, 2, 3, 4, 5, 6, 7, 8, 9]
```

### `PlayerStats`

```python
class PlayerStats(TypedDict):
    TotalPlayTimeInMs: int
    NpcsAttacked: int
    PlayersAttacked: int
    TimesAttacked: int
    StarbasesDestroyed: int
    BuildingsDestroyed: int
    DamageDoneInAttacks: int
    ObstaclesRecycled: int
    CoinsSpent: int
    MineralsSpent: int
    CoinsFromAttacks: int
    MineralsFromAttacks: int
    ScoreFromAttacks: int
    NukesUsed: int
    TroopsTrained: int
    TroopSizesDonated: int
    FriendsHelped: int
    GiftsReceived: int
    GiftsSent: int
    ColoniesMoved: int
    RivalsWon: int
    ChipsWonFromRivals: int
```

### `AllianceAttributes`

```python
class AllianceAttributes(TypedDict):
    Id: str
    Name: str
    Description: str
    Emblem: AllianceEmblem
    AllianceLevel: int
    WarPoints: int
    WarsWon: int
    WarsLost: int
    InWar: bool
    OpponentAllianceId: str
    Members: list[AlliancePlayer]
```

### `AlliancePlayer`

`AllianceRole` uses:
- `0` for general
- `1` for captain
- `2` for private

```python
class AlliancePlayer(TypedDict):
    Name: str
    Avatar: str
    Level: int
    AllianceRole: Literal[0, 1, 2] # type is actually _AllianceRole as an alias
    TotalWarPoints: int
```

### `AllianceEmblem`

```python
class AllianceEmblem(TypedDict):
    Shape: int
    Pattern: int
    Icon: int
```

----

## Error handling

The client checks the HTTP status before decoding the body. A 404 or 503 raises `aiohttp.ClientResponseError`, even when the server sends an HTML error page. If a successful response contains invalid JSON, the client raises `json.JSONDecodeError` with the route and HTTP status in its message.

```python
from json import JSONDecodeError

from aiohttp import ClientResponseError

from galaxy_life_api_wrapper import APIWrapper


async def show_player(api: APIWrapper, player_id: str):
    try:
        player = await api.users.get(player_id)
    except ClientResponseError as error:
        print(f"Player lookup failed (HTTP {error.status}).")
    except JSONDecodeError as error:
        print(error.msg)
    else:
        print(player["Name"])
```
