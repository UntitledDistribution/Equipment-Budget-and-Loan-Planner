from readchar import readkey as rk

def check():

    print("Make selection...")
    a = rk()
    a = int(a)
    if not (a >= 0 and a <= 6): # Input Validation Check
        print("Invalid range")
        check()
    else:
        print("pass")
        check()

check()
