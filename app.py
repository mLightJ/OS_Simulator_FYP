# OS_Simulator_FYP/app.py

from flask import Flask, render_template, request, jsonify
from simulator_engine import SimulationEngine
from process_data import Process
from algorithms import fcfs_scheduler, sjf_scheduler, srtf_scheduler, priority_scheduler, rr_scheduler

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/cpu-simulator')
def cpu_simulator_page():
    return render_template('cpu_simulator.html')

@app.route('/run-cpu-simulation', methods=['POST'])
def run_cpu_simulation():
    data = request.get_json()

    # Extract algorithm and quantum
    algorithm_name = data.get("algorithm")
    quantum = data.get("quantum", 2)

    # Convert frontend JSON → Process objects
    processes_input = [
        Process(
            p['id'],           # Match JS key 'id'
            p['arrival'],      # Match JS key 'arrival'
            p['burst'],        # Match JS key 'burst'
            p.get('priority', 0)
        )
        for p in data.get("processes", [])
    ]

    # Algorithm map
    algorithm_map = {
        "fcfs": fcfs_scheduler,
        "sjf": sjf_scheduler,
        "srtf": srtf_scheduler,
        "priority": priority_scheduler,
        "rr": rr_scheduler
    }

    algorithm_func = algorithm_map.get(algorithm_name)
    if not algorithm_func:
        return jsonify({'error': 'Algorithm not found'}), 400

    # Run simulation
    engine = SimulationEngine(processes_input, quantum)
    engine.run_simulation(algorithm_func)

    # Format results for frontend
    results = {
        'avg_wait': f"{sum(p.waiting_time for p in engine.completed_processes) / len(engine.processes):.2f}",
        'avg_turnaround': f"{sum(p.turnaround_time for p in engine.completed_processes) / len(engine.processes):.2f}",
        'gantt_data_formatted': engine.get_formatted_gantt_data(),
        'metrics': [
            {'id': p.p_id, 'wait': p.waiting_time, 'turnaround': p.turnaround_time}
            for p in engine.completed_processes
        ]
    }

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)
