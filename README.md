# Removal Microservice

## Description
This microservice removes a specific item from a list of items using text-file communication

## How to Request Data
To request a removal, the program must generate a text file named `request.txt`.

**Format:**
* Line 1: An integer representing the 0-based index of the item to remove.
* Lines 2+: The current list of items, with each item on a new line.

**Example `request.txt`:**
```text
1
Task A,Complete
Task B,Incomplete
Task C,Incomplete