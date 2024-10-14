document.addEventListener('DOMContentLoaded', () => {
    // Gestion du basculement du thème
    const themeToggle = document.getElementById('themeToggle');
    themeToggle.addEventListener('click', () => {
        document.body.classList.toggle('dark-theme');
        const icon = themeToggle.querySelector('i');
        icon.classList.toggle('fa-moon');
        icon.classList.toggle('fa-sun');
    });
    //
    // // Données simulées (à remplacer par des appels API réels)
    // let filieres = [];
    // let cours = [];
    // let etudiants = [];
    //
    // // Fonctions pour ajouter des éléments
    // function addFiliere(name, description) {
    //     const id = Date.now();
    //     filieres.push({id, name, description});
    //     updateFilieresList();
    //     updateFiliereOptions();
    // }
    //
    // function addCours(name, description, filiereId, code, credits) {
    //     const id = Date.now();
    //     cours.push({id, name, description, filiereId, code, credits});
    //     updateCoursList();
    // }
    //
    // function addEtudiant(name, email, filiereId) {
    //     const id = Date.now();
    //     etudiants.push({id, name, email, filiereId});
    //     updateEtudiantsList();
    // }
    //
    // // Fonctions pour mettre à jour les listes
    // function updateFilieresList() {
    //     const list = document.getElementById('filieresList');
    //     list.innerHTML = filieres.map(filiere => `
    //         <li>
    //             ${filiere.name}
    //             <button onclick="removeFiliere(${filiere.id})"><i class="fas fa-trash"></i></button>
    //         </li>
    //     `).join('');
    // }
    //
    // function updateCoursList() {
    //     const list = document.getElementById('coursList');
    //     list.innerHTML = cours.map(cours => `
    //         <li>
    //             ${cours.name} (${cours.code})
    //             <button onclick="removeCours(${cours.id})"><i class="fas fa-trash"></i></button>
    //         </li>
    //     `).join('');
    // }
    //
    // function updateEtudiantsList() {
    //     const list = document.getElementById('etudiantsList');
    //     list.innerHTML = etudiants.map(etudiant => `
    //         <li>
    //             ${etudiant.name} (${etudiant.email})
    //             <button onclick="removeEtudiant(${etudiant.id})"><i class="fas fa-trash"></i></button>
    //         </li>
    //     `).join('');
    // }
    //
    // function updateFiliereOptions() {
    //     const coursFiliere = document.getElementById('coursFiliere');
    //     const etudiantFiliere = document.getElementById('etudiantFiliere');
    //     const options = filieres.map(filiere => `<option value="${filiere.id}">${filiere.name}</option>`).join('');
    //     coursFiliere.innerHTML = '<option value="">Sélectionner une filière</option>' + options;
    //     etudiantFiliere.innerHTML = '<option value="">Sélectionner une filière</option>' + options;
    // }
    //
    // // Gestion des formulaires
    // // document.getElementById('addFiliereForm').addEventListener('submit', (e) => {
    // //     e.preventDefault();
    // //     const name = document.getElementById('filiereName').value;
    // //     const description = document.getElementById('filiereDescription').value;
    // //     addFiliere(name, description);
    // //     e.target.reset();
    // // });
    //
    // document.getElementById('addCoursForm').addEventListener('submit', (e) => {
    //     e.preventDefault();
    //     const name = document.getElementById('coursName').value;
    //     const description = document.getElementById('coursDescription').value;
    //     const filiereId = document.getElementById('coursFiliere').value;
    //     const code = document.getElementById('coursCode').value;
    //     const credits = document.getElementById('coursCredits').value;
    //     addCours(name, description, filiereId, code, credits);
    //     e.target.reset();
    // });
    //
    // document.getElementById('addEtudiantForm').addEventListener('submit', (e) => {
    //     e.preventDefault();
    //     const name = document.getElementById('etudiantName').value;
    //     const email = document.getElementById('etudiantEmail').value;
    //     const filiereId = document.getElementById('etudiantFiliere').value;
    //     addEtudiant(name, email, filiereId);
    //     e.target.reset();
    // });
    //
    // // Fonctions pour supprimer des éléments (à définir globalement pour être accessibles depuis le HTML)
    // window.removeFiliere = (id) => {
    //     filieres = filieres.filter(f => f.id !== id);
    //     updateFilieresList();
    //     updateFiliereOptions();
    // };
    //
    // window.removeCours = (id) => {
    //     cours = cours.filter(c => c.id !== id);
    //     updateCoursList();
    // };
    //
    // window.removeEtudiant = (id) => {
    //     etudiants = etudiants.filter(e => e.id !== id);
    //     updateEtudiantsList();
    // };
    //
    // // Initialisation
    // updateFilieresList();
    // updateCoursList();
    // updateEtudiantsList();
    // updateFiliereOptions();
});