
const API = "";

// Load employee records
async function loadEmployees() {
    try {
        const response = await fetch(`${API}/employees`);

        if (!response.ok) {
            throw new Error("Unable to load employees");
        }

        const employees = await response.json();

        const tableBody = document.getElementById("employeeTable");
        tableBody.innerHTML = "";

        employees.forEach(employee => {
            const row = document.createElement("tr");

            const idCell = document.createElement("td");
            idCell.textContent = employee.id;

            const nameCell = document.createElement("td");
            nameCell.textContent = employee.name;

            const roleCell = document.createElement("td");
            roleCell.textContent = employee.role;

            row.appendChild(idCell);
            row.appendChild(nameCell);
            row.appendChild(roleCell);

            tableBody.appendChild(row);
        });

    } catch (error) {
        console.error("Error loading employees:", error);
    }
}


// Add a new employee
async function addEmployee(event) {
    event.preventDefault();

    const name = document.getElementById("name").value.trim();
    const role = document.getElementById("role").value.trim();

    if (!name || !role) {
        alert("Please enter employee name and role.");
        return;
    }

    try {
        const response = await fetch(`${API}/employees`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                name: name,
                role: role
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Unable to add employee");
        }

        document.getElementById("employeeForm").reset();

        await loadEmployees();

    } catch (error) {
        console.error("Error adding employee:", error);
        alert(error.message);
    }
}


// Check application health
async function checkHealth() {
    try {
        const response = await fetch(`${API}/health`);
        const result = await response.json();

        document.getElementById("status").textContent =
            result.status === "healthy" ? "Running" : "Unhealthy";

    } catch (error) {
        document.getElementById("status").textContent = "Unavailable";
        console.error("Health check failed:", error);
    }
}


// Display instance information
async function loadInstance() {
    try {
        const response = await fetch(`${API}/instance`);
        const result = await response.json();

        document.getElementById("instance").textContent =
            result.hostname;

    } catch (error) {
        document.getElementById("instance").textContent = "Unavailable";
        console.error("Instance lookup failed:", error);
    }
}


// Initialize application
document.addEventListener("DOMContentLoaded", () => {

    document.getElementById("employeeForm")
        .addEventListener("submit", addEmployee);

    loadEmployees();
    checkHealth();
    loadInstance();

});
