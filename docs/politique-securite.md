# Politique de sécurité : groupe Nakhla Santé (lab ASSAS)

Version 1.0, 07/12/2026. Responsable : Aya Hajjaj.

## 1. Objet
Protéger les données de santé des deux sites (siège de Rabat-Agdal, clinique de Salé), conformément à la loi 09-08 et à la DNSSI. Seules des données fictives sont utilisées dans le lab.

## 2. Contrôle d'accès
- Un compte par personne, aucun compte partagé.
- Principe du moindre privilège : l'administration passe par sudo ; le compte root est verrouillé.
- SSH : root interdit en mot de passe ; accès aux serveurs cloud par clé uniquement.
- L'administration des pare-feu se fait en HTTPS et SSH, depuis le poste de l'administratrice seulement.

## 3. Mots de passe et secrets
- 14 caractères minimum, uniques par compte, absents des listes courantes.
- Stockage dans un gestionnaire de mots de passe chiffré.
- Aucun secret (mot de passe, clé VPN, clé SSH) dans Git, les captures ou les messages.
- Mot de passe oublié : réinitialisation par la console, puis remplacement immédiat.

## 4. Réseau
- Liste blanche : tout est interdit, seuls les flux de la matrice sont ouverts, le reste est bloqué et journalisé.
- Liaison entre sites : tunnel IPsec IKEv2, AES-256-GCM.
- Suricata surveille l'interface Internet du siège et bloque les adresses hostiles. Les adresses d'administration sont en liste de passage.
- Le pare-feu Azure n'accepte que l'adresse de l'administratrice.

## 5. Journalisation et supervision
- Les pare-feu et l'agent envoient leurs journaux au SIEM Wazuh.
- Les alertes sont relues et expliquées par l'assistant IA, qui n'agit jamais seul.
- Les journaux sont conservés sur le serveur de supervision, accès restreint.

## 6. Sauvegardes
- Configurations pfSense exportées à chaque jalon, nettoyées des secrets, versionnées dans Git.
- Le lab se reconstruit depuis le dépôt (Docker Compose, configurations).

## 7. Gestion des incidents
1. Détecter (alerte Suricata ou Wazuh).
2. Qualifier (gravité, machine, adresse source).
3. Contenir (blocage automatique, puis vérification manuelle).
4. Corriger (mot de passe, règle, mise à jour).
5. Documenter (fiche d'incident) et déclarer les incidents graves, selon la loi 05-20.

## 8. Revue
Revue de la politique à chaque sprint et après tout incident.
