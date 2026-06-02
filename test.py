import os
import time

REQUEST_FILE = "request.txt"
RESPONSE_FILE = "response.txt"

print("Starting test program")

request_data = "1\nSocks,5.99\nJacket,45.00\nHat,15.50\n"

print("Creating request to remove index 1 (Jacket)")

with open(REQUEST_FILE, "w") as f:
    f.write(request_data)

print("Waiting for microservice to respond")

while not os.path.exists(RESPONSE_FILE):
    time.sleep(1)

with open(RESPONSE_FILE, "r") as f:
    updated_items = f.readlines()

print("\nNEW LIST RECEIVED")
for item in updated_items:
    print(item.strip())

os.remove(RESPONSE_FILE)
print("\nTest complete!")