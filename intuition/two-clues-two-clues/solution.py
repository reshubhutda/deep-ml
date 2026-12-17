import math

def combine(base_chance, clue_chances):
    # base_chance: chance it was the dog before any clue
    # clue_chances: chance it was the dog with each clue alone (same base)
    # return the chance it was the dog with all the clues
    yes, no = base_chance, 1 - base_chance
    if len(clue_chances) == 0:
        return base_chance
    else:
        yes = base_chance * math.prod([i / base_chance for i in clue_chances])
        no = (1 - base_chance) * math.prod([(1 - i) / (1 - base_chance) for i in clue_chances])
        total = yes + no
        return yes/total
        