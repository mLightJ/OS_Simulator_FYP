// static/cpu_logic.js

// Function triggered when the "Run Simulation" button is clicked
function runSimulation() {
    // 1. Collect Input Data from the UI (using our placeholder for now)
    const processes = [
        // Hardcoded example data that matches our Python test data
        { id: 'P1', arrival: 0, burst: 5, priority: 0 },
        { id: 'P2', arrival: 1, burst: 3, priority: 0 },
        { id: 'P3', arrival: 2, burst: 4, priority: 0 },
        { id: 'P4', arrival: 3, burst: 2, priority: 0 }
    ];
    const algorithmSelect = document.getElementById('algorithm-select');
    const selectedAlgorithm = algorithmSelect.value;
    // We can add logic here later to get the quantum from a UI input field

    const postData = {
        processes: processes,
        algorithm: selectedAlgorithm,
        quantum: 2 // Hardcoded for now
    };

    // 2. Send Data to the Flask Backend via a POST request
    fetch('/run-cpu-simulation', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(postData),
    })
    .then(response => response.json())
    .then(data => {
        // 3. Handle the response data and update the UI
        if (data.error) {
            alert("Error running simulation: " + data.error);
            return;
        }
        
        document.getElementById('avg-wait').textContent = data.avg_wait;
        document.getElementById('results-area').style.display = 'block';

        // 4. Visualize the Gantt Chart using Chart.js
        renderGanttChart(data.gantt_data_formatted);
    })
    .catch((error) => {
        console.error('Error:', error);
        alert("An error occurred while communicating with the server.");
    });
}


// Function to draw the Gantt chart using Chart.js
let ganttChartInstance = null; // Store chart instance to destroy/recreate

function renderGanttChart(ganttData) {
    const ctx = document.getElementById('ganttChart').getContext('2d');

    // Destroy previous chart instance if it exists
    if (ganttChartInstance) {
        ganttChartInstance.destroy();
    }

    // Chart.js requires data in a specific format for this chart type
    // We need labels (Process IDs) and data points (start/end times)
    const processLabels = [...new Set(ganttData.map(item => item.process))];
    
    // We use the 'scatter' or 'bar' type in a specific way to mimic a timeline
    const chartData = {
        labels: processLabels,
        datasets: [{
            label: 'Process Timeline',
            data: ganttData.map(item => ({
                x: [item.start, item.end],
                y: item.process // Map process ID to the Y-axis label
            })),
            backgroundColor: 'rgba(54, 162, 235, 0.6)',
            borderColor: 'rgba(54, 162, 235, 1)',
            borderWidth: 1,
            barPercentage: 0.8,
            categoryPercentage: 0.8
        }]
    };

    ganttChartInstance = new Chart(ctx, {
        type: 'bar', // We use horizontal bars to show duration
        data: chartData,
        options: {
            indexAxis: 'y', // Makes the bars horizontal
            scales: {
                x: {
                    min: 0,
                    title: {
                        display: true,
                        text: 'Time (ms)'
                    },
                    stacked: true // Crucial for gantt appearance
                },
                y: {
                    title: {
                        display: true,
                        text: 'Process ID'
                    },
                    stacked: true
                }
            },
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            const item = context.raw;
                            return `Time: ${item.x[0]}ms to ${item.x[1]}ms`;
                        }
                    }
                }
            }
        }
    });
}
