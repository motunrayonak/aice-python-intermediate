def safe_divide(a,b):
    if b ==0:
        return None,"Error: cannot divide by 0."
    return a/b, None

result, error = safe_divide(10,2)

if error:
    print("Valid case:", error)
else:
    print("Valid case: Result =",result)

    result,error=safe_divide(10,0)
    if error:
        print("Invalid case:", error)
    else:
        print("Invalid case: Result =",result)

