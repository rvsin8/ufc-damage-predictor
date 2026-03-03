class FighterState:
    def __init__(self, name):
        self.name = name
        self.health = 100
        self.strikes_landed = 0
        self.damage_taken = 0

    def apply_damage(self, amount):
        self.health = max(0, self.health - amount)
        self.damage_taken += amount

    def land_strike(self):
        self.strikes_landed += 1