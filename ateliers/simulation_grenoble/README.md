# Atelier Simulation — Plan de vol au-dessus de Grenoble

## Objectif

Avant de faire voler un vrai drone, les ingénieurs testent toujours leurs missions dans un **simulateur**.
Votre mission aujourd'hui : **concevoir un plan de vol qui survole plusieurs lieux célèbres de Grenoble**, l'envoyer à un drone simulé et **suivre son vol en direct sur la carte**.

Vous allez utiliser deux outils du monde réel :

- **ArduPilot SITL** (*Software In The Loop*) : un vrai logiciel d'autopilote open-source qui tourne sur votre PC avec des capteurs simulés (GPS, boussole, altimètre, batterie).
- **QGroundControl** : une station sol (*Ground Control Station* ou GCS) utilisée pour préparer des missions et piloter des drones sur le terrain.

## 1. Installer et lancer le simulateur (1 fois)

Ouvrir un terminal et créer un dossier de travail `~/simu_drone` :

```bash
mkdir -p ~/simu_drone && cd ~/simu_drone
```

Télécharger le simulateur d'autopilote (`arducopter`), sa configuration et la station sol (`QGroundControl`) :

```bash
curl -L -o arducopter https://firmware.ardupilot.org/Copter/stable/SITL_x86_64_linux_gnu/arducopter
curl -L -o copter.parm https://raw.githubusercontent.com/ArduPilot/ArduPilot/master/Tools/autotest/default_params/copter.parm
curl -L -o QGroundControl.AppImage https://d176tv9ibo4jno.cloudfront.net/latest/QGroundControl-x86_64.AppImage
chmod +x arducopter QGroundControl.AppImage
```

Créer un petit fichier `no_rc.parm` pour autoriser le décollage sans radiocommande physique :

```bash
printf "FS_THR_ENABLE 0\nARMING_CHECK 0\n" > no_rc.parm
```

Lancer le drone simulé (posé au **Parc Paul-Mistral** à Grenoble) :

```bash
./arducopter --model quad --home 45.1846,5.7367,215,0 --defaults copter.parm,no_rc.parm --serial0 udpclient:127.0.0.1:14550
```

Dans un **deuxième terminal**, lancer QGroundControl :

```bash
cd ~/simu_drone && ./QGroundControl.AppImage
```

*(Si Ubuntu affiche une erreur FUSE au lancement de `QGroundControl.AppImage`, lancer `./QGroundControl.AppImage --appimage-extract-and-run`.)*

Au bout de quelques secondes, le drone doit apparaître sur la carte de Grenoble !

## 2. Chercher vos points de passage sur Google Maps

Ouvrir **Google Maps** dans votre navigateur et choisir **4 à 5 endroits connus de Grenoble** à survoler en boucle (par exemple : *Tour Perret, Gare de Grenoble, Bastille, Presqu'île scientifique, Stade des Alpes, Musée de Grenoble…*).

Pour chaque lieu :

1. Faire un **clic droit** exactement sur l'endroit voulu sur la carte.
2. Cliquer sur les deux nombres tout en haut du menu (par exemple `45.19874, 5.72483`) : cela copie automatiquement la **latitude** et la **longitude** dans le presse-papiers.
3. Noter vos points dans un tableau (sur papier ou dans un fichier texte) dans l'ordre du vol.

> **Attention à l'ordre :** le premier nombre (par exemple `45.18...`) est la **latitude** (Nord/Sud) et le second (par exemple `5.72...`) est la **longitude** (Est/Ouest).

## 3. Créer le plan de vol dans QGroundControl

1. Dans QGroundControl, cliquer sur l'icône **Plan** (en haut à gauche, icône feuille/itinéraire).
2. Ajouter les étapes de la mission dans l'ordre :
   - **Décollage (`Takeoff`)** : cliquer sur **Takeoff** dans la barre de gauche puis cliquer sur la carte près du point de départ (Parc Paul-Mistral), altitude `50 m`.
   - **Points de passage (`Waypoint`)** : cliquer sur **Waypoint** puis cliquer n'importe où sur la carte pour créer un point. Dans le panneau à droite, **coller la Latitude et la Longitude** relevées sur Google Maps et régler l'altitude (ex. `60 m` ou `100 m`). Répéter pour chacun de vos 4–5 lieux !
   - **Retour maison (`Return`)** : cliquer sur **Return** pour que le drone revienne automatiquement atterrir à son point de départ en fin de tour.
3. Cliquer sur **Upload Required** (en haut) pour envoyer la mission au drone simulé.

## 4. Faire voler le drone et observer en direct

1. Basculer sur la vue **Fly** (icône avion en papier en haut à gauche).
2. Attendre que le statut en haut indique **Ready To Fly** (une dizaine de secondes après le démarrage du simulateur).
3. Lancer la mission (bouton/glissière **Start Mission** en bas ou à gauche, puis confirmer).
4. Observer le vol en direct :
   - Suivre la trajectoire sur la carte satellite.
   - Regarder les instruments (altitude, vitesse horizontale, distance au point suivant, niveau de batterie).

## 5. Défis bonus (esprit ingénieur tests)

Une fois le premier vol réussi, essayez ces 3 expériences :

1. **Le piège de la Bastille (altitude relative vs altitude réelle) :**
   Dans QGroundControl, les altitudes par défaut sont mesurées **par rapport au point de décollage** (Parc Paul-Mistral, à `215 m` au-dessus de la mer).
   Or le fort de la Bastille culmine à environ `475 m` ! Que se passe-t-il si votre point « Bastille » est réglé à `50 m` ? À quelle altitude faut-il passer pour la survoler en sécurité ?
2. **Lien avec votre Kata Python (`autonomie_drone`) :**
   Relever la **distance totale** de votre mission (affichée dans QGroundControl) et la **vitesse de croisière** du drone. Combien de temps le vol devrait-il durer en théorie ? Vérifier avec le chronomètre réel !
3. **Simulation d'incident (Return To Launch) :**
   En plein milieu du vol, cliquer sur **RTL** (*Return To Launch*) dans QGroundControl : comment réagit le drone ? Pourquoi cette fonction est-elle indispensable sur un vrai drone ?
