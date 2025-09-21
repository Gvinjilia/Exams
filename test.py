# 2)
# def decode_rle(s):
#     numbers = '1234567890'
#     string = ''
#     for i in range(len(s) - 1):
#         if s[i + 1] in numbers:
#             string += s[i] * int(s[i + 1])
#         else:
#             pass
#     return string
    
# print(decode_rle('a3b2c1'))
# print(decode_rle("x5y1"))
# print(decode_rle(""))

# 3)
# def remove_punctuation(s):
#     punctuation = ':.,/-_+%!@#$^&*()*?'
#     result = ''

#     for i in s:
#         if i not in punctuation:
#             result += i
#     return result

# print(remove_punctuation("Hello, world!"))
# print(remove_punctuation("Python: easy? Yes!"))

# 4)

# def dict_intersection(d1, d2):
#     for i in d1:
#         for j in d2:
#             if i == j:
#                 return d1.get(i) + d2.get(j)
#     return {}
                
# print(dict_intersection({"a":1,"b":2},{"b":3,"c":4}))
# print(dict_intersection({"x":10},{"y":5}))


#  8)
# def max_product(nums):
#     for i in range(len(nums) - 1):
#         if i > 0:
#             sorted = nums[::-1]

#             for j in range(len(sorted) - 1):
#                 return sorted[j] * sorted[j + 1]
#         else:
#             return nums[i] * nums[i + 1]
    
# print(max_product([1,2,3,4]))
# print(max_product([-10,-20,5,3]))
# print(max_product([0,2]))