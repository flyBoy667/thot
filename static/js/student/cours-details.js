document.addEventListener('DOMContentLoaded', () => {
    // Gestion du basculement du thème
    const themeToggle = document.getElementById('themeToggle');
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('dark-theme');
        const icon = themeToggle.querySelector('i');
        icon.classList.toggle('fa-moon');
        icon.classList.toggle('fa-sun');
    });

    // Gestion des boutons de réponse du forum
    const replyButtons = document.querySelectorAll('.btn-reply');
    replyButtons.forEach(button => {
        button.addEventListener('click', () => {
            const postElement = button.closest('.forum-post');
            const authorName = postElement.querySelector('.post-header h4').textContent;
            const textarea = document.querySelector('.new-post-form textarea');
            textarea.value = `@${authorName} `;
            textarea.focus();
        });
    });

    // Gestion du formulaire de nouveau message
    const newPostForm = document.querySelector('.new-post-form');
    newPostForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const textarea = newPostForm.querySelector('textarea');
        const message = textarea.value.trim();
        if (message) {
            // Ici, vous enverriez normalement le message au serveur
            // Pour cet exemple, nous allons simplement l'ajouter à la liste des messages
            addNewPost(message);
            textarea.value = '';
        }
    });

    function addNewPost(message) {
        const forumPosts = document.querySelector('.forum-posts');
        const newPost = document.createElement('div');
        newPost.className = 'forum-post';
        newPost.innerHTML = `
            <div class="post-header">
                <img src="/placeholder.svg?height=40&width=40" alt="Votre avatar" class="avatar">
                <div>
                    <h4>${user.username}</h4>
                    <span>À l'instant</span>
                
                </div>
            </div>
            <p>${message}</p>
            <div class="post-actions">
                <button class="btn-reply">Répondre</button>
                <span>0 réponses</span>
            </div>
        `;
        forumPosts.insertBefore(newPost, forumPosts.firstChild);

        // Ajouter l'écouteur d'événements pour le nouveau bouton de réponse
        const newReplyButton = newPost.querySelector('.btn-reply');
        newReplyButton.addEventListener('click', () => {
            const textarea = document.querySelector('.new-post-form textarea');
            textarea.value = `@${user.username} `;
            textarea.focus();
        });
    }
});