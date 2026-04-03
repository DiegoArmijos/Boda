const musica = document.getElementById('musicaBoda');
const btnEntrar = document.getElementById('btn-entrar');
const overlay = document.getElementById('overlay-inicio');

if (btnEntrar) {
    btnEntrar.addEventListener('click', () => {
        // 1. Iniciar música
        if (musica) {
            musica.muted = false;
            musica.volume = 0.7;
            musica.play().catch(e => console.log("Error de audio:", e));
        }

        // 2. Desvanecer la pantalla de bienvenida
        overlay.style.opacity = '0';
        
        // 3. Eliminarla por completo después de la animación
        setTimeout(() => {
            overlay.style.display = 'none';
        }, 1000);
    });
}