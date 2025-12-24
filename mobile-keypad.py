# A simple mobile keypad using python

first_row = (1, 2, 3)
second_row = (4, 5, 6)
third_row = (7, 8, 9)
fourth_row = ("*", 0, "#")

num_pad = (first_row, second_row, third_row, fourth_row)

for row in num_pad:

  for number in row:
    print(number, end=" ")
  print()