from typing import List, Dict, Optional

from src.effects import Effect


class Attack:
    """An attack is a named collection of effects.

    It's data-driven: compose different Effect instances to create
    varied behaviour without subclassing a Pokemon for every case.
    """

    def __init__(self, name: str, cost: Optional[Dict[str, int]] = None, effects: Optional[List[Effect]] = None):
        self.name = name
        self.cost = cost or {}
        self.effects = effects or []

    def execute(self, source: "Pokemon", target: "Pokemon", game=None):
        logs = []
        for effect in self.effects:
            try:
                res = effect.apply(source=source, target=target, game=game)
                if res:
                    logs.append(res)
            except Exception as e:
                logs.append(f"Error applying effect {effect}: {e}")
        return logs


class Pokemon:
    def __init__(self, name: str, p_type: str, health_points: int, owner=None):
        self.name = name
        self.p_type = p_type
        self.max_hp = health_points
        self.current_hp = health_points
        self.status = None
        self.energy: Dict[str, int] = {}
        self.attacks: List[Attack] = []
        self.owner = owner

    def perform_attack(self, attack_name: str, target: Optional["Pokemon"], game=None):
        attack = next((a for a in self.attacks if a.name == attack_name), None)
        if not attack:
            raise ValueError(f"Attack {attack_name} not found on {self.name}")
        return attack.execute(source=self, target=target, game=game)

    def take_damage(self, damage: int):
        self.current_hp -= damage
        if self.current_hp < 0:
            self.current_hp = 0

    def is_fainted(self) -> bool:
        return self.current_hp == 0

    def attach_energy(self, energy_type: str, amount: int = 1):
        self.energy[energy_type] = self.energy.get(energy_type, 0) + amount

    def remove_energy(self, energy_type: str, amount: int = 1):
        if self.energy.get(energy_type, 0) >= amount:
            self.energy[energy_type] -= amount
            if self.energy[energy_type] == 0:
                del self.energy[energy_type]
            return True
        return False

    def __str__(self):
        return f"{self.name} ({self.p_type}) - HP: {self.current_hp}/{self.max_hp} Status: {self.status}"