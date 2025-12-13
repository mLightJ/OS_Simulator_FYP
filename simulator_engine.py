# OS_Simulator_FYP/simulator_engine.py

from process_data import Process

class SimulationEngine:
    def __init__(self, processes, quantum=2):
        self.processes = processes
        self.ready_queue = []
        self.current_time = 0
        self.completed_processes = []
        self.cpu_running_process = None
        self.gantt_chart_data = []  # (time, process_id)
        self.quantum = quantum
        self.current_slice_runtime = 0

    def run_simulation(self, scheduling_algorithm_func):
        print(f"--- Starting Simulation with {scheduling_algorithm_func.__name__} ---")

        while len(self.completed_processes) < len(self.processes):
            self._check_arrivals()

            self.cpu_running_process = scheduling_algorithm_func(
                self.ready_queue,
                self.cpu_running_process,
                self.current_time,
                self.quantum
            )

            if self.cpu_running_process:
                self.cpu_running_process.remaining_burst -= 1
                self.gantt_chart_data.append((self.current_time, self.cpu_running_process.p_id))

                if self.cpu_running_process.remaining_burst == 0:
                    self._complete_process(self.cpu_running_process)
                    self.cpu_running_process = None
                    self.current_slice_runtime = 0
            else:
                self.gantt_chart_data.append((self.current_time, 'Idle'))
                self.current_slice_runtime = 0

            self.current_time += 1

        self._calculate_final_metrics()

    def get_formatted_gantt_data(self):
        formatted_data = []
        if not self.gantt_chart_data:
            return formatted_data

        current_process, _ = self.gantt_chart_data[0]
        start_time = 0

        for i in range(1, len(self.gantt_chart_data)):
            next_process, _ = self.gantt_chart_data[i]

            if next_process != current_process:
                end_time = i
                # Ensure start_time and end_time are integers
                formatted_data.append({
                    'process': str(current_process),
                    'start': int(start_time),
                    'end': int(end_time),
                    'duration': int(end_time - start_time)
                })
                current_process = next_process
                start_time = i

        # Last block
        end_time = len(self.gantt_chart_data)
        formatted_data.append({
            'process': str(current_process),
            'start': int(start_time),
            'end': int(end_time),
            'duration': int(end_time - start_time)
        })
        return formatted_data


    def _check_arrivals(self):
        for p in self.processes:
            if p.arrival_time == self.current_time and not p.is_completed and p not in self.ready_queue:
                self.ready_queue.append(p)

    def _complete_process(self, process):
        process.completion_time = self.current_time
        process.turnaround_time = process.completion_time - process.arrival_time
        process.waiting_time = process.turnaround_time - process.burst_time
        process.is_completed = True
        self.completed_processes.append(process)
        if process in self.ready_queue:
            self.ready_queue.remove(process)

    def _calculate_final_metrics(self):
        total_wait = sum(p.waiting_time for p in self.completed_processes)
        total_turnaround = sum(p.turnaround_time for p in self.completed_processes)
        avg_wait = total_wait / len(self.processes)
        avg_turnaround = total_turnaround / len(self.processes)
        print("\n--- Simulation Results ---")
        print(f"Average Waiting Time: {avg_wait:.2f}")
        print(f"Average Turnaround Time: {avg_turnaround:.2f}")
