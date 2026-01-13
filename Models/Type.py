from enum import Enum

def get_encoded_type(type_name):
    if type_name == "normal":
        return Type.NORMAL.value
    elif type_name == "fire":
        return Type.FIRE.value
    elif type_name == "water":
        return Type.WATER.value
    elif type_name == "electric":
        return Type.ELECTRIC.value
    elif type_name == "grass":
        return Type.GRASS.value
    elif type_name == "ice":
        return Type.ICE.value
    elif type_name == "fighting":
        return Type.FIGHTING.value
    elif type_name == "poison":
        return Type.POISON.value
    elif type_name == "ground":
        return Type.GROUND.value
    elif type_name == "flying":
        return Type.FLYING.value
    elif type_name == "psychic":
        return Type.PSYCHIC.value
    elif type_name == "bug":
        return Type.BUG.value
    elif type_name == "rock":
        return Type.ROCK.value
    elif type_name == "ghost":
        return Type.GHOST.value
    elif type_name == "dragon":
        return Type.DRAGON.value
    elif type_name == "dark":
        return Type.DARK.value
    elif type_name == "steel":
        return Type.STEEL.value
    elif type_name == "fairy":
        return Type.FAIRY.value
    else:
        raise ValueError(f"Unknown type name {type_name}")

class Type(Enum):
    NORMAL = 0
    FIRE = 1
    WATER = 2
    ELECTRIC = 3
    GRASS = 4
    ICE = 5
    FIGHTING = 6
    POISON = 7
    GROUND = 8
    FLYING = 9
    PSYCHIC = 10
    BUG = 11
    ROCK = 12
    GHOST = 13
    DRAGON = 14
    DARK = 15
    STEEL = 16
    FAIRY = 17
