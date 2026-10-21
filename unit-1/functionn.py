#for up coming prascticeee..
def get_max(*num):
    if len(num)==0:
        return None
    max_num=num[0]
    for n in num:
        if n > max_num:
            max_num=n
    return max_num
print(get_max(10,12,45,655,55))
print(get_max('soham','zpriaya','Aaual'))
