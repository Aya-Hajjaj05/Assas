# Liste des contrôles de sécurité — DNSSI / CIS Controls v8.1 (IG1)

Objectif du cahier des charges : au moins 6 contrôles sur 8 respectés.

| # | Contrôle | Référence | État | Preuve |
|---|---|---|---|---|
| 1 | Inventaire des actifs (machines, rôles, adresses) | CIS Control 1 | Fait | docs/plan-adressage.md |
| 2 | Gestion des comptes et authentification (pas de mot de passe root en SSH, clés sur Azure) | CIS Control 5 / 6 | Fait | Connexion SSH par clé sur SOC-SRV ; compte aya sans privilège root sur PC-CLINIQUE |
| 3 | Configuration sécurisée des pare-feu (liste blanche, règle de refus final journalisée) | CIS Control 4 / DNSSI | Fait | preuves/J6/ (flux autorisé, flux refusé, log de blocage) |
| 4 | Détection d'intrusion réseau (IDS/IPS) | CIS Control 10 / 13 | Fait | Suricata sur FW-SIEGE, preuves/J7/ et preuves/J16/ |
| 5 | Journalisation centralisée et conservation des journaux | CIS Control 8 | Fait | Wazuh (SIEM), preuves/J12/ |
| 6 | Gestion et réponse aux incidents de sécurité | CIS Control 17 / DNSSI | Fait | Réponse active automatique (firewall-drop), fiche d'incident S2 (docs/fiche-incident-S2.md) |
| 7 | Chiffrement des communications inter-sites | CIS Control 3 | Fait | Tunnel IPsec IKEv2 AES-256-GCM, preuves/J5/ |
| 8 | Sauvegarde des configurations critiques | CIS Control 11 | Partiel | Exports XML des pare-feu dans configs/ (sans secrets) |

## Résultat

**7 contrôles sur 8 pleinement respectés**, 1 partiellement (sauvegarde), ce qui dépasse l'objectif de 6/8 fixé par le cahier des charges.
