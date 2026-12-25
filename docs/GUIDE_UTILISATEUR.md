# mSILENCE : guide d'utilisation

mSILENCE est un pare-feu par application pour Mac. Vous dressez la liste des applications qui ne doivent plus se connecter, et un filtre réseau les coupe. Version décrite : 1.0.1.

## Installer

1. Il faut macOS 14 ou plus récent (Apple Silicon ou Intel).
2. Téléchargez `mSILENCE.zip` depuis la page [Releases](https://github.com/starbudweiser/mSILENCE/releases/latest), décompressez-le et placez mSILENCE.app dans `/Applications`. macOS n'active une extension système que depuis ce dossier.
3. Ouvrez l'appli et cliquez sur **Installer le filtre réseau**.
4. Activez mSILENCE dans Réglages Système › Général › Ouverture et extensions › Extensions réseau.

![Premier lancement, filtre non installé](img/empty-fr.png)

À la première ouverture, mSILENCE reprend la liste des applications bloquées dans Radio Silence, si elle existe. Sa licence et ses autres réglages ne sont pas importés, et rien n'y est modifié.

## Bloquer une application

![Liste des applications bloquées](img/blocked-fr.png)

- **Ajouter une application…** ou glisser-déposer sur la liste.
- L'interrupteur d'une ligne suspend le blocage de cette application sans la retirer.
- **Supprimer** la retire de la liste.
- L'interrupteur **Pare-feu**, en haut à droite, suspend tout le blocage et garde la liste.

### Ce qui est coupé

- Les nouvelles connexions sortantes (TCP et UDP) de l'application, de ses helpers et de ses processus enfants.
- Le réseau local (NAS, imprimante) est coupé aussi. Les échanges du Mac avec lui-même restent permis.
- Les connexions entrantes ne sont pas filtrées.
- Une connexion ouverte avant le blocage n'est pas réexaminée : quittez puis relancez l'application.

Le filtre reste actif quand mSILENCE est fermé, sans fenêtre, sans notification et sans icône dans la barre des menus.

## Le moniteur

![Moniteur réseau, données d'exemple](img/monitor-fr.png)

Une ligne par application : dernière destination, nombre de connexions, nombre de connexions coupées. **Bloquer** ajoute l'application à la liste, **Débloquer** coupe son interrupteur. L'écran se met à jour toutes les deux secondes. Le journal (environ 1 500 connexions au plus) reste en mémoire sur le Mac.

## Réglages

![Réglages](img/settings-fr.png)

- **Désactiver le filtre réseau** arrête le filtrage ; l'extension reste installée.
- **Installer automatiquement les mises à jour** : cochée, l'appli cherche une nouvelle version au plus une fois par jour. Quand elle n'est pas au premier plan, elle l'installe toute seule et se relance sans prendre le focus ; si vous êtes en train de vous en servir, elle vous la propose.
- **Rechercher les mises à jour…** est aussi dans le menu de l'appli.

L'interface existe en français, anglais, espagnol et italien, selon la langue du système.

## En cas de problème

| Symptôme | À faire |
| --- | --- |
| « Autorisation requise » | Activez mSILENCE dans Réglages Système, rubrique Extensions réseau. |
| Le filtre ne démarre pas | Vérifiez que l'appli est dans `/Applications`, puis relancez l'installation. |
| Une appli bloquée se connecte encore | Vérifiez l'interrupteur général et celui de l'appli, puis relancez-la. |
| Moniteur vide | Le filtre doit être actif ; les lignes apparaissent quand une appli se connecte. |
| Désinstaller | Désactivez le filtre dans Réglages, puis mettez l'appli à la corbeille. |

La liste est enregistrée dans `~/Library/Application Support/mSILENCE/rules.json`.

Licence MIT, © 2026 Starbudweiser. Fourni en l'état, sans garantie.
