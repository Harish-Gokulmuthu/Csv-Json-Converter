document.addEventListener("DOMContentLoaded", () => {
  // --- THEME TOGGLE ---
  const button = document.getElementById("toggle-theme");
  const currentTheme = localStorage.getItem("theme") || "light";

  document.documentElement.setAttribute("data-theme", currentTheme);
  button.textContent = currentTheme === "dark" ? "☀️" : "🌙";

  button.addEventListener("click", () => {
    const theme = document.documentElement.getAttribute("data-theme");
    const newTheme = theme === "light" ? "dark" : "light";
    document.documentElement.setAttribute("data-theme", newTheme);
    localStorage.setItem("theme", newTheme);
    button.textContent = newTheme === "dark" ? "☀️" : "🌙";
  });

  // --- FILE UPLOAD HANDLING ---
  const fileInput = document.getElementById("fileUpload");
  const fileLabel = document.getElementById("fileLabel");
  const uploadBtn = document.getElementById("uploadBtn");
  const dropZone = document.getElementById("dropZone");

  fileInput.addEventListener("change", () => {
    if (fileInput.files.length > 0) {
      fileLabel.textContent = `✅ ${fileInput.files[0].name}`;
      uploadBtn.disabled = false;
    } else {
      fileLabel.textContent = "Click or drag & drop your CSV file here";
      uploadBtn.disabled = true;
    }
  });

  // Drag and drop functionality
  dropZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropZone.classList.add("drag-over");
  });

  dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("drag-over");
  });

  dropZone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropZone.classList.remove("drag-over");

    if (e.dataTransfer.files.length > 0) {
      const file = e.dataTransfer.files[0];
      if (file.name.endsWith(".csv")) {
        fileInput.files = e.dataTransfer.files;
        fileLabel.textContent = `✅ ${file.name}`;
        uploadBtn.disabled = false;
      } else {
        alert("Please upload only .csv files");
      }
    }
  });
});
