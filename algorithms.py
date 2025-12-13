# OS_Simulator_FYP/algorithms.py

def fcfs_scheduler(ready_queue, currently_running_process, current_time, quantum=None):
    """
    FCFS Logic (Non-preemptive): 
    If CPU is busy, keep running the current process. 
    If CPU is free, take the first process from the ready queue.
    """
    if currently_running_process is not None:
        # Keep running until completion
        return currently_running_process
    else:
        # CPU is free. Check the queue.
        if ready_queue:
            # FCFS: the list order already respects arrival time order
            return ready_queue.pop(0) 
        else:
            # Nothing in the queue, CPU will be idle this cycle
            return None


# Add the Non-Preemptive SJF Scheduler:
def sjf_scheduler(ready_queue, currently_running_process, current_time, quantum=None):
    """
    SJF (Non-Preemptive) Logic: 
    If CPU is busy, keep running. 
    If CPU is free, select the job with the shortest remaining burst time.
    """
    if currently_running_process is not None:
        # Non-preemptive: the current job must finish
        return currently_running_process
    else:
        if ready_queue:
            # Sort the ready queue by remaining burst time (ascending)
            ready_queue.sort(key=lambda process: process.remaining_burst)
            # Take the shortest job (which is now the first element)
            return ready_queue.pop(0)
        else:
            return None

# Add the Pre-emptive SJF (SRTF) Scheduler:
def srtf_scheduler(ready_queue, currently_running_process, current_time, quantum=None):
    """
    SRTF (Pre-emptive SJF) Logic: 
    At every time step, compare all ready processes (including running)
    and select the one with the absolute shortest remaining burst time.
    """
    # 1. Combine currently running process with the ready queue for comparison
    all_available = []
    if currently_running_process is not None:
        all_available.append(currently_running_process)
    all_available.extend(ready_queue)
    
    if not all_available:
        return None # CPU idle

    # 2. Sort all available processes by shortest remaining time
    # This automatically picks the best one, pre-empting the old one if needed
    all_available.sort(key=lambda process: process.remaining_burst)
    
    # The new process to run is the shortest one in the list
    shortest_process = all_available[0]

    # 3. If the shortest process isn't already running, manage queues
    if shortest_process != currently_running_process:
        if currently_running_process is not None and currently_running_process not in ready_queue:
            ready_queue.append(currently_running_process)
        
        if shortest_process in ready_queue:
            ready_queue.remove(shortest_process)
            
    return shortest_process


# Add the Priority Scheduler (Pre-emptive by default, with aging)
def priority_scheduler(ready_queue, currently_running_process, current_time, quantum=None, use_aging=True):
    """
    Priority Scheduling Logic (Pre-emptive by default, with aging).
    Higher 'priority' value usually means higher importance.
    """
    if not ready_queue and currently_running_process is None:
        return None

    # Implement aging: increase priority of processes that have been waiting a long time
    if use_aging:
        # A simple aging rule: increase priority by 1 every 10 time units waiting
        for p in ready_queue:
            if (current_time - p.arrival_time) > 10 and p.priority < 100: # Max priority 100
                 p.priority += 1

    all_available = []
    if currently_running_process is not None:
        all_available.append(currently_running_process)
    all_available.extend(ready_queue)
    
    # Sort by priority (higher value first, hence `reverse=True`)
    all_available.sort(key=lambda process: process.priority, reverse=True)
    
    highest_priority_process = all_available[0]

    # Pre-emptive: always run the highest priority one found
    if highest_priority_process != currently_running_process:
        # If we switch, manage the queues similar to SRTF logic
        if currently_running_process is not None and currently_running_process not in ready_queue:
            ready_queue.append(currently_running_process)
        if highest_priority_process in ready_queue:
            ready_queue.remove(highest_priority_process)
    
    return highest_priority_process


# Add the Round Robin Scheduler
def rr_scheduler(ready_queue, currently_running_process, current_time, quantum):
    """
    Round Robin Logic (Queue Management): 
    The engine handles pre-emption via quantum checks. This function only 
    manages the queue ordering when a new process is needed.
    """
    # RR is essentially FCFS queue management logic when the CPU is free.
    # The engine loop guarantees that if a quantum expires, currently_running_process is set to None.
    if currently_running_process is not None:
        return currently_running_process
    else:
        if ready_queue:
            return ready_queue.pop(0) 
        else:
            return None