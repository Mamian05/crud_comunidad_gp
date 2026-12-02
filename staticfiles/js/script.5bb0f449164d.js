const header = document.querySelector('header');

window.addEventListener('scroll', () => {
    header.classList.toggle('sticky', window.scrollY > 60);
});

const imagenes = [
    'img/7.jpg',
    'img/6.jpg',
    'img/img4.png',
    'img/img5.png'
];

const heroSection = document.querySelector('.hero');
const intervalo = 5000; // 5 segundos (5000 ms)
let indiceActual = 0;

function cambiarImagen() {
    heroSection.style.backgroundImage =
        `linear-gradient(to left, rgba(30, 183, 140, 0.7), rgba(40, 53, 167, 0.7)), url("${imagenes[indiceActual]}")`;
    indiceActual = (indiceActual + 1) % imagenes.length;
}

cambiarImagen();                     
setInterval(cambiarImagen, intervalo);

let menu = document.querySelector('#menu-icon');
let navbar = document.querySelector('.menu');
enlaces = document.querySelectorAll('.menu a')
menu.onclick = () => {
    navbar.classList.toggle('open');
    menu.classList.toggle('bx-x');
};
enlaces.forEach(link => {
    link.onclick = ()=>{
        navbar.classList.remove('open');
        menu.classList.remove('bx-x');
    }
    
});

var typed = new Typed('#typed', {
    strings: ['<i> ENCUENTRA TU PRÓXIMO JUEGO FAVORITO</i>',
        'DESCUBRE NUEVOS TÍTULOS Y OFERTAS EN TU PLATAFORMA FAVORITA',
        'CREA TU CUENTA Y EMPIEZA A JUGAR AHORA'
    ],
    typeSpeed: 50,
    backSpeed: 50,
    loop: true,
    cursorChar: ""
});

const swiper = new Swiper('.swiper', {
  // Optional parameters
  direction: 'horizontal',
  loop: true,

  // If we need pagination
  pagination: {
    el: '.swiper-pagination',
  },

  // Navigation arrows
  navigation: {
    nextEl: '.swiper-button-next',
    prevEl: '.swiper-button-prev',
  },

  // And if we need scrollbar
  scrollbar: {
    el: '.swiper-scrollbar',
  },
});

// ===== Formulario de contacto =====
const formContacto = document.getElementById('form-contacto');
const estadoContacto = document.getElementById('contacto-estado');

formContacto.addEventListener('submit', (e) => {
    e.preventDefault();
    const campos = formContacto.querySelectorAll('input, select, textarea');
    let valido = true;

    campos.forEach(campo => {
        const ok = campo.checkValidity() && campo.value.trim() !== '';
        campo.classList.toggle('invalido', !ok);
        if (!ok) valido = false;
    });

    if (!valido) {
        estadoContacto.style.color = '#ffd3d3';
        estadoContacto.textContent = 'Revisa los campos marcados en rojo.';
        return;
    }

    // Aquí se conectaría con un backend (PHP, etc.) para enviar el mensaje.
    const nombre = formContacto.nombre.value.trim();
    estadoContacto.style.color = '#c9ffd3';
    estadoContacto.textContent = `¡Gracias, ${nombre}! Tu mensaje fue enviado.`;
    formContacto.reset();
});
