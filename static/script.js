const form = document.getElementById("task-form");
const titleInput = document.getElementById("title");
const descriptionInput = document.getElementById("description");
const taskList = document.getElementById("task-list");

// =========================
// GET ALL TASKS
// =========================

async function loadTasks() {
    const response = await fetch("/tasks");
    const tasks = await response.json();

    taskList.innerHTML = "";

    tasks.forEach(task => {
        const li = document.createElement("li");
        li.className = "todo-item";

        li.innerHTML = `
            <label>
                <input
                    type="checkbox"
                    ${task.completed ? "checked" : ""}
                    onchange="toggleTask(${task.id}, this.checked)"
                >

                <div class="task-content">
                    <span class="task-title ${task.completed ? "completed" : ""}">
                        ${task.title}
                    </span>

                    ${
                        task.description
                            ? `<span class="task-description">${task.description}</span>`
                            : ""
                    }
                </div>
            </label>

            <button
                class="delete-btn"
                onclick="deleteTask(${task.id})"
            >
                Delete
            </button>
        `;

        taskList.appendChild(li);
    });
}

// =========================
// CREATE TASK
// =========================

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const title = titleInput.value.trim();
    const description = descriptionInput.value.trim();

    if (!title) {
        return;
    }

    await fetch("/tasks", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            title: title,
            description: description || null
        })
    });

    titleInput.value = "";
    descriptionInput.value = "";

    loadTasks();
});

// =========================
// UPDATE TASK
// =========================

async function toggleTask(id, completed) {
    await fetch(`/tasks/${id}`, {
        method: "PATCH",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            completed: completed
        })
    });

    loadTasks();
}

// =========================
// DELETE TASK
// =========================

async function deleteTask(id) {
    await fetch(`/tasks/${id}`, {
        method: "DELETE"
    });

    loadTasks();
}

// =========================
// INITIAL LOAD
// =========================

loadTasks();