# -*- coding: utf-8 -*-
import os, html, re

ROOT = os.path.dirname(os.path.abspath(__file__))

# Load definitions (ROOT, CATS, ARTICLES, PAGE_HEAD, esc, slugify) from
# build_articles.py WITHOUT executing its page-generation loop (which would
# regenerate the 60 existing pages and wipe the footer-links fix applied
# directly to the HTML files afterward).
_src = open(os.path.join(ROOT, "build_articles.py"), encoding="utf-8").read()
_cut = _src.index("\nnav_cats = []")
_ns = {"__name__": "build_articles_defs", "__file__": os.path.join(ROOT, "build_articles.py")}
exec(compile(_src[:_cut], "build_articles.py", "exec"), _ns)

b = type("b", (), _ns)
esc = _ns["esc"]
slugify = _ns["slugify"]
PAGE_HEAD = _ns["PAGE_HEAD"]
CATS = _ns["CATS"]

# The real PAGE_FOOT used on the live site (patched in after generation to
# add the About/Contact/Privacy links) — keep new pages consistent with it.
PAGE_FOOT = """
<footer class="site-footer">
  <p>© 2026 AutoMécano — forum communautaire de mécanique</p>
  <p class="footer-links"><a href="../about.html">À propos</a> · <a href="../contact.html">Contact</a> · <a href="../privacy.html">Politique de confidentialité</a></p>
</footer>
</body>
</html>
"""

