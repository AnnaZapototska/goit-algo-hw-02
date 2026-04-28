import queue
import time
import random

# create a queue to hold requests
q = queue.Queue()
request_id = 1


def generate_request():
    global request_id
    request = f"Request_{request_id}"
    q.put(request)
    print(f" Added: {request}")
    request_id += 1


def process_request():
    if not q.empty():
        request = q.get()
        print(f" Processing (removing): {request}")
        time.sleep(random.uniform(0.5, 1.5))
    else:
        print("Queue is empty")

try:
    while True:
        generate_request()
        process_request()
        time.sleep(1)

except KeyboardInterrupt:
    print("\n Stopping the request generator and processor.") # Handle Ctrl+C to stop the program gracefully


