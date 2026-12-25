"""mSILENCE, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User Guide"), "cover-guide.jpg")
d.cover(("Installer le filtre réseau, bloquer des applications, lire le moniteur et régler mSILENCE.",
         "Install the network filter, block applications, read the monitor and set up mSILENCE."))
d.toc()

# 1
d.opener("1", ("Installation et premier lancement", "Installation and first launch"),
         ("Placer l'appli au bon endroit et autoriser le filtre réseau, une seule fois.",
          "Put the app in the right place and approve the network filter, once."),
         "install.jpg", ("Installation", "Installation"))

d.add(title(("Installation", "Installation"), ("Avant de commencer", "Before you start")) +
      steps([("Il faut <b>macOS 14 ou plus récent</b>, sur un Mac Apple Silicon ou Intel.",
              "You need <b>macOS 14 or later</b>, on an Apple Silicon or Intel Mac."),
             ("Téléchargez <code>mSILENCE.zip</code> depuis la page Releases du dépôt, décompressez-le et placez mSILENCE.app dans <code>/Applications</code>. macOS n'active une extension système que depuis ce dossier.",
              "Download <code>mSILENCE.zip</code> from the repository's Releases page, unzip it and move mSILENCE.app to <code>/Applications</code>. macOS only activates a system extension from that folder."),
             ("Ouvrez l'appli et cliquez sur <b>Installer le filtre réseau</b>.",
              "Open the app and click <b>Install the network filter</b>."),
             ("Dans <i>Réglages Système › Général › Ouverture et extensions › Extensions réseau</i>, activez mSILENCE. Le bouton <b>Ouvrir Réglages Système</b> vous y mène.",
              "In <i>System Settings › General › Login Items & Extensions › Network Extensions</i>, turn on mSILENCE. The <b>Open System Settings</b> button takes you there.")]) +
      shot("empty", ("Au premier lancement, tant que le filtre n'est pas installé, un encadré rappelle que rien n'est bloqué.",
                     "On first launch, until the filter is installed, a banner reminds you that nothing is blocked."), width="78%"),
      ("Installation", "Installation"))

d.add(title(("Installation", "Installation"), ("L'état du pare-feu", "Firewall status")) +
      table((["Voyant en haut à droite", "Ce que cela veut dire"], ["Indicator at the top right", "What it means"]),
            [(["Pare-feu actif", "Le filtre tourne et la liste est appliquée."], ["Firewall on", "The filter is running and the list is applied."]),
             (["Pare-feu désactivé", "Le filtre tourne, mais l'interrupteur général est coupé : rien n'est bloqué, la liste est conservée."], ["Firewall paused", "The filter is running but the main switch is off: nothing is blocked, the list is kept."]),
             (["Pare-feu inactif", "Le filtre n'est pas installé ou a été désactivé."], ["Firewall off", "The filter is not installed or has been turned off."]),
             (["Installation…", "L'installation est en cours."], ["Installing…", "Installation is in progress."]),
             (["Autorisation requise", "macOS attend votre accord dans Réglages Système."], ["Approval needed", "macOS is waiting for your approval in System Settings."]),
             (["Erreur", "Le filtre n'a pas démarré. Le message de macOS s'affiche dans un encadré."], ["Error", "The filter did not start. The message from macOS is shown in a banner."])]) +
      h3(("Si vous utilisiez Radio Silence", "If you used Radio Silence")) +
      text("À la première ouverture, mSILENCE reprend la liste des applications bloquées dans Radio Silence, si elle existe. Sa licence et ses autres réglages ne sont pas lus, et rien n'y est modifié. Cet import n'a lieu qu'une fois.",
           "On first launch, mSILENCE brings in the list of applications blocked in Radio Silence, if there is one. Its license and other settings are not imported, and nothing in it is changed. This import happens only once."),
      ("Installation", "Installation"))

# 2
d.opener("2", ("Bloquer une application", "Blocking an application"),
         ("La liste des applications qui n'ont plus le droit de sortir sur le réseau.",
          "The list of applications that may no longer go out on the network."),
         "block.jpg", ("Applications", "Applications"), right=True)

d.add(title(("Applications", "Applications"), ("La liste", "The list")) +
      shot_marked("blocked", [(98.6, 4), (18.5, 13.5), (73.5, 16), (23.5, 38.8), (83.5, 38.8), (77, 94.5)],
            [("Interrupteur général « Pare-feu » : coupé, plus rien n'est bloqué et la liste reste en place.", "Main “Firewall” switch: off, nothing is blocked and the list stays."),
             ("Les trois écrans : Applications, Moniteur et Réglages.", "The three screens: Applications, Monitor and Settings."),
             ("<b>Ajouter une application…</b> ouvre <code>/Applications</code> ; plusieurs choix possibles. Le glisser-déposer sur la liste marche aussi.", "<b>Add an application…</b> opens <code>/Applications</code>; you can pick several. Dragging an app onto the list works too."),
             ("Interrupteur de l'appli : désactivée, elle reste dans la liste mais n'est plus bloquée.", "Per-app switch: when off, the app stays in the list but is no longer blocked."),
             ("<b>Supprimer</b> la retire de la liste.", "<b>Delete</b> removes it from the list."),
             ("Nombre d'applications dans la liste, interrupteurs coupés compris.", "Number of applications in the list, including those switched off.")]),
      ("Applications", "Applications"))

d.add(title(("Applications", "Applications"), ("Ce qui est coupé", "What gets cut")) +
      table((["Cas", "Comportement"], ["Case", "Behavior"]),
            [(["L'appli bloquée", "Ses nouvelles connexions sortantes sont coupées, en TCP comme en UDP."], ["The blocked app", "Its new outgoing connections are dropped, TCP and UDP alike."]),
             (["Ses helpers et processus enfants", "Bloqués avec elle."], ["Its helpers and child processes", "Blocked with it."]),
             (["Échanges avec ce Mac (localhost)", "Toujours permis."], ["Traffic to this Mac (localhost)", "Always allowed."]),
             (["Réseau local (NAS, imprimante)", "Coupé aussi pour une appli bloquée."], ["Local network (NAS, printer)", "Also cut for a blocked app."]),
             (["Connexions entrantes", "Non filtrées : mSILENCE agit sur les connexions sortantes."], ["Incoming connections", "Not filtered: mSILENCE acts on outgoing connections."]),
             (["Appli introuvable", "La ligne indique « Introuvable sur ce Mac »."], ["Missing app", "The row says “Not found on this Mac”."])]) +
      note(("Une connexion déjà ouverte avant le blocage n'est pas réexaminée. Quittez puis relancez l'application pour repartir de zéro.",
            "A connection opened before you blocked the app is not checked again. Quit and reopen the application to start clean.")) +
      text("Le filtre continue de tourner quand mSILENCE est fermé, sans fenêtre, sans notification et sans icône dans la barre des menus. Fermer la fenêtre quitte l'appli, pas le filtre.",
           "The filter keeps running when mSILENCE is closed, with no window, no notification and no menu bar icon. Closing the window quits the app, not the filter."),
      ("Applications", "Applications"))

# 3
d.opener("3", ("Le moniteur réseau", "The network monitor"),
         ("Voir qui se connecte, et bloquer en un clic.",
          "See who is connecting, and block with one click."),
         "monitor.jpg", ("Moniteur", "Monitor"))

d.add(title(("Moniteur", "Monitor"), ("Les connexions par application", "Connections by application")) +
      shot("monitor", ("Données d'exemple. Une ligne par application, la plus récente en haut.", "Sample data. One row per application, the most recent first."), width="90%") +
      bullets([("Chaque ligne donne la dernière destination (adresse, port, TCP ou UDP), le nombre de connexions et, en rouge, le nombre de connexions coupées.", "Each row shows the latest destination (address, port, TCP or UDP), the number of connections and, in red, how many were cut."),
               ("<b>Bloquer</b> ajoute l'application à la liste. <b>Débloquer</b> coupe son interrupteur sans la retirer.", "<b>Block</b> adds the application to the list. <b>Unblock</b> turns its switch off without removing it."),
               ("L'écran se met à jour toutes les deux secondes. Les échanges avec ce Mac n'y figurent pas.", "The screen refreshes every two seconds. Traffic to this Mac is not listed."),
               ("Le journal reste en mémoire sur le Mac et garde au plus environ 1\u00a0500 connexions. Il n'est pas écrit sur le disque.", "The log is kept in memory on the Mac and holds at most about 1,500 connections. It is not written to disk.")]),
      ("Moniteur", "Monitor"))

# 4
d.chapter("4", ("Réglages et mises à jour", "Settings and updates"))
d.add(title(("Réglages", "Settings"), ("Filtre et mises à jour", "Filter and updates")) +
      shot("settings", ("L'écran Réglages.", "The Settings screen."), width="80%") +
      table((["Réglage", "Effet"], ["Setting", "Effect"]),
            [(["Désactiver le filtre réseau", "Arrête le filtrage. L'extension reste installée."], ["Turn the network filter off", "Stops filtering. The extension stays installed."]),
             (["Installer automatiquement les mises à jour", "Cochée : recherche au plus une fois par jour. Hors premier plan, l'appli installe et se relance sans prendre le focus ; sinon elle propose."], ["Install updates automatically", "When checked: looks at most once a day. In the background, installs and relaunches without taking focus; otherwise offers it."]),
             (["Rechercher les mises à jour…", "Recherche immédiate, aussi dans le menu de l'appli."], ["Check for Updates…", "Checks right away; also in the app menu."])]),
      ("Réglages", "Settings"))

d.chapter("5", ("En cas de problème", "Troubleshooting"))
d.add(title(("Aide", "Help"), ("En cas de problème", "Troubleshooting")) +
      table((["Symptôme", "À faire"], ["Symptom", "What to do"]),
            [(["« Autorisation requise »", "Activez mSILENCE dans Réglages Système, rubrique Extensions réseau."], ["“Approval needed”", "Turn mSILENCE on in System Settings, under Network Extensions."]),
             (["Le filtre ne démarre pas", "Vérifiez que l'appli est bien dans <code>/Applications</code>, puis relancez l'installation."], ["The filter does not start", "Check that the app is in <code>/Applications</code>, then run the installation again."]),
             (["Une appli bloquée se connecte encore", "Vérifiez l'interrupteur général et celui de l'appli, puis relancez-la."], ["A blocked app still connects", "Check the main switch and the app's switch, then reopen the app."]),
             (["Moniteur vide", "Le filtre doit être actif. Les lignes apparaissent dès qu'une appli se connecte."], ["Empty monitor", "The filter must be on. Rows appear as soon as an app connects."]),
             (["Désinstaller", "Désactivez d'abord le filtre dans Réglages, puis mettez l'appli à la corbeille."], ["Uninstalling", "Turn the filter off in Settings first, then move the app to the Trash."])]) +
      h3(("Vos données", "Your data")) +
      text("La liste est enregistrée dans <code>~/Library/Application Support/mSILENCE/rules.json</code>.",
           "The list is saved in <code>~/Library/Application Support/mSILENCE/rules.json</code>.") +
      identity("mSILENCE · DESKTOP MAC TOOLKIT", "mSILENCE · DESKTOP MAC TOOLKIT"),
      ("Aide", "Help"))
