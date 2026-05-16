// AeroTrack - Utilidades de frontend

// -------------------------------------------------------
// GESTIÓN DE TEMA (claro / oscuro)
// -------------------------------------------------------
(function initTema() {
    var stored    = localStorage.getItem('aerotrack-theme');
    var prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
    var esDark    = stored ? stored === 'dark' : prefersDark;

    // Aplicar clase (el inline script del <head> ya lo hizo, esto es redundancia segura)
    document.documentElement.classList.toggle('dark', esDark);
    actualizarIconoTema(esDark);
})();

function actualizarIconoTema(esDark) {
    var icono = document.getElementById('tema-icon');
    if (icono) icono.textContent = esDark ? 'light_mode' : 'dark_mode';
}

function toggleTema() {
    var esDark = document.documentElement.classList.toggle('dark');
    localStorage.setItem('aerotrack-theme', esDark ? 'dark' : 'light');
    actualizarIconoTema(esDark);
}

document.addEventListener('DOMContentLoaded', function () {
    var btn = document.getElementById('btn-tema');
    if (btn) btn.addEventListener('click', toggleTema);

    // Sincronizar si el usuario cambia preferencia del sistema mientras está en la página
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function (e) {
        if (!localStorage.getItem('aerotrack-theme')) {
            document.documentElement.classList.toggle('dark', e.matches);
            actualizarIconoTema(e.matches);
        }
    });
});

// -------------------------------------------------------
// RELOJ EN TIEMPO REAL
// -------------------------------------------------------
function actualizarReloj() {
    var ahora = new Date();
    var h = String(ahora.getHours()).padStart(2, '0');
    var m = String(ahora.getMinutes()).padStart(2, '0');
    var s = String(ahora.getSeconds()).padStart(2, '0');
    var el = document.getElementById('reloj-nav');
    if (el) el.textContent = h + ':' + m + ':' + s;
}
actualizarReloj();
setInterval(actualizarReloj, 1000);

// -------------------------------------------------------
// MENÚ MOBILE
// -------------------------------------------------------
document.addEventListener('DOMContentLoaded', function () {
    var btnMenu      = document.getElementById('btn-menu-mobile');
    var mobileMenu   = document.getElementById('mobile-menu');
    var hamburgerIcon = document.getElementById('hamburger-icon');

    if (btnMenu && mobileMenu) {
        btnMenu.addEventListener('click', function () {
            var abierto = !mobileMenu.classList.contains('hidden');
            mobileMenu.classList.toggle('hidden', abierto);
            hamburgerIcon.textContent = abierto ? 'menu' : 'close';
            btnMenu.setAttribute('aria-expanded', String(!abierto));
        });

        mobileMenu.querySelectorAll('a').forEach(function (a) {
            a.addEventListener('click', function () {
                mobileMenu.classList.add('hidden');
                hamburgerIcon.textContent = 'menu';
                btnMenu.setAttribute('aria-expanded', 'false');
            });
        });
    }
});

// -------------------------------------------------------
// MODALES GENÉRICOS
// -------------------------------------------------------
function abrirModal(idModal) {
    var modal = document.getElementById(idModal);
    if (modal) modal.classList.remove('oculto');
}

function cerrarModal(idModal) {
    var modal = document.getElementById(idModal);
    if (modal) modal.classList.add('oculto');
}

// Cerrar con clic fuera
document.addEventListener('click', function (e) {
    if (e.target.classList.contains('modal-overlay')) {
        e.target.classList.add('oculto');
    }
});

// Cerrar con Escape
document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    document.querySelectorAll('.modal-overlay:not(.oculto)').forEach(function (m) {
        m.classList.add('oculto');
    });
    var mobileMenu = document.getElementById('mobile-menu');
    if (mobileMenu && !mobileMenu.classList.contains('hidden')) {
        mobileMenu.classList.add('hidden');
        var hi = document.getElementById('hamburger-icon');
        var bm = document.getElementById('btn-menu-mobile');
        if (hi) hi.textContent = 'menu';
        if (bm) bm.setAttribute('aria-expanded', 'false');
    }
});

// -------------------------------------------------------
// BUSCADOR DE TABLA GENÉRICO
// -------------------------------------------------------
function iniciarBuscador(idInput, classFila) {
    var input = document.getElementById(idInput);
    if (!input) return;
    input.addEventListener('input', function () {
        var termino = this.value.toLowerCase();
        document.querySelectorAll('.' + classFila).forEach(function (fila) {
            fila.style.display = fila.textContent.toLowerCase().includes(termino) ? '' : 'none';
        });
    });
}

// -------------------------------------------------------
// FILTRO POR ATRIBUTO DATA
// -------------------------------------------------------
function iniciarFiltro(classBtn, classFila, dataAttr) {
    document.querySelectorAll('.' + classBtn).forEach(function (btn) {
        btn.addEventListener('click', function () {
            var valor = this.dataset.filtro;
            document.querySelectorAll('.' + classFila).forEach(function (fila) {
                fila.style.display = (valor === 'Todos' || fila.dataset[dataAttr] === valor) ? '' : 'none';
            });
            document.querySelectorAll('.' + classBtn).forEach(function (b) {
                b.classList.remove('bg-primary/10', 'text-primary', 'border-primary/20');
            });
            btn.classList.add('bg-primary/10', 'text-primary', 'border-primary/20');
        });
    });
}

// -------------------------------------------------------
// TOAST DE NOTIFICACIÓN
// -------------------------------------------------------
function mostrarToast(mensaje, tipo) {
    tipo = tipo || 'exito';
    var toast = document.createElement('div');
    toast.className = [
        'toast-aerotrack',
        'fixed bottom-14 right-6 z-[200]',
        'flex items-center gap-3 px-4 py-3 rounded-xl border',
        'font-dato-tecnico text-[13px]'
    ].join(' ');

    if (tipo === 'error') {
        toast.style.cssText = 'background:var(--modal-bg);border-color:rgba(179,38,30,.30);color:var(--chip-red-c);box-shadow:0 8px 24px rgba(0,0,0,.12)';
    } else {
        toast.style.cssText = 'background:var(--modal-bg);border-color:var(--chip-green-b);color:var(--chip-green-c);box-shadow:0 8px 24px rgba(0,0,0,.10)';
    }

    toast.innerHTML =
        '<span class="material-symbols-outlined text-[18px]">' +
        (tipo === 'error' ? 'error' : 'check_circle') +
        '</span><span>' + mensaje + '</span>';

    document.body.appendChild(toast);

    setTimeout(function () {
        toast.style.opacity = '0';
        toast.style.transform = 'translateY(8px)';
        toast.style.transition = 'opacity .35s ease, transform .35s ease';
        setTimeout(function () { toast.remove(); }, 380);
    }, 3000);
}
