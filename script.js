const taskInput = document.getElementById("taskInput");
const addBtn = document.getElementById("addBtn");
const taskList = document.getElementById("taskList");

// Load tasks when page opens
loadTasks();

addBtn.addEventListener("click", addTask);

function addTask() {

    const taskText = taskInput.value.trim();

    if (taskText === "") {
        alert("Please enter a task");
        return;
    }

    createTaskElement(taskText);

    saveTask(taskText);

    taskInput.value = "";
}

function createTaskElement(taskText) {

    const li = document.createElement("li");

    li.innerHTML = `
        ${taskText}
        <button class="delete-btn">Delete</button>
    `;

    // Delete button
    li.querySelector(".delete-btn").addEventListener("click", function () {

        li.remove();

        deleteTask(taskText);
    });

    taskList.appendChild(li);
}

// Save task to local storage
function saveTask(task) {

    let tasks = [];

    if (localStorage.getItem("tasks")) {
        tasks = JSON.parse(localStorage.getItem("tasks"));
    }

    tasks.push(task);

    localStorage.setItem("tasks", JSON.stringify(tasks));
}

// Load tasks from local storage
function loadTasks() {

    let tasks = [];

    if (localStorage.getItem("tasks")) {
        tasks = JSON.parse(localStorage.getItem("tasks"));
    }

    tasks.forEach(function(task) {
        createTaskElement(task);
    });
}

// Delete task from local storage
function deleteTask(taskToDelete) {

    let tasks = JSON.parse(localStorage.getItem("tasks"));

    tasks = tasks.filter(function(task) {
        return task !== taskToDelete;
    });

    localStorage.setItem("tasks", JSON.stringify(tasks));
}
