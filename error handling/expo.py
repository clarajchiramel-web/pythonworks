def expo(base,power):
    return base**power

assert expo(2,3)==8,"test case1 failed with arg 2,3"
assert expo(1,5)==1,"test case2 failed with arg 1,5"
assert expo(4,2)==16,"test case3 failed with arg 4,2"
assert expo(3,3)==27,"test case4 failed with arg 3,3"

print("ok")