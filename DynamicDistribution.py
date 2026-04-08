import threading
import queue
import time
import random

class Task:
    def __init__(self, task_id, duration, priority):
        self.task_id = task_id
        self.duration = duration
        self.priority = priority

    def __lt__(self, other):
        return self.priority < other.priority

task_queue = queue.PriorityQueue()

num_tasks = 15

print("\n=== GENERATING TASKS ===")

for i in range(num_tasks):
    duration = random.randint(1,5)
    priority = random.randint(1,3)
    task = Task(i+1, duration, priority)

    task_queue.put(task)

    print(f"Task {i+1} | Duration:{duration}s | Priority:{priority}")

def worker(worker_id):

    while True:
        try:
            task = task_queue.get(timeout=2)
        except queue.Empty:
            print(f"Worker {worker_id} idle - no more tasks")
            break

        print(f"Worker {worker_id} START Task {task.task_id} | Priority {task.priority}")

        start = time.time()

        time.sleep(task.duration)

        finish = time.time()

        exec_time = round(finish - start,2)

        print(f"Worker {worker_id} FINISH Task {task.task_id} | Execution {exec_time}s")

        task_queue.task_done()

workers = []
max_workers = 5
initial_workers = 3

def start_worker(worker_id):
    t = threading.Thread(target=worker, args=(worker_id,))
    t.start()
    workers.append(t)


print("\n=== STARTING WORKERS ===")

start_time = time.time()

for i in range(initial_workers):
    start_worker(i+1)

while not task_queue.empty():

    queue_size = task_queue.qsize()

    print(f"\n[MONITOR] Remaining tasks:", queue_size)

    if queue_size > 6 and len(workers) < max_workers:

        new_worker_id = len(workers) + 1
        print(f"[SCALING] Adding Worker {new_worker_id}")

        start_worker(new_worker_id)

    time.sleep(2)

for w in workers:
    w.join()

end_time = time.time()

print("\n=== ALL TASKS COMPLETED ===")

total_time = round(end_time - start_time,2)

print("Expected Optimal Execution Time:", total_time, "seconds")