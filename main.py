# 1-misol

# numbers = [2, 4, 6, 8, 10]
# result=list(map(lambda x: x*2,numbers))
# print(result)

# 2-misol

# numbers = [1, 2, 3, 4, 5]
# natija=list(map(lambda x: x*x,numbers))
# print(natija)

# 3-misol

# names = ['ali', 'vali', 'hasan', 'husan']
# result=list(map(lambda x: x.upper(),names))
# print(result)

# 4-misol

# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# lst=list(filter(lambda x: x%2==0,numbers))
# print(lst)

# 5-misol

# numbers = [-5, 3, -1, 8, 0, -7, 4]
# natija=list(filter(lambda x: x>0,numbers))
# print(natija)

# 6-misol

# words = ['olma', 'python', 'go', 'dasturlash', 'java']
# result=list(filter(lambda x: len(x)>5,words))
# print(result)

# 7-misol

# numbers = [5, 10, 15, 20]
# natija=list(map(lambda x: x+10,numbers))
# print(natija)

# 8-misol

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# result=list(filter(lambda x: x%2==0,numbers))
# natija=list(map(lambda x: x*x,result))
# print(natija)

# 9-misol

# names = [' ali', 'VALI ', ' HaSaN ', 'husan']
# result=list(map(lambda x: x.strip(),names))
# result_2=list(map(lambda x: x.capitalize(),result))
# print(result_2)

# 10-misol

# def new_royxat(lst):
#     lst_1=filter(lambda x: x['price']>500000,lst)
#     result=list(map(lambda x: {
#         'name' : x['name'],
#         'price' : int(x['price'] * 0.9)
#         },lst_1
#         ))
#     return result


# products = new_royxat([
#  {'name': 'Telefon', 'price': 3000000},
#  {'name': 'Sichqoncha', 'price': 150000},
#  {'name': 'Noutbuk', 'price': 7000000},
#  {'name': 'Klaviatura', 'price': 400000},
# ])
# print(products)

# 11-misol

# def student(lst):
#     lst_1=filter(lambda x: x['score']>=60,lst)
   
#     result=list(map(lambda x:{
#         'name' : x['name'],
#         'score' : x['score'],
#         'grade' : 
#         'A' if 90<=x['score']<=100
#         else 'B' if 70<=x['score']<=89
#         else 'C' 
#     },lst_1
#     ))

#     return result

# students = [
#  {'name': 'Ali', 'score': 78},
#  {'name': 'Vali', 'score': 45},
#  {'name': 'Hasan', 'score': 92},
#  {'name': 'Husan', 'score': 60},
#  {'name': 'Sardor', 'score': 38},
# ]

# print(student(students))