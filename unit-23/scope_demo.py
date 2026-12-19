counter=0

def show_local ():
    name="python student"
    print("Local variable:", name)

def show_global():
    print("Global variable:",counter)

def increase_country ():
    global counter
    counter += 1
    print ("Counter:", counter)

show_local()
show_global()

