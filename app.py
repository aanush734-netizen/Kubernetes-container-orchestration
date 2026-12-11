
import time
import socket

while True:
    print("Hello! Welcome to my Kubernetes project.")
    print("Application is running inside a Kubernetes Pod.")
    print("Container hostname:", socket.gethostname())
    print("-----------------------------")
    time.sleep(10)