# title, teaser, level, body
ARTICLES2 = {
"moteur": [
("Les bases du moteur à combustion : comment ça marche", "Débutant",
 "Comprendre en termes simples les quatre temps d'un moteur essence ou diesel.",
 ["Un moteur à combustion transforme l'énergie d'un carburant en mouvement grâce à une suite de quatre phases répétées dans chaque cylindre : admission, compression, combustion (ou explosion) et échappement, souvent résumées par l'expression « cycle à quatre temps ».",
  "Pendant l'admission, le piston descend et aspire un mélange d'air et de carburant (ou de l'air seul sur un diesel moderne à injection directe) dans le cylindre, la soupape d'admission étant ouverte.",
  "Le piston remonte ensuite pour comprimer ce mélange, augmentant sa température et sa pression, juste avant que la bougie (essence) ou l'auto-inflammation sous forte pression (diesel) ne déclenche la combustion qui repousse violemment le piston vers le bas.",
  "Ce mouvement de va-et-vient est transformé en rotation grâce au vilebrequin, qui entraîne à son tour la boîte de vitesses puis les roues. Comprendre ce cycle de base aide à mieux situer où se trouve chaque panne mentionnée dans les autres articles du site."]),
("Huile moteur : à quoi sert-elle vraiment ?", "Débutant",
 "Bien plus qu'un simple lubrifiant, l'huile moteur remplit plusieurs rôles essentiels.",
 ["L'huile moteur forme un film protecteur entre les pièces métalliques en mouvement (pistons, vilebrequin, arbre à cames), réduisant les frottements qui useraient sinon très rapidement le moteur.",
  "Elle participe aussi au refroidissement du moteur en évacuant une partie de la chaleur produite par la combustion et les frottements internes, en complément du circuit de refroidissement classique.",
  "L'huile nettoie également le moteur en transportant les particules et résidus de combustion vers le filtre à huile, qui les retient avant qu'ils ne circulent de nouveau.",
  "Enfin, elle protège contre la corrosion interne grâce à des additifs spécifiques, ce qui explique pourquoi une huile de qualité adaptée au moteur reste un investissement rentable sur la durée."]),
("Qu'est-ce qu'un cylindre, un piston, une soupape ?", "Débutant",
 "Le vocabulaire de base pour comprendre les explications mécaniques sans se perdre.",
 ["Le cylindre est la chambre dans laquelle le piston coulisse ; un moteur « quatre cylindres » possède donc quatre de ces chambres, chacune produisant sa part de puissance à son propre moment du cycle.",
  "Le piston est la pièce mobile qui monte et descend dans le cylindre sous l'effet de la combustion, transmettant sa force à la bielle puis au vilebrequin.",
  "Les soupapes, situées en haut du cylindre, s'ouvrent et se ferment pour laisser entrer l'air/carburant puis évacuer les gaz brûlés, leur timing précis étant géré par l'arbre à cames.",
  "Ces trois éléments travaillent en synchronisation permanente : un simple décalage entre eux, comme évoqué dans l'article sur le calage moteur, suffit à perturber gravement le fonctionnement du moteur."]),
("Voyant de température moteur : que faire concrètement", "Débutant",
 "Un guide pas à pas pour réagir correctement dès que l'aiguille ou le voyant grimpe.",
 ["Dès que le voyant ou l'aiguille de température indique une zone anormale, il faut couper la climatisation et réduire l'allure, en évitant toute sollicitation forte du moteur comme une accélération franche ou une montée raide.",
  "Si la température continue de grimper, il vaut mieux s'arrêter dès que possible, en lieu sûr, moteur tournant au ralenti quelques instants avant de le couper, plutôt que de couper immédiatement un moteur très chaud.",
  "Une fois arrêté, il faut laisser refroidir le moteur au moins 20 à 30 minutes avant d'ouvrir le capot et, surtout, avant d'envisager d'ouvrir le bouchon de radiateur, qui peut projeter du liquide brûlant sous pression.",
  "Ce n'est qu'une fois le moteur bien refroidi que le niveau de liquide peut être vérifié prudemment ; si une fuite ou une perte importante est constatée, mieux vaut faire remorquer le véhicule plutôt que de repartir en espérant que ça tienne."]),
("Pourquoi mon moteur cale-t-il au ralenti ?", "Débutant",
 "Une panne fréquente, souvent bénigne, mais parfois révélatrice d'un problème plus sérieux.",
 ["Un ralenti instable ou qui cale peut d'abord venir d'un simple encrassement du corps de papillon, qui régule l'arrivée d'air au ralenti et s'encrasse progressivement avec les dépôts de carbone.",
  "Une vanne EGR encrassée (recirculation des gaz d'échappement) perturbe également le ralenti sur de nombreux moteurs, en particulier diesel, provoquant des à-coups ou des calages.",
  "Des bougies d'allumage usées, un filtre à air très sale, ou une petite fuite d'air à l'admission (durite fissurée) peuvent aussi appauvrir ou déséquilibrer le mélange au ralenti et provoquer un calage.",
  "Si le calage s'accompagne d'un voyant moteur allumé, la lecture des codes défauts oriente généralement très vite vers la cause exacte parmi ces différentes pistes."]),
("Diagnostic avancé d'un raté de combustion intermittent", "Pro",
 "Une méthode structurée pour traquer un raté qui n'apparaît que par intermittence.",
 ["Un raté intermittent, qui n'apparaît que sous certaines conditions (charge, température, humidité), nécessite d'abord de reproduire précisément les conditions de son apparition grâce aux données de freeze-frame enregistrées par le calculateur au moment du défaut.",
  "L'analyse des trims de carburant à court et long terme (fuel trims) sur chaque banque de cylindres permet souvent d'orienter vers une fuite d'air localisée ou un injecteur spécifique plutôt que vers un problème généralisé.",
  "Un test sous oscilloscope des signaux d'allumage (primaire et secondaire si accessible) révèle des faiblesses d'étincelle invisibles à l'œil nu, notamment sur des bobines qui commencent à faiblir uniquement à chaud.",
  "La permutation de pièces suspectes (bobine, injecteur) entre cylindres reste une technique de diagnostic efficace et peu coûteuse : si le défaut suit la pièce déplacée, la cause est confirmée sans ambiguïté."]),
("Réglage du jeu aux soupapes : méthode et tolérances", "Pro",
 "Une opération de précision encore nécessaire sur de nombreux moteurs à poussoirs mécaniques.",
 ["Le jeu aux soupapes désigne l'espace minime laissé entre le poussoir (ou le culbuteur) et la queue de soupape, nécessaire pour absorber la dilatation thermique du métal sans empêcher la soupape de se fermer complètement.",
  "Un jeu trop faible empêche la soupape de se refermer totalement à chaud, ce qui la fait chauffer excessivement et peut la brûler prématurément ; un jeu trop important génère un bruit de cliquetis caractéristique et use prématurément la distribution.",
  "Le réglage s'effectue généralement moteur froid, cylindre par cylindre au point mort haut de compression, en insérant une cale d'épaisseur calibrée selon la tolérance exacte donnée par le constructeur pour ce moteur précis.",
  "Sur les moteurs équipés de poussoirs hydrauliques, ce réglage manuel n'est plus nécessaire, le rattrapage de jeu se faisant automatiquement par pression d'huile — un point à vérifier avant d'entamer toute opération de réglage inutile."]),
("Analyse d'huile usagée : ce que les résultats révèlent", "Pro",
 "Un outil de diagnostic préventif encore sous-utilisé par de nombreux ateliers.",
 ["L'analyse d'un échantillon d'huile usagée en laboratoire permet de détecter la présence de particules métalliques spécifiques (fer, cuivre, aluminium) révélatrices de l'usure de telle ou telle pièce interne avant même l'apparition de symptômes.",
  "La présence de silice en quantité anormale signale généralement une infiltration de poussière par un filtre à air défaillant ou mal monté, un défaut souvent invisible autrement avant une usure prématurée des cylindres.",
  "Un taux de dilution par le carburant anormalement élevé peut indiquer un problème d'injection (injecteur qui goutte) ou des cycles de régénération de filtre à particules trop fréquents sur les moteurs diesel modernes.",
  "Pratiquée à intervalles réguliers sur un même véhicule, cette analyse permet de suivre une tendance dans le temps, bien plus parlante qu'un résultat isolé, et d'anticiper une intervention avant la panne."]),
("Reconstruction moteur : les points de contrôle essentiels", "Pro",
 "Les vérifications incontournables avant de remonter un moteur après une casse ou une forte usure.",
 ["Le contrôle géométrique du bloc moteur (planéité du plan de joint, alésage des cylindres) détermine si un simple rectifiage suffit ou si le bloc doit être remplacé, une étape à ne jamais négliger avant remontage.",
  "La mesure précise du jeu entre pistons et cylindres, ainsi que du jeu aux coussinets de bielles et de vilebrequin, doit respecter scrupuleusement les tolérances constructeur pour éviter une usure prématurée après reconstruction.",
  "Le contrôle de la planéité de la culasse et le remplacement systématique des soupapes et guides usés évitent des fuites de compression qui ruineraient autrement tout le travail de reconstruction du bas moteur.",
  "Un respect rigoureux des couples de serrage, souvent en plusieurs passes et parfois à l'angle plutôt qu'au couple seul selon les constructeurs, conditionne directement l'étanchéité et la fiabilité du moteur reconstruit."]),
],
"electricite": [
("Les bases de l'électricité automobile pour débutants", "Débutant",
 "Tension, intensité, masse : les notions minimales pour comprendre les pannes électriques.",
 ["La tension (en volts) représente la force qui pousse le courant électrique à circuler ; la plupart des véhicules fonctionnent en 12 volts (parfois 48 volts sur certains systèmes hybrides légers), fournis par la batterie puis par l'alternateur en roulant.",
  "L'intensité (en ampères) représente la quantité de courant qui circule réellement dans un circuit ; c'est elle que les fusibles limitent pour protéger le câblage contre une surchauffe en cas de court-circuit.",
  "La masse désigne le retour du courant vers la batterie, généralement assuré directement par la carrosserie métallique du véhicule plutôt que par un câble dédié pour chaque composant, ce qui explique pourquoi un mauvais contact de masse peut créer des pannes électriques difficiles à localiser.",
  "Un circuit électrique automobile de base se résume donc à : la batterie (source), un fusible (protection), un fil (plus), le composant (ampoule, moteur électrique...) et un retour à la masse (carrosserie) qui referme le circuit."]),
("Comment tester une batterie avec un multimètre", "Débutant",
 "Une vérification simple, réalisable en quelques minutes avec un outil peu coûteux.",
 ["Contact coupé depuis plusieurs heures, une batterie en bon état affiche généralement une tension au repos comprise entre 12,4 et 12,7 volts ; en dessous de 12,2 volts, elle est significativement déchargée.",
  "Il suffit de brancher le multimètre en mode tension continue, la pointe rouge sur la borne positive et la pointe noire sur la borne négative, pour lire directement cette valeur sur l'écran.",
  "Un second test utile consiste à mesurer la tension pendant le démarrage : une chute en dessous de 9,5 à 10 volts pendant quelques secondes au lancement du démarreur peut indiquer une batterie fatiguée incapable de fournir le courant nécessaire.",
  "Ce test reste indicatif : un test de capacité réel (avec un testeur de batterie dédié appliquant une charge) donne une image plus fiable de l'état de santé réel de la batterie qu'une simple mesure de tension au repos."]),
("Comprendre le rôle des fusibles et relais", "Débutant",
 "Deux composants simples, mais essentiels à la protection des circuits électriques.",
 ["Un fusible est conçu pour « griller » volontairement (son filament interne fond) dès qu'un courant trop important le traverse, protégeant ainsi le câblage et les composants situés en aval contre une surchauffe ou un incendie.",
  "Un relais, lui, fonctionne comme un interrupteur électrique commandé à distance : un petit courant de commande actionne un électroaimant interne qui ferme un contact capable de laisser passer un courant beaucoup plus important.",
  "Cette architecture permet par exemple de commander un phare ou un moteur de ventilateur puissant avec un simple interrupteur au tableau de bord, sans faire transiter tout le courant fort à travers le fil de commande lui-même.",
  "Un relais défectueux provoque généralement un fonctionnement tout ou rien du composant qu'il commande (ça marche ou ça ne marche pas du tout), contrairement à un fusible dont la panne coupe systématiquement et totalement le circuit concerné."]),
("Pourquoi mes essuie-glaces ne fonctionnent plus ?", "Débutant",
 "Un problème souvent simple à diagnostiquer avec un peu de méthode.",
 ["La première vérification, la plus rapide, consiste à contrôler le fusible dédié aux essuie-glaces dans la boîte à fusibles, souvent identifiable grâce au schéma présent sur le couvercle de la boîte.",
  "Si le fusible est en bon état, le moteur d'essuie-glace lui-même peut être grippé, en particulier après une période de gel ou d'immobilisation prolongée du véhicule sans entretien.",
  "Un mécanisme de tringlerie grippé ou cassé peut aussi empêcher les balais de bouger correctement même si le moteur électrique, lui, fonctionne normalement — un bruit de moteur qui tourne sans mouvement des balais oriente directement vers cette piste.",
  "Sur les véhicules plus récents, un calculateur de confort ou un contacteur de commande au volant défaillant peut également être en cause, nécessitant alors une lecture des codes défauts pour confirmer précisément l'origine."]),
("Les bases du circuit de démarrage", "Débutant",
 "Comprendre simplement ce qui se passe entre le tour de clé et le démarrage du moteur.",
 ["Tourner la clé (ou appuyer sur le bouton start) envoie un signal de commande qui active un relais de démarreur, lequel autorise un courant important à circuler directement depuis la batterie vers le démarreur.",
  "Le démarreur, un moteur électrique puissant, fait tourner le moteur thermique via un pignon qui s'engrène temporairement sur une couronne dentée fixée au volant moteur, le temps suffisant pour lancer la combustion.",
  "Une fois le moteur lancé et tournant seul, le pignon se désengrène automatiquement pour éviter d'endommager le démarreur, qui n'est conçu que pour un usage bref et intermittent.",
  "De nombreux véhicules intègrent aussi des sécurités (antidémarrage électronique, position « point mort » obligatoire sur boîte manuelle) qui, mal reconnues par le calculateur, peuvent empêcher le démarrage malgré un circuit par ailleurs en parfait état."]),
("Lecture d'un schéma électrique automobile", "Pro",
 "Une compétence indispensable pour tout diagnostic électrique sérieux et rapide.",
 ["Un schéma électrique représente chaque circuit sous forme de lignes reliant les composants, avec des codes couleurs de fils et des numéros de broches qui doivent être identifiés précisément avant toute intervention.",
  "La lecture commence généralement par repérer la source d'alimentation (batterie, fusible concerné) puis suit le circuit jusqu'au composant, en identifiant au passage chaque connecteur intermédiaire susceptible de poser problème.",
  "Les masses électriques, souvent regroupées sur un schéma séparé ou indiquées par un symbole spécifique, méritent une attention particulière : un point de masse corrodé peut affecter plusieurs circuits apparemment sans lien entre eux.",
  "Croiser le schéma électrique avec les données de diagnostic en temps réel permet de localiser efficacement une panne sans procéder par élimination hasardeuse, en particulier sur des circuits complexes impliquant plusieurs calculateurs."]),
("Diagnostic d'un court-circuit intermittent", "Pro",
 "Une des pannes électriques les plus frustrantes, qui demande une méthode rigoureuse.",
 ["Un court-circuit intermittent, souvent lié à un frottement de câblage contre une arête métallique ou à une infiltration d'humidité, ne se manifeste parfois que sous vibration ou à une température précise, rendant le diagnostic statique inefficace.",
  "L'utilisation d'un multimètre en mode résistance avec les deux extrémités du circuit suspecté, tout en manipulant physiquement le faisceau de câblage (torsion, flexion, légère traction), permet souvent de faire apparaître le défaut de façon reproductible.",
  "Un enregistreur de données (data logger) laissé branché pendant un essai routier prolongé permet de capturer le moment exact de l'anomalie électrique, bien plus efficacement qu'une observation ponctuelle en atelier.",
  "Une fois la zone suspecte localisée, un examen visuel minutieux du faisceau à cet endroit précis (gaine usée, trace de frottement, connecteur oxydé) permet généralement de confirmer et réparer durablement le défaut."]),
("Comprendre les réseaux CAN et LIN en détail", "Pro",
 "Les deux principaux réseaux de communication embarqués, et leurs usages respectifs.",
 ["Le réseau CAN (Controller Area Network) relie les calculateurs principaux du véhicule (moteur, ABS, airbags) à haut débit, avec un système de priorité des messages qui garantit que les informations critiques transitent en premier en cas de forte charge réseau.",
  "Le réseau LIN (Local Interconnect Network), plus simple et moins coûteux, est généralement utilisé pour des fonctions de confort moins critiques en temps réel (lève-vitres, rétroviseurs électriques, climatisation), organisées autour d'un calculateur maître et de modules esclaves.",
  "Un défaut sur le bus CAN peut provoquer des symptômes multiples et apparemment déconnectés (plusieurs voyants, plusieurs fonctions en panne simultanément), car de nombreux calculateurs partagent la même paire de fils de communication.",
  "Les outils de diagnostic avancés permettent de visualiser directement le trafic sur ces réseaux, d'identifier un calculateur qui n'émet plus (absence de trame) ou qui pollue le réseau avec des erreurs, orientant ainsi très précisément le diagnostic."]),
("Calibration et codage de calculateurs : ce qu'il faut savoir", "Pro",
 "Une étape souvent indispensable après remplacement d'un composant électronique.",
 ["De nombreux calculateurs modernes doivent être « codés » ou calibrés après remplacement pour reconnaître leur environnement exact (variante du véhicule, options installées, autres calculateurs présents sur le réseau).",
  "Un simple remplacement de pare-brise peut ainsi nécessiter une recalibration de la caméra d'aide à la conduite qui y est fixée, sous peine de dysfonctionnement des aides à la conduite basées sur cette caméra.",
  "Le remplacement d'une batterie sur certains véhicules récents nécessite également une réinitialisation du calculateur de gestion de batterie, qui autrement continuerait de calculer l'état de charge sur la base de l'ancienne batterie.",
  "Ces opérations nécessitent généralement un outil de diagnostic constructeur ou une licence d'accès spécifique, ce qui explique pourquoi certaines interventions, même simples en apparence, doivent être confiées à un atelier correctement équipé."]),
],
"diagnostic": [
("Les premiers réflexes face à un voyant allumé", "Débutant",
 "Un voyant au tableau de bord n'est jamais à ignorer complètement, mais pas toujours une urgence.",
 ["La première chose à faire est d'identifier précisément quel voyant s'est allumé : le manuel du véhicule contient généralement un tableau détaillant la signification exacte de chaque symbole et sa couleur (orange ou rouge).",
  "Un voyant rouge signale généralement une urgence qui demande un arrêt rapide et sécurisé (pression d'huile, température, freinage), tandis qu'un voyant orange indique plutôt un défaut à surveiller sans urgence immédiate.",
  "Noter les circonstances précises d'apparition du voyant (vitesse, température extérieure, durée de trajet) aide énormément le professionnel qui effectuera le diagnostic par la suite.",
  "Dans le doute, mieux vaut toujours privilégier la prudence et faire contrôler le véhicule rapidement plutôt que de prendre le risque d'aggraver une panne en continuant à rouler normalement."]),
("Comprendre la différence entre code générique et code constructeur", "Débutant",
 "Tous les codes défauts ne se valent pas en termes de précision.",
 ["Un code générique, reconnaissable à son préfixe P0, est standardisé et compréhensible par n'importe quelle valise OBD2, quelle que soit la marque du véhicule concerné.",
  "Un code spécifique constructeur, souvent préfixé P1, P2 ou P3 selon les marques, nécessite généralement une base de données ou un outil plus spécialisé pour en obtenir une description précise et fiable.",
  "Les codes génériques couvrent déjà la grande majorité des pannes courantes (capteurs, émissions, ratés d'allumage), ce qui rend une valise basique suffisante pour un premier niveau de diagnostic dans la plupart des cas.",
  "Pour des diagnostics plus fins ou des fonctions avancées (codage, calibration), un outil capable de dialoguer avec les protocoles spécifiques du constructeur devient alors nécessaire."]),
("Comment interpréter un simple code défaut", "Débutant",
 "Lire un code n'est que la première étape : encore faut-il savoir quoi en faire.",
 ["Un code défaut décrit un symptôme détecté par le calculateur (par exemple un capteur hors plage, ou un mélange trop pauvre), mais rarement la cause exacte et unique de ce symptôme.",
  "Rechercher la signification générale du code (nombreuses bases de données en ligne fiables existent) permet de comprendre quel système est concerné et quelles causes sont les plus statistiquement fréquentes.",
  "Il reste ensuite nécessaire de vérifier physiquement les éléments suspectés (câblage, connecteurs, pièce elle-même) avant de remplacer quoi que ce soit, un code ne constituant qu'une piste de départ.",
  "Un même code peut avoir des causes très différentes d'un véhicule à l'autre selon l'âge, le kilométrage et l'historique d'entretien, d'où l'importance de ne jamais remplacer une pièce coûteuse sur la seule foi du code affiché."]),
("Les erreurs courantes des débutants en diagnostic", "Débutant",
 "Quelques pièges fréquents à éviter quand on débute avec une valise OBD2.",
 ["Remplacer une pièce directement sur la base du nom générique d'un code, sans vérification physique préalable, est l'erreur la plus fréquente et la plus coûteuse chez les débutants.",
  "Ignorer l'ordre d'apparition des codes multiples peut aussi induire en erreur : un premier code peut être la cause réelle, les suivants n'étant que des conséquences en cascade sur d'autres systèmes.",
  "Effacer systématiquement les codes sans avoir identifié ni corrigé la cause réelle masque temporairement le problème, qui finit presque toujours par réapparaître après quelques trajets.",
  "Enfin, négliger l'inspection visuelle de base (câblage endommagé, connecteur débranché, fuite visible) avant de se fier uniquement à l'électronique fait souvent perdre un temps précieux sur des pannes pourtant simples à repérer à l'œil."]),
("Diagnostic par oscilloscope : les bases pour professionnels", "Pro",
 "Un outil qui révèle ce qu'une simple valise de codes ne peut pas montrer.",
 ["Contrairement à une valise OBD classique qui ne montre que des valeurs numériques ponctuelles, un oscilloscope affiche la forme réelle d'un signal électrique dans le temps, révélant des anomalies invisibles autrement (parasites, signal déformé, temps de réponse anormal).",
  "L'analyse du signal d'un capteur de vilebrequin ou d'arbre à cames sous oscilloscope permet par exemple de détecter une irrégularité mécanique (dent de couronne endommagée) bien avant qu'elle ne génère un code défaut franc.",
  "Le signal secondaire d'allumage, visualisé à l'oscilloscope, renseigne précisément sur l'état des bougies, des bobines et même indirectement sur la compression du cylindre concerné, à travers la forme de l'étincelle.",
  "Cette compétence demande un temps d'apprentissage réel pour savoir reconnaître les formes de signaux normales et anormales selon chaque type de capteur, mais elle représente un gain de précision considérable pour les pannes complexes."]),
("Interpréter les trames de données CAN", "Pro",
 "Une compétence avancée pour les diagnostics impliquant plusieurs calculateurs.",
 ["Les trames de données circulant sur le bus CAN contiennent des informations brutes encodées selon un protocole propre à chaque constructeur, nécessitant généralement une base de données de décodage spécifique pour être pleinement interprétées.",
  "L'analyse du trafic réseau permet de détecter un calculateur qui cesse d'émettre (absence de trame), un calculateur qui émet des données erronées, ou une surcharge réseau provoquée par un composant défaillant qui génère des erreurs en boucle.",
  "Cette analyse est particulièrement utile sur les pannes dites « fantômes » touchant simultanément plusieurs fonctions sans lien apparent, qui s'expliquent souvent par un problème réseau commun plutôt que par plusieurs pannes indépendantes.",
  "Des outils spécialisés permettent d'enregistrer et de rejouer ces trames pour une analyse approfondie en atelier, une approche réservée aux diagnostics les plus complexes ne cédant pas aux méthodes classiques."]),
("Diagnostic des pannes intermittentes : méthode professionnelle", "Pro",
 "Les pannes les plus difficiles à reproduire demandent une méthode structurée et patiente.",
 ["La première étape consiste à rassembler un maximum d'informations précises auprès du client ou de l'historique du véhicule : conditions météo, température, durée de trajet, type de route, afin d'identifier un facteur déclenchant commun.",
  "L'utilisation d'un enregistreur de données embarqué pendant plusieurs jours d'utilisation normale du véhicule permet souvent de capturer l'anomalie dans son contexte réel, impossible à reproduire systématiquement en atelier.",
  "Un contrôle rigoureux des connecteurs et masses électriques, en sollicitant physiquement le câblage pendant la mesure, reproduit parfois artificiellement le défaut et confirme une cause mécanique plutôt qu'électronique pure.",
  "La patience reste la qualité la plus utile sur ce type de diagnostic : une réparation précipitée sur une simple supposition, sans confirmation reproductible, aboutit trop souvent à un retour client pour le même défaut."]),
("Utiliser un analyseur de gaz d'échappement", "Pro",
 "Un outil de diagnostic complémentaire, particulièrement utile sur les moteurs à essence.",
 ["Un analyseur de gaz mesure précisément la composition des gaz d'échappement (CO, CO2, HC, O2, NOx), donnant une image directe de la qualité de la combustion bien plus fine qu'une simple observation de la fumée.",
  "Un taux de CO élevé associé à un taux d'O2 bas indique généralement un mélange trop riche, orientant vers une piste d'injecteurs, de débitmètre ou de sonde lambda défaillante selon les autres paramètres observés.",
  "Un taux d'hydrocarbures imbrûlés (HC) élevé peut signaler un problème d'allumage (bougies, bobines) ou une compression insuffisante sur un ou plusieurs cylindres, incapables de brûler complètement le mélange.",
  "Cet outil reste particulièrement précieux pour affiner un diagnostic avant contrôle technique, ou pour confirmer l'efficacité réelle d'une réparation (nettoyage d'injecteurs, remplacement de sonde) au-delà d'un simple ressenti de conduite."]),
],
"carrosserie": [
("Les bases de l'entretien de la carrosserie", "Débutant",
 "Quelques habitudes simples pour garder une carrosserie saine plus longtemps.",
 ["Un lavage régulier, idéalement toutes les deux à trois semaines, élimine les poussières, résidus d'insectes et pollutions diverses avant qu'ils n'attaquent durablement le vernis de la carrosserie.",
  "Le stationnement à l'ombre ou sous abri, quand c'est possible, limite l'exposition aux UV qui ternissent progressivement la peinture et accélèrent le vieillissement des joints en caoutchouc.",
  "Un contrôle visuel régulier des zones sensibles à la rouille (bas de caisse, passages de roues, bas de portières) permet de repérer tôt un défaut de peinture avant qu'il ne s'aggrave.",
  "Éviter de laisser sécher des projections de boue, de sel ou de fientes d'oiseaux trop longtemps sur la carrosserie limite aussi les risques de marques ou de corrosion localisée."]),
("Comment laver sa voiture sans l'abîmer", "Débutant",
 "De bonnes habitudes de lavage préservent la brillance et évitent les micro-rayures.",
 ["Utiliser un shampoing automobile dédié, plutôt qu'un produit vaisselle ou un détergent ménager, préserve la couche de protection (cire ou céramique) déjà présente sur la carrosserie.",
  "La méthode dite « des deux seaux » (un seau pour le shampoing, un pour rincer l'éponge ou le gant) limite fortement le risque de redéposer des particules abrasives sur la carrosserie en cours de lavage.",
  "Sécher avec une peau de chamois ou un microfibre propre, plutôt que de laisser sécher à l'air libre, évite les traces de calcaire particulièrement visibles sur les carrosseries sombres.",
  "Un lavage haute pression, bien que pratique, doit être utilisé à distance raisonnable et avec un embout adapté pour éviter d'endommager les joints, les autocollants ou les petites zones de peinture déjà fragilisées."]),
("Reconnaître un véhicule accidenté et repeint", "Débutant",
 "Des indices simples à vérifier avant l'achat d'une voiture d'occasion.",
 ["Une différence de teinte visible selon l'angle de lumière entre deux panneaux adjacents (porte et aile par exemple) peut trahir une retouche de peinture non parfaitement raccordée.",
  "Un espace irrégulier entre deux éléments de carrosserie (capot et ailes, portières et bas de caisse) suggère souvent un remontage après un choc, même si la peinture elle-même semble homogène.",
  "La présence de mastic en épaisseur anormale peut être détectée avec un petit aimant qui n'accroche plus correctement sur une zone réparée, contrairement à la tôle d'origine.",
  "Un contrôle sous le véhicule (traces de choc, soudures visibles non symétriques d'un côté à l'autre) complète utilement cette inspection, en plus d'un historique du véhicule consulté si disponible."]),
("Les outils de base pour débuter en carrosserie", "Débutant",
 "Un équipement simple suffit pour s'initier aux petites réparations.",
 ["Un jeu de maillets et tas à débosseler, même basique, permet de s'exercer sur de petites bosses accessibles, en complément de ventouses de traction pour les impacts plus profonds.",
  "Du papier abrasif de différents grains (du plus grossier au plus fin) reste indispensable pour préparer correctement toute surface avant application de mastic ou de peinture.",
  "Un pistolet à peinture basique ou des bombes de retouche de qualité conviennent pour de petites surfaces, tandis qu'un compresseur plus sérieux devient nécessaire pour des réparations plus étendues.",
  "Des équipements de protection (masque anti-poussière ou à cartouche pour les vapeurs de peinture, gants, lunettes) ne doivent jamais être négligés, même pour de petites interventions ponctuelles."]),
("Redressage au marbre : principes pour professionnels", "Pro",
 "Une technique de référence pour restaurer la géométrie d'un châssis endommagé.",
 ["Le marbre de redressage est un banc de mesure et de traction qui permet de fixer rigidement le véhicule tout en appliquant des efforts de traction contrôlés pour ramener le châssis à ses cotes d'origine.",
  "Les points de mesure, définis précisément par le constructeur pour chaque modèle, doivent être contrôlés en trois dimensions avant, pendant et après redressage pour garantir une géométrie correcte du châssis.",
  "Un redressage mal maîtrisé, même s'il semble corriger l'aspect visuel, peut laisser des contraintes internes dans la structure qui fragilisent le véhicule en cas de choc ultérieur, d'où l'importance du contrôle dimensionnel précis.",
  "Cette opération, qui touche à la sécurité structurelle du véhicule, nécessite une formation spécifique et ne doit jamais être entreprise sans un équipement de mesure fiable et calibré."]),
("Mesure de châssis après un choc important", "Pro",
 "Une étape incontournable avant toute réparation structurelle sérieuse.",
 ["La mesure dimensionnelle du châssis, réalisée avec un banc laser ou un système électronique dédié, compare les cotes réelles du véhicule accidenté aux cotes d'origine fournies par le constructeur.",
  "Cette mesure permet de distinguer une déformation superficielle, réparable par simple débosselage ou remplacement de panneau, d'une déformation structurelle plus profonde nécessitant un redressage au marbre.",
  "Les points de fixation de la suspension et de la direction, en particulier, doivent être vérifiés avec une attention toute particulière, une déformation même minime à cet endroit pouvant affecter durablement la tenue de route.",
  "Un rapport de mesure avant/après réparation constitue également une preuve documentée essentielle pour l'assurance et pour la traçabilité du véhicule en cas de revente ultérieure."]),
("Réparation de structures en acier à haute résistance", "Pro",
 "Des matériaux de plus en plus présents, qui imposent des méthodes de réparation spécifiques.",
 ["Les aciers à haute résistance, de plus en plus utilisés dans les zones de sécurité (habitacle, renforts de portières), ne tolèrent généralement pas les mêmes techniques de redressage à chaud que les aciers classiques, sous peine de perdre leurs propriétés mécaniques.",
  "Le constructeur impose souvent le remplacement pur et simple de ces éléments plutôt qu'une réparation, en particulier lorsque la pièce a subi une déformation significative, pour garantir le niveau de sécurité prévu à la conception.",
  "Le soudage de ces aciers nécessite des paramètres précis (type de soudure, nombre et position des points) strictement définis par le constructeur, qui ne doivent jamais être adaptés librement selon l'expérience du technicien.",
  "Une documentation technique constructeur à jour est indispensable avant toute intervention sur ce type de structure, les méthodes évoluant rapidement avec chaque nouvelle génération de véhicule."]),
("Maîtriser le raccord de peinture invisible", "Pro",
 "Un savoir-faire qui distingue une réparation discrète d'une retouche visible.",
 ["Le raccord de peinture consiste à étendre progressivement la nouvelle teinte sur les panneaux adjacents, en diluant de plus en plus le produit vers les bords, pour éviter une démarcation nette et visible.",
  "La formulation exacte de la teinte doit parfois être légèrement ajustée (teinte dite « reformulée ») pour compenser le vieillissement naturel de la peinture d'origine environnante, différente d'une peinture neuve appliquée en usine.",
  "Un éclairage adapté (lumière naturelle et artificielle, sous plusieurs angles) est indispensable pendant l'application pour juger correctement la justesse du raccord avant séchage complet.",
  "La maîtrise du pistolet (distance, vitesse de passage, réglage de la buse) influence directement la qualité du dégradé obtenu, une compétence qui s'affine surtout avec une pratique répétée et méthodique."]),
],
"pneus": [
("Comment lire les inscriptions sur un pneu", "Débutant",
 "Décoder les chiffres et lettres inscrits sur le flanc d'un pneu.",
 ["Une inscription type « 205/55 R16 91V » se décompose ainsi : 205 est la largeur du pneu en millimètres, 55 le rapport hauteur/largeur en pourcentage, R indique une structure radiale, et 16 le diamètre de la jante en pouces.",
  "Le nombre suivant (91 dans l'exemple) est l'indice de charge, indiquant le poids maximal supporté par le pneu, tandis que la lettre finale (V) est l'indice de vitesse, correspondant à la vitesse maximale certifiée pour ce pneu.",
  "Monter des pneus avec un indice de charge ou de vitesse inférieur à celui d'origine n'est jamais recommandé, même si les dimensions semblent correspondre par ailleurs, pour des raisons évidentes de sécurité.",
  "D'autres indications complémentaires (marquage M+S pour « Mud and Snow », symbole flocon pour les pneus hiver certifiés) renseignent sur l'aptitude du pneu à certaines conditions climatiques spécifiques."]),
("Quand faut-il changer ses pneus ?", "Débutant",
 "Les critères simples à vérifier soi-même régulièrement.",
 ["Les témoins d'usure intégrés dans les rainures, qui affleurent la bande de roulement une fois le pneu usé jusqu'à 1,6 mm, donnent une limite légale minimale à ne jamais dépasser.",
  "Au-delà de l'usure, l'âge du pneu compte également : un pneu de plus de 8 à 10 ans doit être contrôlé attentivement, voire remplacé par précaution même si la sculpture semble encore suffisante.",
  "Des craquelures sur le flanc, une déformation visible (hernie), ou des dommages après un choc contre un trottoir imposent un remplacement immédiat, indépendamment du niveau d'usure de la bande de roulement.",
  "Enfin, un changement de saison (passage à des conditions hivernales marquées) peut justifier un remplacement par des pneus plus adaptés, même si les pneus en place restent par ailleurs en bon état général."]),
("Comprendre la date de fabrication d'un pneu", "Débutant",
 "Un détail souvent ignoré, pourtant très utile lors d'un achat.",
 ["La date de fabrication est indiquée par un code à quatre chiffres sur le flanc du pneu, généralement entouré d'un ovale : les deux premiers chiffres indiquent la semaine, les deux derniers l'année de fabrication.",
  "Un code « 2324 », par exemple, signifie que le pneu a été fabriqué lors de la 23e semaine de l'année 2024, information essentielle pour estimer son âge réel indépendamment de sa date d'achat ou de montage.",
  "Même un pneu jamais utilisé continue de vieillir chimiquement en stock, ce qui explique pourquoi un pneu neuf acheté plusieurs années après sa fabrication peut déjà présenter un certain degré de durcissement de la gomme.",
  "Vérifier ce code est particulièrement utile à l'achat d'un véhicule d'occasion ou de pneus d'occasion, où l'état visuel seul ne suffit pas toujours à juger de l'âge réel et donc de la fiabilité du pneu."]),
("Les bases de l'équilibrage des roues", "Débutant",
 "Pourquoi une roue mal équilibrée se fait sentir dans le volant.",
 ["Chaque roue, une fois montée, présente de légères irrégularités de répartition de masse qui, à vitesse élevée, créent des vibrations ressenties dans le volant ou dans la carrosserie selon l'essieu concerné.",
  "L'équilibrage consiste à fixer de petits poids calibrés sur la jante, à des positions précises déterminées par une machine d'équilibrage, afin de compenser ces irrégularités et d'obtenir une rotation parfaitement homogène.",
  "Un équilibrage doit être refait après chaque remplacement de pneu, mais aussi parfois après un choc contre un nid de poule qui peut faire perdre un poids d'équilibrage sans que la roue ne soit visiblement endommagée.",
  "Une vibration qui apparaît uniquement à une vitesse précise, puis qui s'atténue au-delà, est le signe le plus caractéristique d'un déséquilibre, à différencier d'un problème de jante voilée qui se manifeste généralement de façon plus continue."]),
("Réglages avancés de géométrie : carrossage et chasse", "Pro",
 "Au-delà du simple parallélisme, deux angles essentiels à la tenue de route.",
 ["Le carrossage désigne l'inclinaison de la roue vue de face par rapport à la verticale ; un carrossage négatif (haut de la roue penché vers l'intérieur) améliore généralement l'accroche en virage au prix d'une usure légèrement accrue sur le bord intérieur du pneu.",
  "La chasse, angle de l'axe de pivot de direction vu de côté, influence directement la stabilité en ligne droite et le rappel naturel du volant vers le centre après un virage, un réglage particulièrement sensible sur les véhicules sportifs.",
  "Ces angles, contrairement au parallélisme, ne sont pas toujours réglables sur tous les véhicules : leur modification nécessite parfois des pièces spécifiques (bras de suspension réglables) absentes en configuration d'origine.",
  "Un banc de géométrie tridimensionnel moderne mesure simultanément ces trois angles (parallélisme, carrossage, chasse) sur les quatre roues, permettant un diagnostic complet du train roulant en une seule opération."]),
("Diagnostic vibratoire approfondi du train roulant", "Pro",
 "Distinguer précisément l'origine d'une vibration parmi de nombreuses causes possibles.",
 ["La vitesse d'apparition de la vibration (corrélée à la vitesse de rotation des roues ou à un multiple de celle-ci) oriente déjà fortement le diagnostic entre un problème de pneu/jante, de transmission, ou de frein.",
  "Une vibration qui persiste freins non utilisés et qui varie avec la vitesse du véhicule plutôt qu'avec le régime moteur pointe généralement vers le train roulant (pneu, jante, roulement, cardan) plutôt que vers le moteur.",
  "Un test de permutation des roues (avant vers arrière) permet souvent de confirmer si le problème suit la roue déplacée ou reste localisé sur le même essieu, orientant ainsi efficacement la suite du diagnostic.",
  "Les outils de mesure de déport radial et latéral (run-out) des jantes et des pneus montés permettent de quantifier précisément une irrégularité de rotation invisible à l'équilibrage classique."]),
("Choisir les bons pneus pour un usage professionnel/flotte", "Pro",
 "Des critères économiques et techniques différents de l'usage particulier classique.",
 ["Pour une flotte professionnelle à fort kilométrage annuel, le coût au kilomètre réel (prix du pneu divisé par la durée de vie effective) prime souvent sur le prix d'achat unitaire, justifiant parfois des pneus premium plus chers mais plus durables.",
  "La résistance au roulement, qui influence directement la consommation de carburant sur de gros volumes de kilomètres parcourus, devient un critère économique significatif à l'échelle d'une flotte entière.",
  "Un programme de rotation et de contrôle de pression systématique, formalisé et suivi, limite fortement les coûts cachés liés à une usure prématurée ou irrégulière sur l'ensemble du parc de véhicules.",
  "La disponibilité et la standardisation des références de pneus entre les différents véhicules de la flotte simplifient également la gestion des stocks et réduisent les délais d'immobilisation en cas de remplacement nécessaire."]),
("Réparation de jantes en atelier spécialisé", "Pro",
 "Les techniques professionnelles pour restaurer une jante endommagée.",
 ["Le redressage d'une jante en alliage légèrement voilée s'effectue généralement sur un banc dédié qui applique une pression contrôlée et progressive, souvent combinée à un léger chauffage localisé pour assouplir le métal sans l'endommager.",
  "Les éclats ou fissures superficielles peuvent être comblés par soudure TIG spécifique à l'alliage concerné, suivie d'un usinage de précision pour retrouver la géométrie exacte d'origine de la jante.",
  "Un contrôle rigoureux après réparation (test de pression, contrôle dimensionnel, parfois ressuage pour détecter des microfissures invisibles à l'œil) est indispensable avant de remettre la jante en circulation, pour des raisons évidentes de sécurité.",
  "Certaines déformations, notamment une fissure traversante ou une déformation trop importante de la zone portante du pneu, ne sont tout simplement pas réparables de façon fiable et imposent un remplacement de la jante."]),
],
"entretien": [
("Le kit d'entretien de base à avoir chez soi", "Débutant",
 "Quelques outils simples suffisent pour les petites vérifications et interventions courantes.",
 ["Un jeu de clés plates et à cliquet de base, un tournevis multi-embouts et une pince permettent déjà de réaliser de nombreuses petites interventions (remplacement d'ampoule, de balai d'essuie-glace, de fusible).",
  "Une jauge de pression de pneus et un petit compresseur portable (ou une pompe à pied) permettent de vérifier et ajuster soi-même la pression, un geste simple mais souvent négligé.",
  "Un multimètre basique est utile pour vérifier rapidement l'état d'une batterie ou la continuité d'un fusible, sans nécessiter de compétences électroniques avancées.",
  "Compléter ce kit avec des gants jetables, une lampe frontale et quelques chiffons permet d'intervenir proprement et confortablement, même en extérieur ou dans de mauvaises conditions de luminosité."]),
("Comment vérifier les niveaux soi-même", "Débutant",
 "Une vérification rapide, à la portée de tous, qui évite bien des pannes.",
 ["Le niveau d'huile moteur se contrôle à l'aide de la jauge dédiée, moteur arrêté et à froid de préférence, en essuyant la jauge puis en la réinsérant complètement avant de la ressortir pour lire le niveau.",
  "Le niveau de liquide de refroidissement se vérifie directement sur le vase d'expansion translucide, moteur froid uniquement, entre les repères minimum et maximum indiqués sur le réservoir.",
  "Le niveau de liquide de frein, également visible sur un réservoir translucide généralement situé près du pare-brise côté conducteur, doit rester proche du repère maximum ; un niveau qui baisse régulièrement peut signaler une usure de plaquettes ou une fuite.",
  "Le lave-glace, bien que sans impact mécanique sur le véhicule, mérite d'être vérifié régulièrement pour garantir une bonne visibilité, en particulier avant les saisons les plus salissantes."]),
("Calendrier d'entretien simplifié pour débutants", "Débutant",
 "Un repère simple pour ne rien oublier d'essentiel.",
 ["Chaque mois : vérifier la pression des pneus, les niveaux (huile, liquide de refroidissement, lave-glace) et l'état général des essuie-glaces et de l'éclairage.",
  "Tous les 10 000 à 15 000 km environ : prévoir une vidange (selon le type d'huile et les préconisations constructeur) et un contrôle visuel des plaquettes de frein.",
  "Une fois par an ou tous les 20 000 à 30 000 km : faire contrôler la géométrie, l'état des amortisseurs, et réaliser les grandes opérations prévues au carnet d'entretien (filtres, bougies selon l'échéance).",
  "Au-delà de ce calendrier indicatif, le carnet d'entretien du véhicule reste toujours la référence prioritaire, les intervalles pouvant varier sensiblement d'un modèle à l'autre."]),
("Pourquoi respecter les intervalles du constructeur", "Débutant",
 "Au-delà de la garantie, une question de fiabilité à long terme.",
 ["Les intervalles d'entretien définis par chaque constructeur résultent de tests poussés sur la durée de vie réelle des pièces et des fluides dans les conditions d'usage prévues pour le véhicule.",
  "Dépasser ces intervalles, même légèrement, augmente significativement le risque de panne prématurée de composants coûteux (moteur, boîte de vitesses) dont l'entretien régulier conditionne directement la longévité.",
  "Respecter ces échéances conditionne également, dans de nombreux cas, le maintien de la garantie constructeur, un point souvent vérifié en cas de panne mécanique survenant pendant la période de garantie.",
  "Un entretien régulier et documenté valorise enfin le véhicule lors d'une revente future, un acheteur potentiel étant naturellement rassuré par un historique d'entretien complet et cohérent avec le kilométrage affiché."]),
("Plan de maintenance préventive pour flottes professionnelles", "Pro",
 "Organiser l'entretien de plusieurs véhicules de façon systématique et économique.",
 ["Un plan de maintenance préventive efficace repose sur un suivi individualisé de chaque véhicule (kilométrage, âge, historique d'intervention) plutôt que sur une règle uniforme appliquée à l'ensemble de la flotte sans distinction.",
  "La planification des interventions en dehors des périodes de forte utilisation du véhicule limite l'impact sur l'activité, tout en permettant de regrouper plusieurs opérations d'entretien lors d'une même immobilisation.",
  "Un suivi informatisé centralisé (dates, kilométrages, pièces remplacées) permet d'anticiper les prochaines échéances sur l'ensemble de la flotte et de détecter des tendances d'usure anormales sur certains modèles ou usages spécifiques.",
  "L'analyse régulière des coûts de maintenance par véhicule aide également à identifier les modèles les plus coûteux à entretenir, une information précieuse pour orienter les futurs choix de renouvellement de flotte."]),
("Diagnostic de l'état d'usure via analyse d'huile", "Pro",
 "Une approche prédictive de plus en plus utilisée en maintenance professionnelle.",
 ["Au-delà du simple respect des intervalles kilométriques, l'analyse périodique d'échantillons d'huile permet de suivre dans le temps des indicateurs précis d'usure interne (particules métalliques, viscosité, contamination).",
  "Cette approche, dite de maintenance conditionnelle, permet d'adapter les intervalles de vidange à l'état réel de l'huile plutôt qu'à une règle fixe, optimisant à la fois les coûts et la fiabilité sur de grandes flottes.",
  "Une dérive progressive d'un indicateur précis (augmentation du taux de fer par exemple) permet d'anticiper une intervention ciblée avant qu'une panne ne survienne, plutôt que de réagir après coup.",
  "Cette méthode nécessite un historique de données suffisant sur chaque véhicule pour être réellement prédictive, ce qui en fait un investissement surtout pertinent sur des flottes importantes et bien suivies dans la durée."]),
("Entretien des systèmes hybrides : précautions spécifiques", "Pro",
 "Des véhicules de plus en plus courants, qui demandent des précautions particulières.",
 ["Les circuits haute tension des véhicules hybrides et électriques nécessitent une procédure de consignation stricte avant toute intervention, afin de couper en toute sécurité l'alimentation électrique principale avant de toucher aux composants concernés.",
  "Le port d'équipements de protection individuelle spécifiques (gants isolants testés, outils isolés) est impératif pour toute intervention sur le circuit haute tension, contrairement à l'entretien d'un véhicule thermique classique.",
  "Le système de freinage régénératif, propre aux hybrides, modifie l'usure des plaquettes et disques classiques (souvent moins sollicités), ce qui peut nécessiter un entretien préventif spécifique pour éviter un grippage lié à une sous-utilisation plutôt qu'à une usure excessive.",
  "Une formation spécifique à la sécurité électrique haute tension est généralement indispensable avant d'intervenir sur ce type de véhicule, bien au-delà des compétences mécaniques traditionnelles seules."]),
("Gestion d'atelier : organiser un planning d'entretien efficace", "Pro",
 "Quelques principes d'organisation qui améliorent la productivité d'un atelier mécanique.",
 ["Un planning d'atelier efficace tient compte à la fois du temps de main-d'œuvre estimé pour chaque intervention et de la disponibilité réelle des pièces nécessaires, pour éviter les immobilisations inutiles de poste de travail.",
  "Regrouper les interventions similaires (plusieurs vidanges, plusieurs contrôles techniques) sur une même plage horaire permet souvent d'optimiser l'utilisation des équipements partagés (pont élévateur, banc de géométrie).",
  "Une communication claire et anticipée avec les clients sur les délais réalistes, en tenant compte des imprévus habituels (pièce manquante, panne annexe découverte en cours d'intervention), limite les tensions et les retards perçus.",
  "Un suivi rigoureux des stocks de pièces consommables courantes (filtres, plaquettes standards, ampoules) réduit considérablement les délais d'attente pour les interventions les plus fréquentes réalisées en atelier."]),
],
}

