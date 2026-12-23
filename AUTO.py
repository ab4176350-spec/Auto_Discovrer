import subprocess
print("============== AUTO DISCVERER v0.1 ==============")
print("Follow us in instagram : ae.s21")
print("Note : This tool only for kali linux .")
print("For Nmap Enter -1- For Dirb Enter -2- For Ping -3-")
tool = input("What tool do you need : ").strip().lower()
if tool in ["1"] :
    print("Selected tool (Nmap)")
    ip = input("Enter IP address : ") 
    subprocess.run(["nmap", ip])
elif tool in ["2"] :
    print("Selected tool (Dirb)")
    urll = input("Enter URL : ")
    subprocess.run(["dirb", urll])
elif tool in ["3"] :
    print("Selected tool (Ping)")
    ipp = input("Enter IP address : ")
    subprocess.run(["ping", ipp])

