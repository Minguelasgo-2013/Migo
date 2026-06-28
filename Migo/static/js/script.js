document.addEventListener('DOMContentLoaded', () => {
    const mensajesContainer = document.getElementById('mensajes');
    const input = document.getElementById('mensaje-input');
    const enviarBtn = document.getElementById('enviar-btn');
    const estadoInfo = document.getElementById('estado-info');

    // Cargar estado al inicio
    fetch('/api/estado')
        .then(r => r.json())
        .then(data => {
            estadoInfo.textContent = `🧠 ${data.nombre} | Alegría: ${Math.round(data.rasgos.alegria * 100)}% | Curiosidad: ${Math.round(data.rasgos.curiosidad * 100)}%`;
        });

    function agregarMensaje(texto, tipo) {
        const div = document.createElement('div');
        div.className = `mensaje ${tipo}`;
        div.textContent = texto;
        mensajesContainer.appendChild(div);
        mensajesContainer.scrollTop = mensajesContainer.scrollHeight;
    }

    async function enviarMensaje() {
        const texto = input.value.trim();
        if (!texto) return;
        agregarMensaje(texto, 'usuario');
        input.value = '';

        try {
            const resp = await fetch('/api/hablar', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ mensaje: texto })
            });
            const data = await resp.json();
            agregarMensaje(data.respuesta, 'migo');
            if (data.estado) {
                estadoInfo.textContent = `🧠 ${data.estado.nombre} | Alegría: ${Math.round(data.estado.rasgos.alegria * 100)}% | Curiosidad: ${Math.round(data.estado.rasgos.curiosidad * 100)}%`;
            }
        } catch (e) {
            agregarMensaje('⚠️ No pude responder. Inténtalo de nuevo.', 'migo');
        }
    }

    enviarBtn.addEventListener('click', enviarMensaje);
    input.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') enviarMensaje();
    });
});