let tasks = []; 
const API_BASE_URL = "http://127.0.0.1:8000/api";
let create_task_btn, task_title_input, task_description_input, task_list, task_error, empty_message;

document.addEventListener("DOMContentLoaded", () => {
    create_task_btn = document.getElementById("create_task_btn");
    task_title_input = document.getElementById("task_title_input");
    task_description_input = document.getElementById("task_description_input");
    task_priority_input = document.getElementById("task_priority_input");
    task_list = document.getElementById("task_list");
    task_error = document.getElementById("task_error");
    empty_message = document.getElementById("empty_message");

    create_task_btn.addEventListener("click", async () => {
        const title = task_title_input.value.trim();
        const description = task_description_input.value.trim();
        const priority = task_priority_input.value;
        const validation = validateForm(title, description);
        if (!validation.valid) {
            showErrorUI(validation.errors.join('\n'));
            return;
        }
        
        clearErrorUI();
        create_task_btn.disabled = true;
        create_task_btn.innerHTML = '...';

        try {
            const response = await fetch(`${API_BASE_URL}/tasks/create/`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ title: title, description: description, priority: priority })
            });
            
            const data = await response.json();
            
            if (data.success) {
                task_title_input.value = "";
                task_description_input.value = "";
                task_priority_input.value = "Medium";
                await loadTasks(); 
                alert('✅ وظیفه با موفقیت ایجاد شد');
            } else {
                const errorMsg = data.errors?.title || data.errors?.description || data.message || 'خطا در ایجاد وظیفه';
                showErrorUI(errorMsg);
            }
        } catch (error) {
            showErrorUI('خطا در ارتباط با سرور');
        } finally {
            create_task_btn.disabled = false;
            create_task_btn.innerHTML = '+';
        }
    });

    loadTasks(); 
});

function validateForm(title, description) {
    const validation = FormValidator.validateTaskForm(title, description);
    return validation;
}

async function loadTasks() {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/`, { headers: { 'Cache-Control': 'no-cache' } });
        const data = await response.json();
        if (data.success) {
            tasks = data.data.tasks || [];
            renderTasks();
        }
    } catch (error) {
        showErrorUI('خطا در ارتباط با سرور');
    }
}
function renderTasks() {
    task_list.innerHTML = "";
    if (tasks.length === 0) { 
        empty_message.style.display = "block"; 
        return; 
    }
    empty_message.style.display = "none";
    
    tasks.forEach((task) => {
        const li = document.createElement("li");
        li.className = "task_card" + (task.status_value ? " completed" : "");
        
        li.innerHTML = `
            <input type="checkbox" class="task_checkbox" ${task.status_value ? "checked" : ""} data-id="${task.id}">
            <div class="task_content">
                <h3 class="task_title">${escapeHtml(task.title)}</h3>
                <span class="priority-badge priority-${task.priority}">${task.priority}</span>
                ${task.description ? `<p class="task_description">${escapeHtml(task.description)}</p>` : ''}
                <div class="task_meta">
                    <span>شناسه: ${task.id}</span>
                    <span>وضعیت: ${task.status}</span>
                    <span>ایجاد: ${task.created_at}</span>
                </div>
            </div>
            <div class="task_actions">
                <button class="update_task_btn" data-id="${task.id}">ویرایش</button>
                <button class="delete_task_btn" data-id="${task.id}">حذف</button>
            </div>
        `;
        task_list.appendChild(li);
    });
    
    addTaskEventListeners();
}

function addTaskEventListeners() {
    document.querySelectorAll('.task_checkbox').forEach(checkbox => {
        checkbox.addEventListener('change', async (e) => {
            const taskId = e.target.getAttribute('data-id');
            await toggleTaskComplete(taskId);
        });
    });
    
    document.querySelectorAll('.delete_task_btn').forEach(button => {
        button.addEventListener('click', async (e) => {
            const taskId = e.target.getAttribute('data-id');
            if (confirm('آیا از حذف این وظیفه مطمئن هستید؟')) {
                await deleteTask(taskId);
            }
        });
    });
    
    document.querySelectorAll('.update_task_btn').forEach(button => {
        button.addEventListener('click', async (e) => {
            const taskId = e.target.getAttribute('data-id');
            await showUpdateTaskModal(taskId);
        });
    });
}

async function toggleTaskComplete(taskId) {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/${taskId}/toggle/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' }
        });
        
        const data = await response.json();
        
        if (data.success) {
            await loadTasks();
        } else {
            showErrorUI(data.message || 'خطا در تغییر وضعیت وظیفه');
        }
    } catch (error) {
        showErrorUI('خطا در ارتباط با سرور');
    }
}

async function deleteTask(taskId) {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/${taskId}/delete/`, {
            method: 'DELETE',
            headers: { 'Content-Type': 'application/json' }
        });
        
        const data = await response.json();
        
        if (data.success) {
            await loadTasks();
            alert('✅ وظیفه با موفقیت حذف شد');
        } else {
            showErrorUI(data.message || 'خطا در حذف وظیفه');
        }
    } catch (error) {
        showErrorUI('خطا در ارتباط با سرور');
    }
}

async function showUpdateTaskModal(taskId) {
    const task = tasks.find(t => t.id == taskId);
    if (!task) {
        showErrorUI('وظیفه مورد نظر یافت نشد');
        return;
    }
    
    const newTitle = prompt("ویرایش عنوان:", task.title);
    if (newTitle === null) return;
    
    const newDescription = prompt("ویرایش توضیحات:", task.description || "");
    if (newDescription === null) return;
    
    const newPriority = prompt("ویرایش اولویت (Low, Medium, High):", task.priority || "Medium");
    if (newPriority === null) return;

    const validation = validateForm(newTitle.trim(), newDescription.trim());
    if (!validation.valid) {
        showErrorUI(validation.errors.join('\n'));
        return;
    }
    
    await updateTask(taskId, newTitle.trim(), newDescription.trim(), newPriority.trim());
}

async function updateTask(taskId, title, description, priority) {
    try {
        const response = await fetch(`${API_BASE_URL}/tasks/${taskId}/update/`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ title: title, description: description, priority: priority })
        });
        
        const data = await response.json();
        
        if (data.success) {
            await loadTasks();
            alert('✅ وظیفه با موفقیت ویرایش شد');
        } else {
            const errorMsg = data.errors?.title || data.errors?.description || data.message || 'خطا در ویرایش وظیفه';
            showErrorUI(errorMsg);
        }
    } catch (error) {
        showErrorUI('خطا در ارتباط با سرور');
    }
}

function showErrorUI(message) { 
    task_error.textContent = message; 
    task_error.classList.add('show'); 
}

function clearErrorUI() { 
    task_error.classList.remove('show'); 
    task_error.textContent = ''; 
}

function escapeHtml(text) { 
    const div = document.createElement('div'); 
    div.textContent = text; 
    return div.innerHTML; 
}