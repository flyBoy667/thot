// import OpenAI from "/openai";
//
// const openAIClient = new OpenAI({
//     apiKey: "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",
// })
//
// const completion = await openAIClient.chat.completions.create({
//     model: "gpt-4o-mini",
//     messages: [
//         {role: "system", content: "You are a helpful assistant."},
//         {
//             role: "user",
//             content: "Write a haiku about recursion in programming.",
//         },
//     ],
// });
//
// console.log(completion.choices[0].message);

document.addEventListener('DOMContentLoaded', async () => {
    const chatForm = document.getElementById('aiChatForm');
    const chatMessages = document.getElementById('chatMessages');

    chatForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const input = chatForm.querySelector('input');
        const message = input.value.trim();

        if (message) {
            fetch("http://localhost:8001/open-ai-response/", {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': '{{ csrf_token }}'
                },
                body: JSON.stringify({message: message})
            })
                .then(response => response.json())
                .then(data => {
                    addMessage('ai', data.result);
                })
                .catch(error => {
                    console.error('Erreur lors de la requête:', error);
                    addMessage('ai', "Erreur lors de la communication avec le serveur.");
                });

            // Ajouter le message de l'utilisateur à l'interface
            addMessage('user', message);
            input.value = '';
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
