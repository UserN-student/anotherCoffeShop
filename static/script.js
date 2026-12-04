const registerForm = document.getElementById('registerForm');
if (registerForm) {
    registerForm.addEventListener('submit', async function(event) {
        event.preventDefault();
        const response = await fetch('/register', {method: 'POST', body: new FormData(registerForm)});
        const data = await response.json();
        document.getElementById('message').textContent = data.message || data.error;
        if (response.ok) registerForm.reset();
    });
}
const loginForm = document.getElementById('loginForm');
if (loginForm) {
    loginForm.addEventListener('submit', async function(event) {
        event.preventDefault();
        const response = await fetch('/authorize', {method: 'POST', body: new FormData(loginForm)});
        const data = await response.json();
        document.getElementById('message').textContent = data.message || data.error;
        if (response.ok) location.href = '/';
    });
}
const coffeeForm = document.getElementById('coffeeForm');
let editId = null;
if (coffeeForm) {
    coffeeForm.addEventListener('submit', async function(event) {
        event.preventDefault();
        const response = await fetch(editId === null ? '/coffee' : '/coffee/' + editId, {
            method: editId === null ? 'POST' : 'PUT',
            body: new FormData(coffeeForm)
        });
        const data = await response.json();
        document.getElementById('coffeeMessage').textContent = data.message || data.error;
        if (response.ok) location.reload();
    });
}
function editCoffee(button, id) {
    const cells = button.closest('tr').cells;
    editId = id;
    coffeeForm.elements.name.value = cells[0].textContent;
    coffeeForm.elements.description.value = cells[1].textContent;
    coffeeForm.elements.price.value = cells[2].textContent;
    document.getElementById('formTitle').textContent = 'Редактировать кофе';
    document.getElementById('saveButton').textContent = 'Сохранить';
}
function resetCoffee() {
    editId = null;
    coffeeForm.reset();
    document.getElementById('formTitle').textContent = 'Добавить кофе';
    document.getElementById('saveButton').textContent = 'Добавить кофе';
}
async function deleteCoffee(id) {
    if (!confirm('Удалить кофе?')) return;
    const response = await fetch('/coffee/' + id, {method: 'DELETE'});
    const data = await response.json();
    document.getElementById('coffeeMessage').textContent = data.message || data.error;
    if (response.ok) location.reload();
}
