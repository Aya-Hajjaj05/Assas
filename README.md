# Assas
ASSAS, mini-SOC et défense en profondeur d’un groupe de cliniques
# ASSAS — Mini-SOC et défense en profondeur pour un réseau de santé multi-sites

Projet pédagogique réalisé dans le cadre du module « + Security » — ENSA Kénitra,
filière Réseaux et Systèmes de Télécommunications, option Cybersécurité.

## Contexte et problématique

Les établissements de santé sont une cible privilégiée des cyberattaques : un
dossier médical se revend cher et une clinique bloquée ne peut plus soigner.
Au Maroc, la DGSSI a recensé 879 cyberattaques en 2025, et la loi n°09-08
classe les données de santé comme sensibles.

Ce projet reproduit le réseau d'un groupe fictif de deux sites, **Nakhla
Santé** (siège Rabat-Agdal + clinique Salé), et répond à la question :
comment protéger, avec des outils gratuits, le réseau de deux sites, détecter
les attaques courantes, centraliser les événements, expliquer les alertes et
y répondre — tout en le démontrant par des tests réels ?

## Architecture

- **FW-SIEGE** / **FW-CLINIQUE** : pare-feu pfSense CE 2.9.2, reliés par un
  tunnel VPN IPsec IKEv2 (AES-256-GCM), filtrage en liste blanche
- **Suricata** : IDS/IPS sur FW-SIEGE (règles Emerging Threats Open)
- **PC-CLINIQUE** : Debian 12, poste supervisé (agent Wazuh, rsyslog, iptables)
- **KALI-01** : machine d'attaque (Nmap, Hydra)
- **SOC-SRV** : serveur Ubuntu 22.04 sur Microsoft Azure, hébergeant en
  Docker le SIEM **Wazuh** et l'assistant IA local **Ollama** (qwen3:1.7b),
  qui explique les alertes en français

## Structure du dépôt

```
configs/    → exports de configuration pfSense, ossec.conf, local_rules.xml
docker/     → docker-compose.yml et fichiers de déploiement Wazuh/Ollama
docs/       → documentation du projet (politique de sécurité, tableau des
              risques, liste des contrôles, fiches d'incident, journal, etc.)
preuves/    → captures d'écran et journaux des tests de validation
scripts/    → scripts utilisés (intégration IA, scripts de test)
```

⚠️ Aucun secret (mot de passe, clé privée, clé prépartagée VPN) n'est présent
dans ce dépôt. Les fichiers de configuration ont été nettoyés avant publication.

## Scénarios de test (MITRE ATT&CK)

| Scénario | Technique MITRE | Outil  | Détection        | Réponse                     |
|----------|-----------------|--------|------------------|------------------------------|
| S1       | T1046 (Network Service Discovery) | Nmap  | Suricata → Wazuh | Blocage de l'adresse source |
| S2       | T1110.001 (Brute Force) | Hydra | Agent Wazuh (SSH)| Blocage iptables 10 min, déblocage auto |

Chaque scénario a été exécuté 3 fois ; tous les passages ont été détectés et
bloqués, avec un délai de détection de 8 à 20 secondes. Voir `docs/rapport-tests-scenarios.md`
et `preuves/` pour le détail.

## Avertissement

Ce dépôt documente un **laboratoire pédagogique** isolé. Aucune donnée réelle
de patient n'est utilisée ; l'environnement ne doit pas être reproduit tel
quel sur un système de production.

## Auteur

**Aya Hajjaj** — ENSA Kénitra, Réseaux et Systèmes de Télécommunications,
option Cybersécurité
Encadrante : Pr. KISSI
Année universitaire 2025–2026
