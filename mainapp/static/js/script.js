const dt = document.getElementById("datetime");

setInterval(() => {
  const now = new Date();

  // Weekday array to get day name
  const days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  const dayName = days[now.getDay()];

  // Complete string: Day, Date and Time
  dt.innerText = `${dayName}, ${now.toLocaleString()}`;
}, 1000);
