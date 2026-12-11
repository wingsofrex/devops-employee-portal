const API = "http://localhost:5000";

async function loadEmployees() {
    const response = await fetch(`${API}/employees`);
    const employees = await response.json();

    const list = document.getElementById("employee-list");

    list.innerHTML = "";

    employees.forEach(employee => {
        list.innerHTML += `
            <tr>
                <td>${employee.id}</td>
                <td>${employee.name}</td>
                <td>${employee.role}</td>
            </tr>
        `;
    });
}

async function addEmployee() {
    const name = document.getElementById("name").value;
    const role = document.getElementById("role").value;

    const response = await fetch(`${API}/employees`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ name, role })
    });

    if (!response.ok) {
        alert("Please provide a valid name and role.");
        return;
    }

    document.getElementById("name").value = "";
    document.getElementById("role").value = "";

    loadEmployees();
}

async function checkStatus() {
    const response = await fetch(`${API}/health`);
    const data = await response.json();

    document.getElementById("status").innerText =
        `Application Status: ${data.status}`;
}

async function loadInstance() {
    const response = await fetch(`${API}/instance`);
    const data = await response.json();

    document.getElementById("instance").innerText =
        `Hostname: ${data.hostname} | Instance ID: ${data.instance_id}`;
}

loadEmployees();
checkStatus();
loadInstance();