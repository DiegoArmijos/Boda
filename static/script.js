const musica = document.getElementById('musicaBoda');
const btnEntrar = document.getElementById('btn-entrar');
const overlay = document.getElementById('overlay-inicio');

if (btnEntrar) {
    btnEntrar.addEventListener('click', () => {
        if (musica) {
            musica.muted = false;
            musica.volume = 0.7;
            musica.play().catch(e => console.log("Error de audio:", e));
        }
        overlay.style.opacity = '0';
        setTimeout(() => {
            overlay.style.display = 'none';
        }, 1000);
    });
}