// static/cpu_logic.js  (FULL MERGED VERSION)

// -------------------------------------------------------------
// Toggle between standard algorithm dropdown and custom code box
// -------------------------------------------------------------
function toggleAlgorithmSelection() {
    const useCustom = document.getElementById('use-custom-code').checked;
    document.getElementById('algorithm-select').style.display = useCustom ? 'none' : 'inline';
    document.getElementById('custom-code-area').style.display = useCustom ? 'block' : 'none';
}



// -------------------------------------------------------------
// Run CPU simulation (supports default + custom scheduling code)
// -------------------------------------------------------------
function runSimulation() {

    // Hardcoded processes for now
    const processes = [
        { id: 'P1', arrival: 0, burst: 5, priority: 0 },
        { id: 'P2', arrival: 1, burst: 3, priority: 0 },
        { id: 'P3', arrival: 2, burst: 4, priority: 0 },
        { id: 'P4', arrival: 3, burst: 2, priority: 0 }
    ];

    const useCustom = document.getElementById('use-custom-code').checked;

    let postData = {
        processes: processes,
        quantum: 2
    };

    if (useCustom) {
        // Using custom CPU scheduling code written by user
        postData.algorithm = "custom_cpu_scheduler";
        postData.custom_code = document.getElementById("custom-code-input").value;
    } else {
        // Using predefined scheduling algorithm
        const algorithmSelect = document.getElementById('algorithm-select');
        postData.algorithm = algorithmSelect.value;
    }

    // Send to backend
    fetch('/run-cpu-simulation', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(postData),
    })
    .then(response => response.json())
    .then(data => {
    if (data.error) {
        const errorElem = document.getElementById('simulation-error');
        if (errorElem) errorElem.textContent = data.error;
        return;
    }

    // Clear previous error
    const errorElem = document.getElementById('simulation-error');
    if (errorElem) errorElem.textContent = '';

    // Display metrics
    const avgWaitElem = document.getElementById('avg-wait');
    const avgTurnElem = document.getElementById('avg-turnaround');
    const resultsArea = document.getElementById('results-area');

    if (avgWaitElem) avgWaitElem.textContent = data.avg_wait;
    if (avgTurnElem) avgTurnElem.textContent = data.avg_turnaround;
    if (resultsArea) resultsArea.style.display = 'block';

    // Render Gantt chart
    renderGanttChart(data.gantt_data_formatted);
})

    .catch((error) => {
        console.error('Error:', error);
        alert("An error occurred while communicating with the server.");
    });
}



// -------------------------------------------------------------
// Draw the Gantt Chart with Chart.js
// -------------------------------------------------------------
function renderGanttChart(ganttData) {

    const data = ganttData.map(item => ({
        x: [item.start, item.end],   // floating bar
        y: item.process              // process ID
    }));

    // Debug output
    console.log("ChartJS dataset:", data);

    // Destroy existing chart before recreating
    let existing = Chart.getChart("ganttChart");
    if (existing) existing.destroy();

    const ctx = document.getElementById('ganttChart').getContext('2d');

    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: [...new Set(data.map(d => d.y))],
            datasets: [{
                label: "CPU Scheduling Gantt Chart",
                data: data,
                backgroundColor: 'rgba(54,162,235,0.6)',
                borderColor: 'rgba(54,162,235,1)',
                borderWidth: 1,
                categoryPercentage: 0.8,
                barPercentage: 0.9
            }]
        },
        options: {
            indexAxis: 'y',
            scales: {
                x: {
                    min: 0,
                    title: { display: true, text: "Time (ms)" },
                    stacked: true
                },
                y: {
                    title: { display: true, text: "Process ID" },
                    stacked: true
                }
            },
            plugins: {
                legend: { display: false },
                title: {
                    display: true,
                    text: "CPU Scheduling Gantt Chart"
                }
            }
        }
    });
}
