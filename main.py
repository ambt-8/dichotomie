def f(x):
    return x**2 - 2

def dichotomie(a, b,precs):
    
    if a > b:
        a,b = b,a

    while abs(b-a) > precs:
        c = (a+b)/2
        if f(a)*f(c)<=0:
            b = c
        else:
            a = c

    return a,b

print(dichotomie(2,-3, 0.000000001))

        

    