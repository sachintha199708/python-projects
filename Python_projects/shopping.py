# Shopping cart program
from platform import processor

foods =[]
prices = []
total = 0


while True:
    food = input('Enter a food you like(q to quit); ')
    if food.lower() == 'q':
        break
    else:
        price = float(input(f"Enter the price of a {food};Rs. "))
        foods.append(food)
        prices.append(price)

print('------ YOUR CART----')

for food in foods:
    print(food,end=" ")
print()

for price in prices:
    total += price
    print(price,end=" ")
print()



print(f'Your total is; Rs.{total}')


