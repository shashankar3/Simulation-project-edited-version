import simpy
import random


RANDOM_SEED = 42
SIM_TIME = 100

# probabilities / parameters
BREAKDOWN_PROB = 0.1        # chance of breakdown per time step
REPAIR_TIME_MIN = 3
REPAIR_TIME_MAX = 6



# MACHINE PROCESS
def machine_process(env, queue, stats):
    while True:
        # IDLE state
        if len(queue.items) == 0:
            yield env.timeout(1)
            continue

        # take next job
        job = yield queue.get()

        print(f"Time {int(env.now)}: Machine STARTS {job['name']} (Queue: {len(queue.items)})")

        start_time = env.now
        remaining_time = job["processing_time"]

        # PROCESSING state (step-by-step)
        while remaining_time > 0:
            yield env.timeout(1)
            remaining_time -= 1

            # possible breakdown event
            if random.random() < BREAKDOWN_PROB:
                print(f"Time {int(env.now)}: MACHINE BREAKDOWN")

                repair_time = random.randint(REPAIR_TIME_MIN, REPAIR_TIME_MAX)
                print(f"Time {int(env.now)}: REPAIR STARTS (duration {repair_time})")

                # BROKEN state
                yield env.timeout(repair_time)

                print(f"Time {int(env.now)}: MACHINE REPAIRED & RESUMING JOB")

        finish_time = env.now

        print(f"Time {int(env.now)}: Machine FINISHES {job['name']}")

        # stats
        stats["busy_time"] += (finish_time - start_time)

        stats["jobs"].append({
            "name": job["name"],
            "arrival": job["arrival"],
            "start": start_time,
            "finish": finish_time,
            "waiting_time": start_time - job["arrival"]
        })



# JOB GENERATOR
def job_generator(env, queue):
    job_id = 0

    while True:
        interarrival_time = random.randint(1, 5)
        yield env.timeout(interarrival_time)

        job_id += 1

        job = {
            "name": f"Job {job_id}",
            "arrival": env.now,
            "processing_time": random.randint(2, 6)
        }

        print(f"Time {int(env.now)}: {job['name']} ARRIVES (Queue before: {len(queue.items)})")

        yield queue.put(job)

        print(f"Time {int(env.now)}: {job['name']} ENTERS queue (Queue now: {len(queue.items)})")



# RUN SIMULATION
def run_simulation():
    random.seed(RANDOM_SEED)

    env = simpy.Environment()
    queue = simpy.Store(env)

    stats = {
        "busy_time": 0,
        "jobs": []
    }

    # start processes
    env.process(machine_process(env, queue, stats))
    env.process(job_generator(env, queue))

    # start simulation
    env.run(until=SIM_TIME)

    
    # RESULTS
    print("\n--- RESULTS ---")

    utilization = stats["busy_time"] / SIM_TIME
    print(f"Machine utilization: {utilization:.2f}")

    if len(stats["jobs"]) > 0:
        avg_wait = sum(j["waiting_time"] for j in stats["jobs"]) / len(stats["jobs"])
        print(f"Average waiting time: {avg_wait:.2f}")
    else:
        print("Average waiting time: N/A")

    print(f"Total jobs processed: {len(stats['jobs'])}")




if __name__ == "__main__":
    run_simulation()