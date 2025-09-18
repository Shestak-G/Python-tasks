num1 = input()
num2 = input()
len1 = len(num1)
len2 = len(num2)
if len1 > len2:
    num2 = '0'*(len1-len2)+num2
    max_len = len1
else:
    num1 = '0'*(len2-len1)+num1
    max_len = len2
division = 0
result_str = ""
for i in range(max_len-1, -1, -1):
    bit1 = int(num1[i])
    bit2 = int(num2[i])
    total = bit1+bit2+division
    result_bit = total%2
    division = total//2
    result_str = str(result_bit)+result_str 
if division == 1:
    result_str = '1' + result_str
print(result_str)