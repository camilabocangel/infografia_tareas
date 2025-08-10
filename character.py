import random

class Character:
    def __init__(
        self, 
        character_type: str,
        hp: int, 
        base_damage: int, 
        parry_prob: float, 
        crit_prob: float,
        ability: list  
    ):
        self.character_type = character_type
        self.hp = hp
        self.base_damage = base_damage
        self.parry_prob = parry_prob
        self.crit_prob = crit_prob
        self.name = "default"
        self.ability = ability  
        self.active_effects = {}  
    
    def attack(self, other):
        damage_mod = 1
        if "aumento_dano" in self.active_effects:
            damage_mod *= self.active_effects["aumento_dano"]
            self.active_effects["turnos_aumento_dano"] -= 1
            if self.active_effects["turnos_aumento_dano"] <= 0:
                del self.active_effects["aumento_dano"]
                del self.active_effects["turnos_aumento_dano"]
        
        damage = self.base_damage * damage_mod
        if random.random() <= self.crit_prob:
            damage *= 2
            print(f"¡Golpe crítico de {self.name}!")
        
        print(f"{self.name} ataca a {other.name} con {damage:.1f} de daño")
        other.hurt(damage)
    
    def hurt(self, damage: int):
        if random.random() <= self.parry_prob:
            print(f"{self.name} hizo parry! No recibe daño")
            damage_taken = 0
        else:
            damage_taken = damage
        
        self.hp -= damage_taken
        print(f"{self.name} recibe {damage_taken} de daño. HP restante: {self.hp}")
    
    def use_ability(self, target):
        if not self.ability:
            print("Este personaje no tiene habilidades")
            return
        
        print(f"\n{self.name} usa {self.ability[0]} ({self.ability[1]})!")
        
        if self.ability[1] == "uso único":
            if "Ataque" in self.ability[0]:
                extra_damage = self.ability[2]
                target.hurt(extra_damage)
            elif "Curación" in self.ability[0]:
                self.hp += self.ability[2]
                print(f"{self.name} se cura {self.ability[2]} HP!")
            self.ability = None
            
        elif self.ability[1] == "turnos":
            if "Buff" in self.ability[0]:
                self.active_effects["aumento_dano"] = 1.5
                self.active_effects["turnos_aumento_dano"] = self.ability[2]
            elif "Escudo" in self.ability[0]:
                self.parry_prob += 0.3
                self.active_effects["turnos_aumento_parry"] = self.ability[2]
            
        elif self.ability[1] == "usos":
            if "Ataque" in self.ability[0]:
                target.hurt(self.ability[2])
            self.ability[2] -= 1
            if self.ability[2] <= 0:
                self.ability = None
    
    def set_name(self, name):
        self.name = name
    
    def is_alive(self):
        return self.hp > 0
    
    def __str__(self):
        return f"{self.name} ({self.character_type}): HP={self.hp}, Daño={self.base_damage}"
