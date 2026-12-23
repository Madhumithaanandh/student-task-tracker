function updateDashboard() {

    const taskItems = document.querySelectorAll(".task-item");

    const totalTasksElement = document.getElementById("totalTasks");
    const completedTasksElement = document.getElementById("completedTasks");
    const pendingTasksElement = document.getElementById("pendingTasks");

    let totalTasks = taskItems.length;
    let completedTasks = 0;
    let pendingTasks = 0;

    taskItems.forEach(function (task) {

        if (task.classList.contains("completed")) {
            completedTasks++;
        } else {
            pendingTasks++;
        }

    });

    if (totalTasksElement) {
        totalTasksElement.textContent = totalTasks;
    }

    if (completedTasksElement) {
        completedTasksElement.textContent = completedTasks;
    }

    if (pendingTasksElement) {
        pendingTasksElement.textContent = pendingTasks;
    }

    // Search functionality
    const searchInput = document.getElementById("searchInput");

    if (searchInput) {

        searchInput.addEventListener("input", function () {

            const searchText = searchInput.value.toLowerCase();

            taskItems.forEach(function (task) {

                const taskName = task.querySelector(".task-name");

                if (taskName) {

                    const taskText = taskName.textContent.toLowerCase();

                    task.style.display = taskText.includes(searchText) ? "" : "none";

                }

            });

        });

    }

}

// Handle both loading and already-loaded DOM
if (document.readyState === "loading") {

    document.addEventListener("DOMContentLoaded", updateDashboard);

} else {

    updateDashboard();

}