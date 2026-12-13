# Fiche d'incident — Scénario S2 : force brute SSH

## 1. Identification
- Date de détection : 13/12/2026, 18:00:54 (heure Wazuh)
- Système concerné : PC-CLINIQUE (10.21.10.10)
- Source de l'attaque : 10.21.10.50 (Kali, réseau interne clinique)
- Détecté par : Wazuh, règle 5763 (sshd: brute force trying to get access to the system)

## 2. Description
Plusieurs tentatives de connexion SSH ont été effectuées vers PC-CLINIQUE avec
le compte « aya », en utilisant un dictionnaire de mots de passe (hydra, 200 mots
de passe testés). L'activité correspond à la technique MITRE ATT&CK T1110.001
(Brute Force : Password Guessing), tactique Credential Access.

## 3. Impact
- Gravité : élevée (niveau Wazuh 10-12)
- Aucun mot de passe compromis : aucune tentative n'a abouti
- Aucune donnée affectée (environnement de laboratoire, données fictives)

## 4. Détection et réponse
- Délai entre l'attaque et la première alerte : 3 à 8 secondes (3 passages testés)
- Réponse automatique : blocage de l'adresse source (firewall-drop, iptables)
  pendant 10 minutes (600 secondes), sans intervention humaine
- L'assistant IA (Ollama, qwen3:1.7b) a fourni une explication en français
  dans les 10 à 15 secondes suivant l'alerte, jugée correcte sur les 3 essais

## 5. Actions correctives
- Vérifier qu'aucun autre compte n'a été ciblé
- Confirmer que le mot de passe d'« aya » n'est pas dans une liste de mots de
  passe courants (déjà vérifié avant le test)
- Revoir la politique de mots de passe si nécessaire

## 6. Clôture
- Incident simulé dans le cadre du projet ASSAS (Purple Team)
- Blocage levé automatiquement après 10 minutes, accès SSH redevenu normal
- Aucune action supplémentaire requise (environnement de test)
