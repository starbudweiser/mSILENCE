"""mSILENCE, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Un pare-feu par application pour Mac : choisir quelles applis n'ont plus le droit de se connecter.",
         "A per-app firewall for Mac: choose which apps may no longer connect."))
d.toc()

d.opener("1", ("Pourquoi mSILENCE", "Why mSILENCE"),
         ("Beaucoup d'applications se connectent sans le demander. mSILENCE coupe celles que vous désignez.",
          "Many applications connect without asking. mSILENCE cuts off the ones you name."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait mSILENCE", "What mSILENCE does")) +
      cards([("Bloquer une appli", "Glissez-la sur la liste ou choisissez-la. Ses helpers et processus enfants sont bloqués avec elle.",
              "Block an app", "Drag it onto the list or pick it. Its helpers and child processes are blocked with it."),
             ("Discret, toujours actif", "Une extension système filtre en arrière-plan, sans fenêtre ni icône dans la barre des menus, même appli fermée.",
              "Quiet and always on", "A system extension filters in the background, with no window or menu bar icon, even when the app is closed."),
             ("Voir les connexions", "Le moniteur montre en direct les connexions sortantes de chaque application, avec un bouton pour bloquer.",
              "See the connections", "The monitor shows each application's outgoing connections live, with a button to block."),
             ("Venir de Radio Silence", "La liste des applications bloquées est reprise à la première ouverture. Rien d'autre n'est importé.",
              "Coming from Radio Silence", "Your list of blocked applications is brought in on first launch. Nothing else is imported.")]) +
      shot("blocked", ("La liste des applications bloquées, ici avec des applications d'Apple en exemple.",
                       "The list of blocked applications, here with Apple apps as examples."), width="72%"),
      ("Présentation", "Overview"))

d.opener("2", ("Comment ça marche", "How it works"),
         ("Une liste, un filtre réseau de macOS, et un moniteur.",
          "A list, a macOS network filter, and a monitor."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En quatre étapes", "In four steps")) +
      steps([("<b>Installer le filtre.</b> Un clic, puis votre accord dans Réglages Système.", "<b>Install the filter.</b> One click, then your approval in System Settings."),
             ("<b>Ajouter des applications</b> à la liste.", "<b>Add applications</b> to the list."),
             ("<b>Laisser faire.</b> Le filtre coupe leurs nouvelles connexions sortantes.", "<b>Let it run.</b> The filter drops their new outgoing connections."),
             ("<b>Surveiller au besoin</b> dans le moniteur et bloquer ce qui vous surprend.", "<b>Check the monitor</b> when you like and block whatever surprises you.")]) +
      shot("monitor", ("Le moniteur, avec des connexions d'exemple.", "The monitor, with sample connections."), width="80%"),
      ("Fonctionnement", "How it works"))

d.opener("3", ("En bref", "At a glance"),
         ("La fiche technique et les limites de mSILENCE.",
          "Technical facts and limits of mSILENCE."),
         "cover-guide.jpg", ("En bref", "At a glance"))

d.add(title(("En bref", "At a glance"), ("Fiche technique", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Version", "1.0.1 · licence MIT"], ["Version", "1.0.1 · MIT license"]),
             (["Système", "macOS 14 ou plus · Apple Silicon et Intel"], ["System", "macOS 14 or later · Apple Silicon and Intel"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Moteur", "extension système de filtrage de contenu (Network Extension)"], ["Engine", "content filter system extension (Network Extension)"]),
             (["Distribution", "signée Developer ID et notarisée"], ["Distribution", "Developer ID signed and notarized"])]) +
      h3(("Ce que mSILENCE ne fait pas", "What mSILENCE does not do")) +
      bullets([("Il ne filtre pas les connexions entrantes.", "It does not filter incoming connections."),
               ("Il ne pose pas de question à chaque connexion : vous tenez la liste.", "It does not prompt you for each connection: you keep the list."),
               ("Il ne filtre pas par site ou par adresse : la règle porte sur l'application entière.", "It does not filter by site or address: a rule covers the whole application."),
               ("Il n'envoie pas le journal des connexions ailleurs. La recherche de mises à jour interroge GitHub.", "It does not send the connection log anywhere. The update check queries GitHub.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mSILENCE fait partie du DESKTOP MAC TOOLKIT.", "mSILENCE is part of the DESKTOP MAC TOOLKIT.") +
      text(["mSILENCE est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mSILENCE</b>.",
            "Il est inspiré de Radio Silence, sans lien avec son auteur et sans code en commun."],
           ["mSILENCE is released under the <b>MIT license</b>, as is and without warranty. Source code is at <b>github.com/starbudweiser/mSILENCE</b>.",
            "It is inspired by Radio Silence, is not affiliated with its author and shares none of its code."], tags=True) +
      note(("<b>Soutenir le projet</b> est facultatif et ne débloque aucune fonction : github.com/sponsors/starbudweiser.",
            "<b>Supporting the project</b> is optional and unlocks no feature: github.com/sponsors/starbudweiser.")) +
      stats([("14<small>+</small>", ("macOS requis", "macOS required")), ("4", ("langues", "languages")), ("3", ("écrans", "screens")), ("1.0.1", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
