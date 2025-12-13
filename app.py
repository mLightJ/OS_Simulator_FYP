# OS_Simulator_FYP/app.py

from flask import Flask, render_template, request, jsonify
from simulator_engine import SimulationEngine
from process_data import Process
from algorithms import * # Import all algorithms

app = Flask(__name__)

@app.route('/')
def index():
    """ Renders the welcome dashboard page (Page 1). """
    return render_template('index.html')

@app.route('/cpu-simulator')
def cpu_simulator_page():
    """ Renders the CPU Simulator page (Page 2). """
    return render_template('cpu_simulator.html')

@app.route('/run-cpu-simulation', methods=['POST'])
def run_cpu_simulation():
    """ This endpoint receives input data via a POST request, runs the simulation, and returns results. """
    data = request.get_json()
    processes_data = data['processes']
    algorithm_name = data['algorithm']
    quantum = data.get('quantum', 2) 

    processes_input = [Process(p['id'], p['arrival'], p['burst'], p['priority']) for p in processes_data]
    
    algorithm_func = globals().get(algorithm_name + '_scheduler')

    if algorithm_func:
        engine = SimulationEngine(processes_input, quantum)
        # We need to refine run_simulation in next steps for RR quantum check
        engine.run_simulation(algorithm_func) 
        
        # Format results for the UI
        results = {
            'avg_wait': f"{sum(p.waiting_time for p in engine.completed_processes) / len(engine.processes):.2f}",
            'avg_turnaround': f"{sum(p.turnaround_time for p in engine.completed_processes) / len(engine.processes):.2f}",
            # We need to add gantt data formatting function in next step
            # 'gantt_data_formatted': engine.get_formatted_gantt_data(), 
            'metrics': [{'id': p.p_id, 'wait': p.waiting_time, 'turnaround': p.turnaround_time} for p in engine.completed_processes]
        }
        return jsonify(results)
    else:
        return jsonify({'error': 'Algorithm not found'}), 400


if __name__ == '__main__':
    app.run(debug=True)
