Calcul du PGCD et du PPCM

Nom et prénom : [Écris ton nom complet ici]
Titre du projet : Calcul du PGCD et du PPCM
Module : Outils collaboratifs
Sujet choisi : Sujet 3

• Description du sujet
J’ai choisi de réaliser un programme qui calcule le PGCD et le PPCM de deux nombres entiers. L’utilisateur entre les deux nombres et le programme affiche les résultats.

• Objectifs du projet
L’objectif est de créer un programme Python qui effectue ces calculs, vérifie la saisie de l’utilisateur et affiche clairement les résultats. Le projet permet aussi de pratiquer l’utilisation de Git et GitHub.

• Notions et formules mathématiques
Le PGCD est calculé avec la méthode d’Euclide. Le programme répète des divisions et utilise les restes jusqu’à ce que le reste soit égal à zéro. Le dernier reste non nul est le PGCD.

Pour deux nombres non nuls, le PPCM est calculé avec la formule :
PPCM(a, b) = |a × b| / PGCD(a, b)

Le programme accepte les nombres négatifs. Le PGCD est affiché comme un nombre positif. Si l’un des nombres vaut zéro, le PPCM vaut zéro.

• Fonctionnalités du programme
- Demande deux nombres entiers.
- Affiche un message d’erreur si la saisie n’est pas un entier et redemande une valeur.
- Calcule le PGCD avec une boucle et la méthode d’Euclide.
- Calcule le PPCM à partir du PGCD.
- Affiche les nombres saisis et les résultats.

• Bibliothèques Python utilisées
Le programme utilise Python 3. Aucune bibliothèque externe n’est nécessaire.

• Installation et exécution
Installer Python 3 et ouvrir le fichier main.py avec IDLE.
Dans IDLE, choisir Run, puis Run Module, ou appuyer sur F5. Le programme s’exécute dans la fenêtre Python Shell.

• Tests et résultats
- Test normal : avec 20 et 12, le PGCD obtenu est 4 et le PPCM obtenu est 60.
- Cas particulier : avec -12 et 0, le PGCD obtenu est 12 et le PPCM obtenu est 0.
- Saisie invalide : avec 12K, le programme affiche un message d’erreur et demande une nouvelle saisie.

• Captures des tests
- screenshots/16_test_normal.png : test avec 20 et 12.
- screenshots/17_test_particulier.png : test avec -12 et 0.
- screenshots/18_test_invalide.png : saisie de 12K et message d’erreur.

• Étapes de Git et GitHub
- screenshots/01_dossier.png : dossier du projet et fichiers.
- screenshots/02_git_init.png : création du dépôt local avec git init.
- screenshots/03_git_status.png : vérification de l’état du dépôt avec git status.
- screenshots/04_git_add.png : ajout des fichiers avec git add.
- screenshots/05_git_commit.png : premier commit du projet.
- screenshots/06_git_log.png : affichage de l’historique des commits.
- screenshots/07_git_branch.png : création de la branche amelioration-affichage.
- screenshots/08_git_switch.png : passage à la branche secondaire.
- screenshots/09_modification_branche.png : modification de l’affichage dans la branche secondaire.
- screenshots/10_git_merge.png : fusion de la branche secondaire dans main.
- screenshots/11_creation_github.png : création du dépôt public sur GitHub.
- screenshots/12_git_remote.png : liaison du dépôt local au dépôt distant.
- screenshots/13_git_push.png : publication du projet avec git push.
- screenshots/14_git_pull.png : vérification des modifications avec git pull.
- screenshots/15_github_final.png : page du dépôt public final, à capturer après le dernier push.

• Liens GitHub
Profil GitHub : https://github.com/saidimohamded-dotcom
Dépôt du projet : https://github.com/saidimohamded-dotcom/Projet_MohamedAmin_Saidi

• Ressources et références
Cahier des charges du projet « Python, Git et GitHub », module Outils collaboratifs, année universitaire 2026/2027.
