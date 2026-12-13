# Tableau des risques — Projet ASSAS

Probabilité (P) et impact (I) notés de 1 (faible) à 3 (fort) ; le niveau vaut P × I.

| Risque | P | I | Niveau | Mesure dans ASSAS | État |
|---|---|---|---|---|---|
| Rançongiciel qui chiffre les serveurs du siège | 2 | 3 | 6 | Filtrage des flux en liste blanche (matrice J6), détection Suricata (J7), sauvegardes des configurations pfSense | Mesures en place |
| Mot de passe SSH deviné par force brute | 3 | 2 | 6 | Réponse active (blocage automatique 10 min), authentification par clé pour l'administration, alerte Wazuh | Testé et validé (J13, J16) |
| Écoute du trafic entre les deux sites | 2 | 3 | 6 | Tunnel VPN IPsec IKEv2, chiffrement AES-256-GCM | Testé et validé (J5) |
| Attaque non détectée pendant des semaines | 2 | 2 | 4 | SIEM Wazuh (centralisation des journaux), alertes en temps réel, assistant IA qui explique chaque alerte | Testé et validé (J12 à J16) |
| Erreur de configuration d'un pare-feu | 2 | 2 | 4 | Exports de configuration dans le dépôt Git, tests systématiques après chaque modification de règle | Mesures en place |

## Synthèse

Les 5 risques identifiés dans le cahier des charges sont couverts par des mesures techniques concrètes, dont la majorité a été testée en conditions réelles lors des scénarios d'attaque (S1, S2) du J16.
