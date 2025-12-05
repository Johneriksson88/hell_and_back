from dataclasses import dataclass, field

@dataclass
class Archetype:
    name: str
    base_hp: int
    hp_per_level: int
    stat_mods: dict[str, int] = field(default_factory=dict)