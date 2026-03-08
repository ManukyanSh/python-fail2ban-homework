# -----------------------------------------
# Sample login data (List of Dictionaries)
# Each dictionary represents one login attempt
# -----------------------------------------

login_logs = [
    {"ip": "192.168.1.15", "user": "admin", "status": "failed"},
    {"ip": "10.0.0.45", "user": "root", "status": "success"},
    {"ip": "192.168.1.15", "user": "root", "status": "failed"},
    {"ip": "172.16.0.5", "user": "ubuntu", "status": "success"},
    {"ip": "192.168.1.15", "user": "admin", "status": "failed"},
    {"ip": "10.0.0.45", "user": "admin", "status": "failed"},
    {"ip": "203.0.113.8", "user": "root", "status": "failed"},
    {"ip": "203.0.113.8", "user": "root", "status": "failed"},
    {"ip": "203.0.113.8", "user": "admin", "status": "failed"},
    {"ip": "10.0.0.45", "user": "root", "status": "success"}
]


# -------------------------------------------------
# Function that simulates blocking an IP on firewalls
# -------------------------------------------------
def block_ip(ip_address):

    # create a counter variable for the firewall number
    firewall_number = 1

    # while loop will run while firewall_number is less than or equal to 3
    # this simulates blocking the IP on 3 different firewalls
    while firewall_number <= 3:

        # print message showing that the IP is being blocked
        print(f"Blocking {ip_address} on Firewall {firewall_number}...")

        # increase firewall_number by 1 after each iteration
        firewall_number += 1


# -------------------------------------------------
# Function that analyzes login logs
# -------------------------------------------------
def analyze_logs(logs):

    # empty dictionary to store failed login counts per IP
    failed_counts = {}

    # loop through each login attempt in the logs list
    for log in logs:

        # extract IP address from dictionary
        ip = log["ip"]

        # extract login status (success or failed)
        status = log["status"]

        # check if login attempt failed
        if status == "failed":

            # check if IP already exists in dictionary
            if ip in failed_counts:

                # if IP already exists increase the count by 1
                failed_counts[ip] += 1

            else:

                # if IP appears first time set count to 1
                failed_counts[ip] = 1

    # create empty list to store banned IP addresses
    banned_ips = []

    # loop through dictionary using items() to get both ip and count
    for ip, count in failed_counts.items():

        # check if failed attempts are 3 or more
        if count >= 3:

            # add the IP to banned list
            banned_ips.append(ip)

            # call function that blocks the IP
            block_ip(ip)

    # return banned IP list
    return banned_ips


# -------------------------------------------------
# Run the main function
# -------------------------------------------------

# call analyze_logs function and store result
banned = analyze_logs(login_logs)

# print the banned IP addresses
print("\nBanned IP addresses:")
print(banned)