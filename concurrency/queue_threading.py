"""
queue_threading.py

Demonstrates how to use a thread-safe queue (`queue.Queue`) with multiple threads.
One or more producer threads add tasks to the queue, and multiple consumer threads
process those tasks concurrently.

This pattern is useful for coordinating work between threads without race conditions.
"""

import threading
import queue
import time
import random

# Shared queue for communication between producer and consumers
task_queue = queue.Queue()

def producer(q: queue.Queue, num_tasks: int):
    """
    Adds tasks to the queue.

    Args:
        q (queue.Queue): The task queue.
        num_tasks (int): Number of tasks to add.
    """
    for i in range(num_tasks):
        task = f"Task-{i + 1}"
        print(f"[Producer] Added {task}")
        q.put(task)
        time.sleep(random.uniform(0.1, 0.3))  # Simulate delay
    q.put(None)  # Sentinel to signal the end


def consumer(q: queue.Queue, worker_id: int):
    """
    Processes tasks from the queue.

    Args:
        q (queue.Queue): The task queue.
        worker_id (int): ID of the worker (for logging).
    """
    while True:
        task = q.get()
        if task is None:
            q.put(None)  # Pass sentinel to other consumers
            print(f"[Consumer-{worker_id}] Received shutdown signal.")
            break
        print(f"[Consumer-{worker_id}] Processing {task}")
        time.sleep(random.uniform(0.3, 0.6))  # Simulate work
        q.task_done()


def main():
    """
    Starts producer and consumer threads and waits for completion.
    """
    num_tasks = 10
    num_consumers = 3

    # Start consumer threads
    consumers = []
    for i in range(num_consumers):
        t = threading.Thread(target=consumer, args=(task_queue, i + 1))
        t.start()
        consumers.append(t)

    # Start producer thread
    prod_thread = threading.Thread(target=producer, args=(task_queue, num_tasks))
    prod_thread.start()

    # Wait for the producer to finish
    prod_thread.join()

    # Wait for all tasks to be marked done
    task_queue.join()

    # Wait for all consumers to finish
    for t in consumers:
        t.join()

    print("\nAll tasks processed.")


if __name__ == "__main__":
    main()
