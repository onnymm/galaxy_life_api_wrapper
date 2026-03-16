from typing import TypedDict
from .._base import (
    _AllianceRole,
    _HQLevel,
)

class AlliancePlayer(TypedDict):
    Name: str
    Avatar: str
    Level: int
    AllianceRole: _AllianceRole
    TotalWarPoints: int

class AllianceEmblem(TypedDict):
    Shape: int
    Pattern: int
    Icon: int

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

class Planet(TypedDict):
    OwnerId: str
    HQLevel: _HQLevel

class User(TypedDict):
    Id: str
    Name: str
    Avatar: str
    Level: int
    Experience: int
    TutorialCompleted: bool
    AllianceId: str
    Planets: list[Planet]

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
