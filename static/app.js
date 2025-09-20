let stateChart, categoryChart;

async function fetchStats() {
  const r = await fetch('/stats');
  return r.json();
}
async function fetchIncidents() {
  const r = await fetch('/incidents');
  return r.json();
}

function render() {
  Promise.all([fetchStats(), fetchIncidents()]).then(([stats, incidents]) => {
    // Summary Cards
    const cards = document.getElementById('summary-cards');
    cards.innerHTML = "";
    const total = stats.total_india_incidents;
    const cats = stats.aggregates.by_category || {};
    const summary = { "Total": total, ...cats };
    Object.keys(summary).forEach(k => {
      const val = summary[k];
      const card = document.createElement('div');
      card.className = "col-md-3";
      card.innerHTML = `
        <div class="card text-white ${k==='Total' ? 'bg-primary':'bg-success'}">
          <div class="card-body">
            <h5 class="card-title">${k}</h5>
            <h3>${val}</h3>
          </div>
        </div>`;
      cards.appendChild(card);
    });

    // Charts
    const states = stats.aggregates.by_state || {};
    const stateLabels = Object.keys(states);
    const stateData = Object.values(states);

    if (stateChart) stateChart.destroy();
    stateChart = new Chart(document.getElementById("stateChart"), {
      type: 'bar',
      data: { labels: stateLabels, datasets: [{ label: "Incidents by State", data: stateData, backgroundColor: "rgba(54,162,235,0.7)" }] }
    });

    const catLabels = Object.keys(cats);
    const catData = Object.values(cats);
    if (categoryChart) categoryChart.destroy();
    categoryChart = new Chart(document.getElementById("categoryChart"), {
      type: 'pie',
      data: { labels: catLabels, datasets: [{ data: catData, backgroundColor: ["#ff6384","#36a2eb","#ffce56","#4bc0c0","#9966ff"] }] }
    });

    // Incident Table
    const tbody = document.querySelector('#incidents-table tbody');
    tbody.innerHTML = "";
    incidents.forEach(it => {
      const tr = document.createElement('tr');
      tr.innerHTML = `<td>${it.date}</td><td>${it.location}</td><td>${it.category}</td><td>${it.severity}</td><td>${it.source}</td><td>${it.title}</td>`;
      tbody.appendChild(tr);
    });
  });
}

// Initial render and auto-refresh every 30s
render();
setInterval(render, 5000);
