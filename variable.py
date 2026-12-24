name = "muskan"
port = 8080
load = 0.75
print(name)
print("Portnumber is:", port, "And name is: ", name)
print("total load of cpu is: ",load)
OS_name = input("os name is:")
print("os name of the aws machine: ", OS_name)
FLAG = name.startswith("m")
print(FLAG)
s = name.strip()
print(s)

#/CODE FROM CO-PILOT
print(name)
print(f"Portnumber is: {port} And name is:  {name}")
print(f"total load of cpu is:  {load}")

os_name = input("os name is:")
print(f"os name of the aws machine:  {os_name}")

flag = name.startswith("m")
print(flag)
print(name)