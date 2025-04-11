def checking():
    def do_local():
        test="this is local"
    def do_non_local():
        nonlocal test
        test="this is non_local"
    def do_global():
        global test
        test="this  is  global "
    test="default value"
    do_non_local()
    print(test)
    do_global()
checking()
print("this is the main"+test)