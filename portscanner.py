import socket #library  to be able to communicate with other machines with TCP and UDP protocols
import termcolor
 

def scan(target, ports): #this function iterates from one to any number specified in the ports line and then it will call to each number the scan_port function
    print('\n' + ' Starting Scan For ' + str(target))
    for port in range(1,ports + 1):
        scan_port(target, port)

#we initiate the function and will also tell py what ip address and port are
def scan_port(ipaddress, port):
    #first, we initiate the socket object to be able to create the TCP/UDP connection
    try:
        sock = socket.socket()
        sock.connect((ipaddress, port)) #connects to our target and our port and requires two different parameters, ip address and port. two potential outcomes:
                                        #1: it manages to connect (port is open) OR 2: it can't connect (port is closed) To handle them we use the try/except statement
        print("[+] Port Opened " + str(port)) #str converts the port (which is likely a number) into a string
        sock.close() # we close the socket object since we succesfully completed an action
    except:
        pass   

# this variable asks the user to input the ip address and port number to scan
targets = input("[*] Enter Targets To Scan(split them by ,): ") 
ports = int(input("[*] Enter How Many Ports You Want To Scan: "))
if ',' in targets:  #this says: If the comma is in the targets field (since the comma is what will be used to enter multiple ip addresses/targets), then
    print(termcolor.colored(("[*] Scanning Multiple Targets"), 'green'))
    for ip_addr in targets.split(','):
        scan(ip_addr.strip(' '), ports) # the strip function here is stripping the ip addresses off any empty spaces
else: #this is in the case only one IP address was specified (which would mean there are no commas)
            scan(targets, ports)