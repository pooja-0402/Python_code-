def zero_move(n):
    non_zero = []
    zero_no = 0
    for x in n:
        if x!= 0:
            non_zero.append(x)
        else:
            zero_no  +=1
    for i in range(zero_no) :
        non_zero.append(0)

    return non_zero    
user_input = input("enter a number with space  ")
n = [int(i) for i in  user_input.split() ]
result= zero_move(n)
print("result= ", result)


