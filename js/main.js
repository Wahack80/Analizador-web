// Mostrar loading al escanear
const form = document.querySelector('form');
const button = document.querySelector('button');

if (form) {
    form.addEventListener('submit', () => {
        button.textContent = 'Escaneando...';
        button.disabled = true;
    });
}