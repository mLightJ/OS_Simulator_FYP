# OS_Simulator_FYP/simulator_engine.py

from process_data import Process

class SimulationEngine:
    # We will use quantum=2 as a default value, though FCFS ignores it
    def __init__(self, processes, quantum=2): 
        self.processes = processes
        self.ready_queue = [] 
        self.current_time = 0
        self.completed_processes = []
        self.cpu_running_process = None
        self.gantt_chart_data = [] # To store (time, process_id) tuples
        self.quantum = quantum
        self.current_slice_runtime = 0 # Required for Round Robin later

    def run_simulation(self, scheduling_algorithm_func):
        """ The main simulation loop, accepting a specific scheduling function. """
        print(f"--- Starting Simulation with {scheduling_algorithm_func.__name__} ---")
        
        while len(self.completed_processes) < len(self.processes):
            
            self._check_arrivals()

            # Pass the quantum to the algorithm function (even if it ignores it for now)
            self.cpu_running_process = scheduling_algorithm_func(
                self.ready_queue, 
                self.cpu_running_process, 
                self.current_time,
                self.quantum # Pass the quantum
            )

            if self.cpu_running_process:
                # Simulate 1 time unit of work
                self.cpu_running_process.remaining_burst -= 1
                self.gantt_chart_data.append((self.current_time, self.cpu_running_process.p_id))
                
                # Check for completion
                if self.cpu_running_process.remaining_burst == 0:
                    self._complete_process(self.cpu_running_process)
                    self.cpu_running_process = None 
                    self.current_slice_runtime = 0
                else:
                   # If not finished, we handle RR preemption later in Phase 2
                   pass
            else:
                # CPU is idle
                 self.gantt_chart_data.append((self.current_time, 'Idle'))
                 self.current_slice_runtime = 0 # Reset slice counter if CPU is idle


            # Advance the virtual clock
            self.current_time += 1
        
        self._calculate_final_metrics()


    def _check_arrivals(self):
        """ Move processes that have arrived into the ready queue. """
        for p in self.processes:
            if p.arrival_time == self.current_time and not p.is_completed and p not in self.ready_queue:
                self.ready_queue.append(p)


    def _complete_process(self, process):
        """ Finalize metrics for a finished process. """
        process.completion_time = self.current_time
        process.turnaround_time = process.completion_time - process.arrival_time
        process.waiting_time = process.turnaround_time - process.burst_time
        process.is_completed = True
        self.completed_processes.append(process)
        if process in self.ready_queue:
            self.ready_queue.remove(process)


    def _calculate_final_metrics(self):
        """ Calculate and print final averages. """
        total_wait = sum(p.waiting_time for p in self.completed_processes)
        total_turnaround = sum(p.turnaround_time for p in self.completed_processes)
        avg_wait = total_wait / len(self.processes)
        avg_turnaround = total_turnaround / len(self.processes)

        print("\n--- Simulation Results ---")
        print(f"Average Waiting Time: {avg_wait:.2f}")
        print(f"Average Turnaround Time: {avg_turnaround:.2f}")

