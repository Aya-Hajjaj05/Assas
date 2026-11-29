# Plan d'adressage ASSAS (état au J3)

| Réseau | Plage | Remarque |
|---|---|---|
| « Internet » émulé (VMnet8, NAT) | 198.51.100.0/24 | Passerelle NAT VMware : .2 |
| LAN siège (VMnet2) | 10.20.10.0/24 | Host-only, sans DHCP |
| LAN clinique (VMnet3) | 10.21.10.0/24 | Host-only, sans DHCP |
| Azure (à compléter au J8) | 10.50.0.0/16 | SOC-SRV |

| Machine / interface | Adresse | Passerelle | DNS | État |
|---|---|---|---|---|
| Windows, adaptateur VMnet8 | 198.51.100.1/24 | – | – | fait |
| Windows, adaptateur VMnet2 | 10.20.10.2/24 | – | – | fait |
| Windows, adaptateur VMnet3 | 10.21.10.2/24 | – | – | fait |
| FW-SIEGE WAN | 198.51.100.10/24 | 198.51.100.2 | 1.1.1.1 | fait |
| FW-SIEGE LAN | 10.20.10.1/24 | – | – | fait |
| FW-CLINIQUE WAN | 198.51.100.20/24 | 198.51.100.2 | 1.1.1.1 | fait |
| FW-CLINIQUE LAN | 10.21.10.1/24 | – | – | fait |
| PC-CLINIQUE (ens33) | 10.21.10.10/24 | 10.21.10.1 | 1.1.1.1 | fait |
| KALI-01 externe | 198.51.100.66/24 | 198.51.100.2 | 1.1.1.1 | fait |
| KALI-01 interne | 10.21.10.50/24 | – | – | prévu (S2) |
| SOC-SRV (Azure) | 10.50.0.0/16 | – | – | prévu (J8) |
