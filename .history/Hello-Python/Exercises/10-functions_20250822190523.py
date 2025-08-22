# 1. Declare a function add_two_numbers. It takes two parameters and it returns a sum.

def add_two_numbers(a, b):
    return a + b;

# 2.  Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.

import math

def area_of_circle(r):
    return math.pi * r * r;

# 3. Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. 
#   Check if all the list items are number types. If not do give a reasonable feedback.

def add_all_nums(*args):
    if all(isinstance(i, (int, float)) for i in args):
        return sum(args)
    else:
        return "Todos los elementos deben ser números."

# 4. Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. Write a function which converts °C to °F, convert_celsius_to-fahrenheit.

def convert_celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

# 5. Write a function called check-season, it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer.
# 6. Write a function called calculate_slope which return the slope of a linear equation
# 7. Quadratic equation is calculated as follows: ax² + bx + c = 0. Write a function which calculates solution set of a quadratic equation, solve_quadratic_eqn.
# 8. Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list.
9. reverse_list

10. capitalize_list_items

11. add_item

12. remove_item

13. sum_of_numbers

14. sum_of_odds

15. sum_of_even
