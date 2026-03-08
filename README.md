# Python Fail2Ban Script

This project simulates a simple version of the Fail2Ban security tool using Python.

The script analyzes login attempts from a list of logs. Each log entry contains an IP address, username, and login status (success or failed).

The program counts how many times each IP address failed to log in. If an IP address fails 3 or more times, it is considered suspicious and added to a banned list.

When an IP is banned, the script calls a function that simulates blocking the IP on three different firewalls using a while loop.

Main components of the program:

- A list of dictionaries that represents login logs
- A function called `block_ip()` that simulates firewall blocking
- A function called `analyze_logs()` that analyzes the logs and finds malicious IP addresses
- A dictionary used to count failed login attempts
- A list used to store banned IP addresses

Finally, the program prints the list of banned IP addresses.

[Running] python -u "c:\Users\user\Desktop\Python Homeworks\fail2ban.py"
Blocking 192.168.1.15 on Firewall 1...
Blocking 192.168.1.15 on Firewall 2...
Blocking 192.168.1.15 on Firewall 3...
Blocking 203.0.113.8 on Firewall 1...
Blocking 203.0.113.8 on Firewall 2...
Blocking 203.0.113.8 on Firewall 3...

Banned IP addresses:
['192.168.1.15', '203.0.113.8'
