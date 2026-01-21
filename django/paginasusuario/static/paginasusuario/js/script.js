document.addEventListener('DOMContentLoaded', () => {
    const themeToggle = document.getElementById('theme-toggle');
    const body = document.body;
    const sunIcon = document.getElementById('sun-icon');
    const moonIcon = document.getElementById('moon-icon');

    // Función auxiliar para actualizar la visibilidad de los iconos
    function updateIconVisibility(isLightMode) {
        if (isLightMode) {
            // Si está en MODO CLARO, mostramos la LUNA (para ir al modo oscuro)
            moonIcon.style.display = 'inline-block';
            sunIcon.style.display = 'none';
        } else {
            // Si está en MODO OSCURO, mostramos el SOL (para ir al modo claro)
            moonIcon.style.display = 'none';
            sunIcon.style.display = 'inline-block';
        }
    }

    // 1. Cargar el tema guardado
    const savedTheme = localStorage.getItem('theme');
    
    // Asignar las clases y actualizar iconos al cargar
    if (savedTheme === 'light-mode') {
        body.classList.add('light-mode');
        body.classList.remove('dark-mode');
        updateIconVisibility(true); // Está en modo claro, mostrar luna
    } else {
        body.classList.add('dark-mode');
        body.classList.remove('light-mode');
        updateIconVisibility(false); // Está en modo oscuro, mostrar sol
    }

    // 2. Función para alternar el tema al hacer clic
    themeToggle.addEventListener('click', () => {
        
        // Alternar la clase 'light-mode'
        body.classList.toggle('light-mode');
        body.classList.toggle('dark-mode');

        const isLightMode = body.classList.contains('light-mode');
        
        // Guardar el nuevo estado y actualizar los iconos
        localStorage.setItem('theme', isLightMode ? 'light-mode' : 'dark-mode');
        updateIconVisibility(isLightMode);
    });
});