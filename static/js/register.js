document.addEventListener('DOMContentLoaded', () => {
    // Animation du titre
    anime({
        targets: 'h1',
        opacity: [0, 1],
        translateY: [-50, 0],
        easing: 'easeOutExpo',
        duration: 1500
    });

    // Animation des champs de saisie
    anime({
        targets: '.input-group',
        opacity: [0, 1],
        translateY: [50, 0],
        delay: anime.stagger(200, {start: 500}),
        easing: 'easeOutExpo',
        duration: 1500
    });

    // Animation du bouton
    anime({
        targets: '.register-btn',
        scale: [0, 1],
        opacity: [0, 1],
        easing: 'easeOutElastic(1, .5)',
        delay: 2000,
        duration: 1500
    });

    // Animation du lien de connexion
    anime({
        targets: '.login-link',
        opacity: [0, 1],
        translateY: [20, 0],
        easing: 'easeOutExpo',
        delay: 2500,
        duration: 1000
    });

    // Animation des formes décoratives
    anime({
        targets: ['.circle', '.square', '.triangle'],
        scale: [0, 1],
        opacity: [0, 0.5],
        delay: anime.stagger(300, {start: 3000}),
        easing: 'easeOutElastic(1, .5)',
        duration: 2000
    });
});

// Animation au survol du bouton
document.querySelector('.register-btn').addEventListener('mouseenter', (e) => {
    anime({
        targets: e.target,
        scale: 1.05,
        duration: 300,
        easing: 'easeOutElastic(1, .5)'
    });
});

document.querySelector('.register-btn').addEventListener('mouseleave', (e) => {
    anime({
        targets: e.target,
        scale: 1,
        duration: 300,
        easing: 'easeOutElastic(1, .5)'
    });
});