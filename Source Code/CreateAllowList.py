#Created by: Skrix-7
#This file is used to create the allowlist for your network.

#Importing the required libraries
import json
from scapy.all import sniff, DHCP, BOOTP, IP

#Dictionary to store the senders of the packets
dhcpServers={}

#This shows the packets contents and stores it within a dictionary
def packet_callback(packet):
    #packet.show()

    #This checks the packet to see if it has a DHCP layer for validation
    if DHCP in packet and BOOTP in packet:

        #If so it retrieves the source IP and MAC address
        sourceIP=packet[IP].src
        sourceMAC=packet[BOOTP].charaddr

        #Stores the source IP and MAC address into the dictionary
        dhcpServers["Source IP"]=sourceIP
        dhcpServers["Source MAC"]=sourceMAC

def sniffNetwork(interface):

    #This sniffs the network interface on ports 67 and 68 for udp packets
    sniff(iface=interface, filter="udp port 67 or udp port 68", prn=packet_callback, store=False)

#Displays all the source IP's from the sniffing
print(dhcpServers)

#This creates a json log file with all the IP's of the dhcp servers
def buildAllowList(servers):

    #Converts the dictionary to a json formatted string
    jsonData=json.dumps(dhcpServers)

    #Writes the contents of the dictionary to the log file
    with open('allowList.json', 'w') as file:
        file.write(jsonData)

#This pulls the log file into memory for analysis
def pullAllowList():

    #Opens the file and reads it into the dictionary
    with open('allowList.json', 'r') as file:
        dhcpServers=json.load(file)

    #Displays the servers to the user
    print(dhcpServers)

#Begins the analysis
sniffNetwork("eth0")
buildAllowList(dhcpServers)