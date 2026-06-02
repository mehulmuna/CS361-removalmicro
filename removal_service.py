import os
import time

REQUEST_FILE = "request.txt"
RESPONSE_FILE = "response.txt"
POLLING_INTERVAL_SECONDS = 1

def parse_and_remove_item(lines):
    if not lines:
        return None, []
    try:
        index_to_remove = int(lines[0].strip())
        items = lines[1:]
        if 0 <= index_to_remove < len(items):
            removed_item = items.pop(index_to_remove)
            print(f"Removed item: {removed_item.strip()}")
            return removed_item, items
        else:
            print(f"Validation Error: Index {index_to_remove} out of bounds.")
            return None, items
    except (ValueError, IndexError) as error:
        print(f"Parsing Exception: Malformed file data. Details: {error}")
        return None, lines[1:]

def process_transaction():
    print("\nRequest received! Processing")
    try:
        with open(REQUEST_FILE, "r") as f:
            lines = f.readlines()
        
        _, updated_items = parse_and_remove_item(lines)
        
        with open(RESPONSE_FILE, "w") as f:
            for item in updated_items:
                f.write(item)
                
        os.remove(REQUEST_FILE)
        print("Response created.")
    except Exception as e:
        print(f"Error processing file: {e}")

def main():
    print("Removal Microservice is running. Waiting for requests")
    while True:
        if os.path.exists(REQUEST_FILE):
            process_transaction()
        time.sleep(POLLING_INTERVAL_SECONDS)

if __name__ == "__main__":
    main()
