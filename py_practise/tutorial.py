# def safe_margin(revenue, expenses) :
#     try:
#         margin = (revenue - expenses) * 100 / revenue
#         print(f"Margin : {margin:.2f}%")
#     except ZeroDivisionError :
#         print("Revenue is 0. Can't calculate margin")

# safe_margin(0, 20)
# safe_margin(20, 20)


# try:
#     age = int("twenty")
# except ValueError as e:
#     print("could not convert to a number")
#     print("Technical detail", e)

# def safe_chai_bill(cups,price_per_cup) :
#     try:
#         cups = int(cups)
#         price_per_cup =  int(price_per_cup)

#         if (cups < 1):
#             return print("Cups must be atleast 1")
            
#     except ValueError as e:
#         return print("Please enter only numbers")
        
#     total_bill = cups * price_per_cup

#     return total_bill;

# print(safe_chai_bill('3','15'))
# print(safe_chai_bill(2,15))
# print(safe_chai_bill('two',15))
# print(safe_chai_bill(0,15))

# from collections import Counter

# fruits = ['mango', 'banana', 'apple', 'orange']

# result = Counter(fruits)

# print(result.keys())