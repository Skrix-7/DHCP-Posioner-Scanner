# DHCP-Posioner-Scanner

This tool is a DHCP Poisoner detector, in principle it sniffs DHCP packets travelling across the network and compares them to a list of known and verified DHCP servers and checks if the sender of the packet is verified. If not then the event is logged and shown to the user.

** Author: ** Skrix-7
** Version: ** v0.0 | 22-10-2026

## Table Of Contents

- [Why This Exists](#why-this-exists)
- [Features](#features)
- [Technologies In Use](#technologies-in-use)
- [Project structure](#project-structure)
- [Testing](#testing)

## Why This Exists

### The Problem Being Solved

Networks today are vulnerable to rogue DHCP sevrers that respond to requests with malicious configuration settings. This allows for DHCP spoofing attacks and disrupting network traffic leaving networks vulnerable for further attacks.

### Stakeholders In This Project

This affects network admins, IT support teams and anyone else responsible for maintaining a secure network. It is most notable for large offices, labs and schools where true security is not always present.

## Features

- DHCP Offer Requesting
- Packet Sniffing
- DHCP Packet Analysis

## Technologies In Use

- Npcap (Windows Only) - Allows packet capture and sending on windows machines. 
- scapy (2.8.0) - Used for packet sniffing, crafting and analysis.

## Testing

### Project Setup

#### Windows

1. Install Npcap

2. Open a terminal as administrator and run this:
- py -m pip install -r requirements.txt
- py app.py

#### Linux & macOS

1. Open a terminal and run this:
- python3 -m pip install -r requirements.txt
- sudo python3 app.py
