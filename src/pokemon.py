class Pokemon:
    def __init__(self, name, p_type, health_points):
        self.name = name
        self.p_type = p_type
        self.health_points = health_points

    def attack(self, other):
        # Placeholder for attack logic
        pass

    def take_damage(self, damage):
        self.health_points -= damage
        if self.health_points < 0:
            self.health_points = 0

    def is_fainted(self):
        return self.health_points == 0

    def __str__(self):
        return f"{self.name} ({self.p_type}) - HP: {self.health_points}"