---
titre: Robotique, électronique et DIY
---

Fil rouge de la semaine : **un cerveau (Raspberry Pi) qui réfléchit, un microcontrôleur (ESP32) qui agit**. C'est l'architecture à retenir pour un premier robot piloté par IA.

### SamuRoid : un humanoïde open source à 22 degrés de liberté sur Raspberry Pi 4
- **Type** : pratique
- **Confiance** : secondaire
- **Source** : [Hackster.io — Make Your Own Humanoid Robot](https://www.hackster.io/news/make-your-own-humanoid-robot-876eed33c780) · [CNX Software](https://www.cnx-software.com/news/opencv/)

2,3 kg, ROS et IA incarnée. Un projet hackaday associé rapporte même un framework d'agent exécuté sur le Pi 4B.

### Piloter un humanoïde ESP32 via un serveur MCP
- **Type** : pratique
- **Confiance** : secondaire
- **Source** : [Controlling a Humanoid Robot via MCP Server & ESP32](https://wpnews.pro/news/controlling-a-humanoid-robot-via-mcp-server-esp32-ai-native-locomotive-control)

Le modèle n'écrit pas dans les broches : il appelle des outils typés (« avance », « tourne »). L'intérêt est la sécurité : le serveur MCP borne ce que l'IA peut demander au matériel.

### FOFOCA : robot domestique de référence d'Espressif, sans cloud
- **Type** : pratique
- **Confiance** : primaire
- **Source** : [Espressif Developer Portal — Building FOFOCA](https://developer.espressif.com/blog/2026/05/fofoca-esp32-ai-robot/)

Pi 5 comme cerveau, ESP32 pour les moteurs, serveur local avec Nemotron Nano 8B. Article de mai, toujours une excellente architecture de départ.

### InMoov + IA conversationnelle : Pi pour la parole, ESP32 et PCA9685 pour les servos
- **Type** : pratique
- **Confiance** : secondaire
- **Source** : [GitHub — InMoov_AI_Humanoid](https://github.com/varsha1290/InMoov_AI_Humanoid)

Un schéma de câblage et de logiciel à étudier pour un projet de bras ou de tête animée.

### ESP32-S3 ou Raspberry Pi 5 : quelle dose d'IA embarquée suffit ?
- **Type** : pratique
- **Confiance** : secondaire
- **Source** : [Circuit Rocks](https://blog.circuit.rocks/esp32-s3-vs-raspberry-pi-5-how-much-edge-ai-is-enough)

Un petit classifieur d'images tient sur ESP32-S3 ; dès que le modèle grossit, le Pi 5 avec son kit IA prend le relais.
