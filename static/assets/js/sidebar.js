const isExpanded = localStorage.getItem("sidebar-expanded") !== "false";

document.body.classList.toggle("sidebar-expanded", isExpanded);
