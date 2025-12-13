# OS_Simulator_FYP/process_data.py

class Process:
    def __init__(self, p_id, arrival_time, burst_time, priority=0):
        self.p_id = p_id             # Process ID (e.g., 'P1', 'P2')
        self.arrival_time = arrival_time # When the process enters the ready queue
        self.burst_time = burst_time     # Total CPU time needed to complete
        self.priority = priority     # For Priority scheduling
        
        # Metrics to track during simulation:
        self.completion_time = -1    # When the process finishes
        self.waiting_time = 0        # Total time spent waiting in the ready queue
        self.turnaround_time = 0     # Time from arrival until completion
        self.remaining_burst = burst_time # How much CPU time is still needed
        self.is_completed = False    # Flag to check status

    def __repr__(self):
        return f"Process(ID:{self.p_id}, Arrival:{self.arrival_time}, Burst:{self.burst_time}, Rem:{self.remaining_burst}, Done:{self.is_completed})"

