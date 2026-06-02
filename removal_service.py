import os
import time

REQUEST_FILE = "request.txt"
RESPONSE_FILE = "response.txt"

print("Removal Microservice is running. Waiting for requests")

while True:
    if os.path.exists(REQUEST_FILE):
        print("\nRequest received! Processing")
        try:
            with open(REQUEST_FILE, "r") as f:
                lines = f.readlines()

            if len(lines) > 0:
                index_to_remove = int(lines[0].strip())
                
                items = lines[1:]

                if 0 <= index_to_remove < len(items):
                    removed_item = items.pop(index_to_remove)
                    print(f"Removed item: {removed_item.strip()}")

                with open(RESPONSE_FILE, "w") as f:
                    for item in items:
                        f.write(item)

            os.remove(REQUEST_FILE)
            print("Response created.")

        except Exception as e:
            print(f"Error processing file: {e}")
            
    time.sleep(1)