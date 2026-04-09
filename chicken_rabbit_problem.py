# Chicken and Rabbit Problem in Python

def chicken_rabbit_problem(chickens, rabbits):
    total_heads = chickens + rabbits
    total_feet = 2 * chickens + 4 * rabbits
    return f'Total heads: {total_heads}, Total feet: {total_feet}'

# Example Usage
print(chicken_rabbit_problem(2, 3))  # 2 chickens, 3 rabbits
