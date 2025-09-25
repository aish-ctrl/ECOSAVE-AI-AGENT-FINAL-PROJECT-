const form = document.getElementById('usage-form');
const adviceBox = document.getElementById('advice-box');
const carbonBox = document.getElementById('carbon-footprint');
const ctx = document.getElementById('usageChart').getContext('2d');

let usageChart = new Chart(ctx, {
  type: 'line',
  data: {
    labels: [],
    datasets: [
      { label: 'Electricity', data: [], borderColor: 'blue', fill: false },
      { label: 'Water', data: [], borderColor: 'green', fill: false },
      { label: 'Gas', data: [], borderColor: 'orange', fill: false }
    ]
  },
  options: { responsive: true, scales: { y: { beginAtZero: true } } }
});

form.addEventListener('submit', async (e) => {
  e.preventDefault();

  const electricity = parseFloat(document.getElementById('electricity').value);
  const water = parseFloat(document.getElementById('water').value);
  const gas = parseFloat(document.getElementById('gas').value);
  const transport = document.getElementById('transport').value;
  const user_id = "user123";

  // Send to backend
  try {
    await fetch('http://127.0.0.1:8000/add_usage', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_id, electricity, water, gas, transport })
    });

    const adviceRes = await fetch('http://127.0.0.1:8000/get_advice', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ user_id, electricity, water, gas, transport })
    });

    const adviceData = await adviceRes.json();
    adviceBox.innerText = adviceData.advice;

    const co2 = (electricity*0.92 + water*0.0003 + gas*2.3).toFixed(2);
    carbonBox.innerText = `${co2} kg CO₂ emitted today`;

    // Update chart
    usageChart.data.labels.push(new Date().toLocaleDateString());
    usageChart.data.datasets[0].data.push(electricity);
    usageChart.data.datasets[1].data.push(water);
    usageChart.data.datasets[2].data.push(gas);
    usageChart.update();

    // Show pages
    showPage('advice');
  } catch (err) {
    console.error(err);
    alert("Error connecting to backend. Make sure backend is running!");
  }
});
