server  ={
    "name": "my-ec2-server",
    "ip": "192.168.2.1",
    "port": 22,
    "status": "running"
}

print(server["name"])
print(server["ip"])
print(server["status"])

server["status"] = "stopped"
print(server["status"])

server["os"] = "Linux"

print(server)