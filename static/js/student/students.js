document.addEventListener('DOMContentLoaded', () => {
    // Graphique de progression des cours
    const ctx = document.getElementById('courseProgressChart').getContext('2d');
    new Chart(ctx, {
        type: 'radar',
        data: {
            labels: ['Mathématiques', 'Informatique', 'Physique', 'Anglais', 'Projet'],
            datasets: [{
                label: 'Progression (%)',
                data: [75, 68, 90, 80, 85],
                fill: true,
                backgroundColor: 'rgba(74, 108, 247, 0.2)',
                borderColor: 'rgb(74, 108, 247)',
                pointBackgroundColor: 'rgb(74, 108, 247)',
                pointBorderColor: '#fff',
                pointHoverBackgroundColor: '#fff',
                pointHoverBorderColor: 'rgb(74, 108, 247)'
            }]
        },
        options: {
            elements: {
                line: {
                    borderWidth: 3
                }
            },
            scales: {
                r: {
                    angleLines: {
                        display: false
                    },
                    suggestedMin: 0,
                    suggestedMax: 100
                }
            }
        }
    });

    // Basculement du thème clair/sombre
    const themeToggle = document.getElementById('themeToggle');
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('dark-theme');
        const icon = themeToggle.querySelector('i');
        icon.classList.toggle('fa-moon');
        icon.classList.toggle('fa-sun');
    });

    // Gestion du chat IA
    const chatForm = document.getElementById('aiChatForm');
    const chatMessages = document.getElementById('chatMessages');

    chatForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const input = chatForm.querySelector('input');
        const message = input.value.trim();
        if (message) {
            addMessage('user', message);
            input.value = '';
            // Simuler une réponse de l'IA après un court délai
            setTimeout(() => {
                addMessage('ai', "Je suis désolé, je suis un assistant IA simulé et je ne peux pas vraiment répondre à votre question. Dans une vraie application, je serais capable de vous aider avec vos questions académiques.");
            }, 1000);
        }
    });

    function addMessage(sender, text) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message', sender);
        messageElement.textContent = text;
        chatMessages.appendChild(messageElement);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
});