def build():
    # extend category listing pages with combined old+new, and write new article pages
    for slug, catname, icon in CATS:
        old_arts = b.ARTICLES[slug]
        new_arts = ARTICLES2[slug]

        # listing rows: old articles (no level badge) then new articles (with level badge)
        rows = []
        n = 1
        for (title, teaser, body) in old_arts:
            aslug = slugify(title)
            rows.append(f'''  <div class="article-link-row">
    <span class="article-num">{n:02d}</span>
    <div style="flex:1">
      <a href="../articles/{aslug}.html">{esc(title)}</a>
      <p>{esc(teaser)}</p>
    </div>
  </div>''')
            n += 1
        for (title, level, teaser, body) in new_arts:
            aslug = slugify(title)
            badge = f'<span class="level-badge level-{level.lower()}">{level}</span>'
            rows.append(f'''  <div class="article-link-row">
    <span class="article-num">{n:02d}</span>
    <div style="flex:1">
      <a href="../articles/{aslug}.html">{esc(title)}</a> {badge}
      <p>{esc(teaser)}</p>
    </div>
  </div>''')
            n += 1

        total = len(old_arts) + len(new_arts)
        html_out = PAGE_HEAD.format(
            title=f"{catname}", desc=f"Tous les articles de la catégorie {catname} sur AutoMécano.",
            css_path="../", root="../"
        ) + f'''
<div class="breadcrumb"><a href="../index.html">Accueil</a> &rsaquo; {esc(catname)}</div>
<div class="article-list">
  <h1>{icon} {esc(catname)}</h1>
  <p class="cat-intro">{total} articles pour approfondir le sujet, des bases pour débutants aux techniques professionnelles.</p>
''' + "\n".join(rows) + "\n</div>" + PAGE_FOOT
        with open(os.path.join(ROOT, "categories", f"{slug}.html"), "w", encoding="utf-8") as f:
            f.write(html_out)

        # write new article pages
        total_n = len(old_arts) + len(new_arts)
        for idx, (title, level, teaser, body) in enumerate(new_arts, len(old_arts)+1):
            aslug = slugify(title)
            paragraphs = "\n".join(f"  <p>{esc(p)}</p>" for p in body)
            badge = f'<span class="level-badge level-{level.lower()}">{level}</span>'
            html_out = PAGE_HEAD.format(
                title=title, desc=teaser, css_path="../", root="../"
            ) + f'''
<div class="breadcrumb"><a href="../index.html">Accueil</a> &rsaquo; <a href="../categories/{slug}.html">{esc(catname)}</a></div>
<div class="article-body">
  <h1>{esc(title)}</h1>
  <p class="article-meta">{icon} {esc(catname)} · Article {idx}/{total_n} · {badge}</p>
{paragraphs}
</div>''' + PAGE_FOOT
            with open(os.path.join(ROOT, "articles", f"{aslug}.html"), "w", encoding="utf-8") as f:
                f.write(html_out)

    print("OK:", sum(len(v) for v in ARTICLES2.values()), "nouveaux articles ajoutés")

if __name__ == "__main__":
    build()
