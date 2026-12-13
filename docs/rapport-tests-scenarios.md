# Rapport de tests — Scénarios S1 et S2

| Passage | Heure d'attaque (PC) | Heure 1re alerte (corrigée) | Délai | Bloqué ? | Explication IA |
|---|---|---|---|---|---|
| S2-1 | 18:00:47 | 18:00:54 | ≈ 7 s | oui | correcte |
| S2-2 | 18:13:42 | 18:13:50 | ≈ 8 s | oui | correcte |
| S2-3 | 18:59:15 | 18:59:18 | ≈ 3 s | oui | correcte |
| S1-1 | 19:16:13 | 19:16:32 | ≈ 19 s | oui* | correcte |
| S1-2 | 19:25:04 | 19:25:12 | ≈ 8 s | oui* | correcte |
| S1-3 | 19:38:44 | 19:39:00 | ≈ 16 s | oui* | correcte |

*Blocage confirmé par capture `preuves/J16/J16_S1-x_blocage.png` (Suricata > Blocks).

## Indicateurs (cahier des charges, section 11.2)

| Indicateur | Cible | Résultat |
|---|---|---|
| Scénarios détectés et bloqués | 2/2 (3 passages chacun) | 6/6 |
| Scénarios bloqués automatiquement | 2/2 | 2/2 |
| Délai attaque → alerte | < 1 min | 3 à 19 s |
| Explications IA correctes | ≥ 4/6 | 6/6 |
| Sites reliés par VPN | 2/2 | 2/2 |

## Note sur le décalage horaire
Un décalage fixe d'environ 1 heure a été observé entre l'horloge de pfSense/Wazuh (UTC) et celle du PC Windows (UTC+1). Les heures d'alerte ci-dessus sont corrigées de ce décalage pour permettre le calcul du délai réel.
