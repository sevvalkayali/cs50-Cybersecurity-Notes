from string import digits

#print all the combinations for a 4 digit number password:
for i in digits:
    for j in digits:
        for k in digits:
            for l in digits:
                print(i,j,k,l)
