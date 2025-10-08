while True:
    fn = input()
    fn = str(fn)
    if fn == 'c':
        break
    else:
        try:
            fn = float(fn)
        except ValueError:
            print("thats not a number or c")
            continue
    result = fn
    while True:
        sign = input()
        if sign == '=':
            print(result)
            break
        else:
            sn = float(input())
            if sign == '+':
                result += sn
            elif sign == '-':
                result -= sn
            elif sign == '*':
                result *= sn
            elif sign == '/':
                result /= sn
            else:
                print('thats not a sign')
                continue