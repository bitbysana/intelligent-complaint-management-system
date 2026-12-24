(() => {
  const data = JSON.parse(document.getElementById("analytics-data").textContent);

  const COLORS = {
    sky: "#5ab4f5",
    gray: "#9ca3af",
    green: "#36bf6b",
    yellow: "#e9b32e",
    violet: "#7f6df2",
    greenHover: "#2aa85b",
    violetHover: "#6d59e0",
  };

  const THEMES = {
    light: {
      text: "#9ca3af",
      grid: "#f3f4f6",
      tooltipBody: "#6b7280",
      tooltipTitle: "#1f2937",
      tooltipBorder: "#e5e7eb",
      tooltipBackground: "#ffffff",
    },
    dark: {
      text: "#6b7280",
      grid: "rgba(55, 65, 81, 0.6)",
      tooltipBody: "#9ca3af",
      tooltipTitle: "#f3f4f6",
      tooltipBorder: "#4b5563",
      tooltipBackground: "#374151",
    },
  };

  const currentTheme = () =>
    document.documentElement.classList.contains("dark") ? THEMES.dark : THEMES.light;

  Object.assign(Chart.defaults.font, { family: '"Inter", sans-serif', weight: 500 });

  Object.assign(Chart.defaults.plugins.tooltip, {
    padding: 8,
    caretSize: 0,
    borderWidth: 1,
    cornerRadius: 8,
    caretPadding: 20,
    displayColors: false,
  });

  const tooltip = (theme) => ({
    bodyColor: theme.tooltipBody,
    titleColor: theme.tooltipTitle,
    borderColor: theme.tooltipBorder,
    backgroundColor: theme.tooltipBackground,
  });

  const bars = (label, values, color, hover) => ({
    label,
    data: values,
    borderRadius: 4,
    maxBarThickness: 32,
    barPercentage: 0.7,
    categoryPercentage: 0.7,
    backgroundColor: color,
    hoverBackgroundColor: hover,
  });

  const barChart = (series) => (theme) => ({
    type: "bar",
    data: {
      labels: series.labels,
      datasets: [
        bars("Received", series.received, COLORS.violet, COLORS.violetHover),
        bars("Solved", series.solved, COLORS.green, COLORS.greenHover),
      ],
    },
    options: {
      resizeDelay: 200,
      maintainAspectRatio: false,
      interaction: { mode: "index", intersect: false },
      plugins: { legend: { display: false }, tooltip: tooltip(theme) },
      scales: {
        x: {
          border: { display: false },
          grid: { display: false },
          ticks: { color: theme.text, maxRotation: 0 },
        },
        y: {
          beginAtZero: true,
          border: { display: false },
          grid: { color: theme.grid },
          ticks: { color: theme.text, precision: 0, maxTicksLimit: 5 },
        },
      },
    },
  });

  const statusChart = (series) => (theme) => ({
    type: "doughnut",
    data: {
      labels: series.labels,
      datasets: [
        {
          borderWidth: 0,
          data: series.values,
          backgroundColor: [COLORS.gray, COLORS.yellow, COLORS.sky, COLORS.green],
        },
      ],
    },
    options: {
      cutout: "80%",
      resizeDelay: 200,
      maintainAspectRatio: false,
      plugins: { legend: { display: false }, tooltip: tooltip(theme) },
    },
  });

  const charts = [...document.querySelectorAll("[data-chart]")].map((canvas) => {
    const name = canvas.dataset.chart;
    const build = name === "status" ? statusChart(data.status) : barChart(data[name]);

    return { build, chart: new Chart(canvas, build(currentTheme())) };
  });

  document.addEventListener("darkMode", () => {
    charts.forEach(({ build, chart }) => {
      chart.options = build(currentTheme()).options;
      chart.update("none");
    });
  });
})();
