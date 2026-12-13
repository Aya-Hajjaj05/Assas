# Journal de bord ASSAS
J1 (21/11) : réseaux VMware créés (VMnet2 10.20.10.0/24, VMnet3 10.21.10.0/24, VMnet8 198.51.100.0/24) ; pfSense installé et configuré (FW-SIEGE : WAN 198.51.100.10, LAN 10.20.10.1) ; assistant terminé, ping 1.1.1.1 OK ; kali installé.
Problèmes : la VM déplacée hors de OneDrive a perdu un fichier de snapshot ; réparée en pointant le .vmx vers le disque de base. Leçon : garder les VM dans C:\VM, éviter les snapshots en cascade.
J2(23/11) : compte d'azure activée avec l'obtention de l'abonnement qui offre 100$ pour 1 an.
Trouver la région qui va marché pour moi et perdre un jour dans la recherche de la zone qui marchera pour moi avec mon abonnement ; trouvée en shell d'azure. Leçon : shell des sites aide pour résoudre les problèmes.
J3(25/11) : Kali en 198.51.100.66, ping et nmap vers FW-SIEGE OK ; règle temporaire ICMP à supprimer au J6.
J4(26/11) : Debian installé.
J5(27/11) : FW-CLINIQUE configurée (WAN, LAN, hostname, DNS), sortie Internet vérifiée.
Problèmes : adaptateur Windows VMnet3 en .1 (conflit, corrigé en .2) ; passerelle saisie en 192.51.100.2 au lieu de 198.51.100.2 (corrigée) ; clavier de la console en QWERTY.
J6(30/11) J4: Génération de la clé partagée ; Bitwarden installé pour la gestion des mots de passe de comme de PSK(Pre-Shared Key) ; FW-SIEGE : phase 1 et phase 2 & FW-clinique : phase 1 et phase 2 configurées ; Règles IPsec établi ; connection établi entre les deux pare-feu.
Problèmes : mot de passe de pfsense oublié ; réparée à travers la console en tappant 3 et actualiser le mot de passe.
J7(02/12) J5: ping PC-CLINIQUE vers 10.20.10.1 à travers le tunnel (0 % de perte), traceroute en 2 sauts (10.21.10.1 puis 10.20.10.1), capture du trafic ESP sur le WAN (2 SPI, seq 1 à 5, aucun ICMP lisible), compteurs IPsec relevés, configurations exportées.
J8(03/11) J6: alias, matrice des flux sur FW-CLINIQUE (règles 1 à 7 + NTP), flux autorisés testés (ping et HTTPS siège, web), flux interdit bloqué et journalisé (nc port 4444, règle « Refus final »).
 J9(05/12) J7: Suricata installé sur FW-SIEGE (interface WAN, Legacy Mode, Block Offenders, Kill States, Which IP to Block = SRC, pass list ASSAS_PASS basée sur l'alias PASSLIST, règles ET Open emerging-scan) ; Test nmap depuis Kali (198.51.100.66) vers FW-SIEGE : alerte Suricata et blocage de Kali.
Problèmes : RAM de FW-SIEGE passée de 1 à 2 Go ; règles ET Open à télécharger avant de pouvoir choisir les catégories ; Which IP to Block sur BOTH corrigé en SRC ; pass list non assignée au départ (default) corrigée en ASSAS_PASS ; Kill States décoché corrigé;NTP bloqué (autorisé ensuite).
J10(06/12) J8: matrice appliquée sur les deux sites ; tunnel retesté ; NSG limité à mon IP ; Docker installé, alias SOC_SRV mis à jour ; VM arrêtée.
10 (06/12) J9 : Ollama en conteneur sur SOC-SRV ; qwen3:4b mesuré à 90 s puis 67 s (> 60 s), remplacé par qwen3:1.7b (15,6 s au chargement, 0,6 s ensuite sur un prompt court). Explication en français testée sur une alerte SSH simulée.
Problèmes : SOC-SRV en B4as v2 (burstable) ; IP de la box changée (NSG à mettre à jour) ; connexion SSH coupée (Connection reset).
J11 (07/12) J10:politique de sécurité rédigée.
J12 (08/12) J11: Wazuh 4.14 déployé en Docker (single-node) sur SOC-SRV, certificats générés, tableau de bord ouvert par tunnel SSH, port 514/udp vérifié
J13 (11/12) J12:réception syslog activée dans Wazuh (UDP 514), règle locale 100200 pour Suricata testée avec wazuh-logtest (T1046, niveau 10) ; réception syslog activée dans Wazuh, règle locale 100200 testée ; alertes Suricata de FW-SIEGE reçues dans Wazuh avec T1046 (level 10).
Problèmes : regex de la règle rejetée par Wazuh (erreur 5107), règle simplifiée sur le mot « suricata » ; éditeur web refusait l'enregistrement, fichier écrit depuis la VM ; regex de la règle rejetée (erreur 5107), règle simplifiée sur le mot « suricata » ; règle NSG Syslog avec le mauvais port (330 au lieu de 514), corrigée ; éditeur web refusant l'enregistrement, fichier écrit depuis la VM.
J14 (12/12) J13:agent Wazuh actif sur PC-CLINIQUE, réponse active configurée (firewall-drop, 600s), hydra depuis Kali (10.21.10.50) détecté par Wazuh (règle 5763, T1110 Brute Force), adresse bloquée automatiquement puis débloquée après 10 minutes.
Problèmes : interface réseau interne de Kali (eth1) non configurée au départ, corrigée avec nmcli ; premiers tests de blocage avec la mauvaise source (10.21.10.2, mon PC) avant correction.
J15 (13/12) J14:script custom-ollama.py créé et installé dans le conteneur du gestionnaire Wazuh (/var/ossec/integrations/), intégration déclarée dans wazuh_manager.conf (rule_id 100200,5712,5763, hook vers Ollama sur 172.16.0.4:11434), règle d'affichage 100100 ajoutée dans local_rules.xml. Testé avec succès sur une alerte Suricata (scan) et une alerte SSH (force brute) : explications en français générées par qwen3:1.7b.
Problèmes : ajout du bloc XML dans local_rules.xml échoué une première fois avec docker exec (manque de l'option -i pour transmettre l'entrée standard au conteneur), corrigé.
J15 (13/12) J16:les 2 scénarios (S1 balayage de ports, S2 force brute SSH) menés chacun 3 fois depuis Kali. Les 6 passages ont été détectés par Suricata/Wazuh, avec blocage automatique (réponse active firewall-drop pour S2, blocage Suricata pour S1) et explication de l'assistant IA pour chacun. Les 6 explications ont été jugées correctes. Délai entre l'attaque et la première alerte : entre 3 et 19 secondes, bien sous l'objectif d'une minute.
Problèmes : décalage d'horloge d'environ 1 heure entre pfSense/Wazuh (UTC) et le PC Windows (UTC+1), corrigé manuellement pour le calcul des délais ; interface réseau interne de Kali non configurée au départ (J13), déjà résolue.
J15 (13/12) J15:tableau des risques et liste des 8 contrôles rédigés (docs/tableau-risques.md, docs/liste-controles.md). Politique de sécurité (J10) et fiche d'incident S2 (J16) déjà en place.


