'''
we have three servers and their CPU utilization. We want to:
1. Store server details.
2. Check CPU usage.
3. Categorize server status.
4. Display alerts.
5. Save the result in a file.
'''

# a = [10,,20,30,]

servers = [
{"name": "Server1", "cpu": 45},
{"name": "Server2", "cpu": 75},
{"name": "Server3", "cpu": 95}
]

def check_cpu(cpu):

    if cpu >= 90:
        return "Critical"
    elif cpu >= 70:
        return "Warning"
    else:
        return "Normal"


with open("server_report.txt", "w") as file:

    for server in servers:

        name = server["name"]
        cpu = server["cpu"]

        status = check_cpu(cpu)

        result = f"{name} CPU Usage: {cpu}% - Status: {status}\n"
        file.write(result)
