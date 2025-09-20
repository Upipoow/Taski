print("what to do?", ">1< if kl -> bt", ">2< if bt -> kl")
v = int(input())
if v == 1:
    print("enter number:")
    num = int(input())
    bt = num * 1024
    print(bt)
else:
    print("enter number:")
    mun = int(input())
    kl = mun / 1024
    print(kl)