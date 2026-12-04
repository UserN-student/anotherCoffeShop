const registerForm = document.getElementById("registerForm");
if (registerForm) {
    registerForm.addEventListener("submit", async function (event) {
        event.preventDefault();
        const formData = new FormData(registerForm);
        const response = await fetch("/register", {
            method: "POST",
            body: formData,
        });
        const data = await response.json();
        document.getElementById("message").textContent = data.message || data.error;
        if (response.ok) {
            registerForm.reset();
        }
    });
}

const loginForm = document.getElementById('loginForm');
if (loginForm) {
    loginForm.addEventListener('submit', async function(event) {
        event.preventDefault();
        const formData = new FormData(loginForm);
        const response = await fetch('/authorize', {
            method: 'POST',
            body: formData
        });
        const data = await response.json();
        document.getElementById('message').textContent =
            data.message || data.error;
        if (response.ok) {
            console.log('Роль пользователя:', data.role);
        }
    });
}

const coffeeForm = document.getElementById("coffeeForm");
if (coffeeForm) {
    coffeeForm.addEventListener("submit", async function (event) {
        event.preventDefault();
        const formData = new FormData(coffeeForm);
        const response = await fetch("/coffee", {
            method: "POST",
            body: formData,
        });
        const data = await response.json();
        document.getElementById("coffeeMessage").textContent = data.message || data.error;
        if (response.ok) {
            coffeeForm.reset();
            location.reload();
        }
    });
}