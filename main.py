from character import Character
import random

def choose_ability(abilities):
    print("\nElige una habilidad:")
    for i, (name, _) in enumerate(abilities, 1):
        print(f"{i}. {name}")
    
    choice = int(input("Opción (1-2): ")) - 1
    name = abilities[choice][0]
    
    print("\nElige el tipo de habilidad:")
    print("1. Un solo uso")
    print("2. X turnos de duración")
    print("3. X usos")
    type_choice = int(input("Opción (1-3): "))
    
    if type_choice == 1:
        ability_type = "uso único"
        value = 1
    elif type_choice == 2:
        turns = int(input("¿Cuántos turnos? "))
        ability_type = "turnos"
        value = turns
    else:
        uses = int(input("¿Cuántos usos? "))
        ability_type = "usos"
        value = uses
    
    return [name, ability_type, value]

def create_character(player_num):
    print(f"\nCreando personaje para Jugador {player_num}:")
    
    #tipo  personaje
    print("Tipos disponibles: 1. Rogue, 2. Tank, 3. Wizard, 4. Paladin")
    char_type = int(input("Elige tipo (1-4): "))
    
    # 
    if char_type == 1:  # Rogue
        hp = 30
        damage = 10
        parry = 0.2
        crit = 0.4
        abilities = [
            ["Ataque sigiloso", "Inflige daño extra"],
            ["Esquivar", "Aumenta probabilidad de parry"]
        ]
    elif char_type == 2:  # Tank
        hp = 60
        damage = 5
        parry = 0.5
        crit = 0.1
        abilities = [
            ["Golpe contundente", "Daño adicional"],
            ["Escudo defensivo", "Aumenta defensa temporalmente"]
        ]
    elif char_type == 3:  # Wizard
        hp = 20
        damage = 15
        parry = 0.1
        crit = 0.5
        abilities = [
            ["Bola de fuego", "Ataque mágico potente"],
            ["Escudo arcano", "Protección mágica"]
        ]
    else:  #paladin
        hp = 40
        damage = 8
        parry = 0.3
        crit = 0.2
        abilities = [
            ["Ataque sagrado", "Daño con bendición"],
            ["Curación divina", "Restaura salud"]
        ]
    
    #habilidad
    ability = choose_ability(abilities)
    
    #personaje
    char = Character(
        ["Rogue", "Tank", "Wizard", "Paladin"][char_type-1],
        hp, damage, parry, crit, ability
    )
    
    # poner nombre
    name = input("Nombre del personaje: ")
    char.set_name(name)
    
    return char

def main():
    print("=== MINI JUEGO DE PELEA ===")
    
   
    n_players = int(input("Número de jugadores (2-4): "))
    players = [create_character(i+1) for i in range(n_players)]
    
    #turnos
    n_turns = int(input("Número de turnos: "))
    
    # jueguito
    for turn in range(1, n_turns+1):
        print(f"\n=== TURNO {turn} ===")
        
        # orden aleatorio de ataque
        random.shuffle(players)
        alive_players = [p for p in players if p.is_alive()]
        
        if len(alive_players) < 2:
            print("No hay suficientes jugadores vivos para continuar!")
            break
        
        for attacker in alive_players:
            if not attacker.is_alive():
                continue
                
            print(f"\nTurno de {attacker}")
            
            # acción
            action = input("¿Qué quieres hacer? 1. Ataque normal, 2. Usar habilidad: ")
            
            # objetivo
            targets = [p for p in alive_players if p != attacker]
            print("Objetivos disponibles:")
            for i, target in enumerate(targets, 1):
                print(f"{i}. {target}")
            target_choice = int(input("Elige objetivo (número): ")) - 1
            target = targets[target_choice]
            
            if action == "1":
                attacker.attack(target)
            else:
                if attacker.ability:
                    attacker.use_ability(target)
                else:
                    print("¡No tienes habilidades disponibles!")
                    attacker.attack(target)  
            
            
            if not target.is_alive():
                print(f"¡{target.name} ha sido derrotado!")
    
    # the end
    print("\n=== FIN DEL JUEGO ===")
    print("Estado final:")
    for player in players:
        status = "VIVO" if player.is_alive() else "DERROTADO"
        print(f"{player}: {status}")

if __name__ == "__main__":
    main()