# -*- coding: utf-8 -*-
import html, re, os

ROOT = os.path.dirname(os.path.abspath(__file__))

CATS = [
    ("moteur", "Moteur & Mécanique", "⚙️"),
    ("electricite", "Électricité auto", "🔋"),
    ("diagnostic", "Diagnostic & codes OBD", "🖥️"),
    ("carrosserie", "Carrosserie & peinture", "🎨"),
    ("pneus", "Pneus & suspension", "🛞"),
    ("entretien", "Entretien & vidange", "🧴"),
]

# title, teaser, body (list of paragraphs)
ARTICLES = {
"moteur": [
("Pourquoi mon moteur chauffe-t-il trop vite ?",
 "Les causes les plus fréquentes de surchauffe moteur, et comment réagir avant la casse.",
 ["Une température moteur qui grimpe anormalement vite est rarement anodine. Dans la grande majorité des cas, le coupable est le circuit de refroidissement : un niveau de liquide trop bas, une fuite au niveau d'un durite ou du radiateur, ou un bouchon de radiateur défectueux qui ne maintient plus la pression correcte du circuit.",
  "Le ventilateur de refroidissement est un autre suspect classique, surtout à l'arrêt ou dans les embouteillages. S'il ne se déclenche plus (moteur électrique en panne, relais grillé, capteur de température défaillant), l'air ne circule plus à travers le radiateur et la chaleur s'accumule.",
  "La pompe à eau, elle, assure la circulation du liquide dans tout le circuit. Une pompe usée ou dont la courroie d'entraînement a lâché arrête net cette circulation, avec une montée en température très rapide à la clé.",
  "Dès que l'aiguille de température dépasse la zone normale, le réflexe à avoir est de couper la climatisation, de rouler fenêtres ouvertes si besoin et de s'arrêter dès que possible pour laisser refroidir le moteur, moteur éteint, avant de vérifier le niveau de liquide une fois le système bien refroidi. Ne jamais ouvrir un bouchon de radiateur chaud.",
  "Si la surchauffe se répète, un contrôle complet du circuit (pression, étanchéité, thermostat, ventilateur) s'impose rapidement : rouler avec un moteur qui chauffe abîme durablement la culasse et peut mener à une casse coûteuse."]),
("Courroie de distribution : quand la changer ?",
 "Un composant invisible mais vital, dont la rupture peut détruire un moteur en quelques secondes.",
 ["La courroie de distribution synchronise la rotation du vilebrequin et de l'arbre à cames, garantissant que les soupapes s'ouvrent et se ferment au bon moment par rapport aux pistons. Sur la plupart des moteurs, sa rupture provoque un contact entre pistons et soupapes : le moteur est bon pour une reconstruction complète.",
  "Chaque constructeur fixe un intervalle de remplacement, généralement entre 60 000 et 160 000 km, ou tous les 5 à 10 ans selon l'usage, même si le kilométrage n'est pas atteint. Le carnet d'entretien du véhicule reste la référence la plus fiable.",
  "Entre deux révisions, quelques signes peuvent alerter : un bruit de cliquetis ou de frottement provenant de l'avant du moteur, de petites fuites d'huile au niveau du carter de distribution, ou un moteur qui tourne de façon irrégulière.",
  "Le remplacement inclut presque toujours la pompe à eau et les galets tendeurs, car la main-d'œuvre pour y accéder est la même : autant changer l'ensemble plutôt que de revenir dessus quelques mois plus tard.",
  "Sur un véhicule d'occasion dont l'historique d'entretien est flou, il est vivement conseillé de faire vérifier (voire remplacer par précaution) la courroie avant d'accumuler des kilomètres : le coût du remplacement est sans commune mesure avec celui d'un moteur cassé."]),
("Les bruits moteur à ne jamais ignorer",
 "Cliquetis, sifflements, claquements : apprendre à reconnaître ce que le moteur essaie de dire.",
 ["Un cliquetis métallique régulier, qui s'accélère avec le régime moteur, évoque souvent un jeu excessif aux soupapes ou un problème de bielle — dans ce dernier cas, il faut arrêter de rouler au plus vite.",
  "Un sifflement aigu, surtout à l'accélération, pointe fréquemment vers une fuite d'air en amont du turbo ou un durite de dépression fissuré. Le moteur perd en puissance et consomme plus.",
  "Un grincement strident au démarrage ou en continu évoque presque toujours une courroie d'accessoires détendue ou un galet/poulie qui commence à gripper.",
  "Un claquement sourd et grave, synchrone avec le régime moteur, peut signaler un problème de bielle ou de piston — un son à prendre très au sérieux et à faire diagnostiquer sans délai.",
  "Dans le doute, le plus simple reste d'enregistrer le bruit avec son téléphone et de le faire écouter à un mécanicien : beaucoup de pannes se reconnaissent plus facilement à l'oreille qu'à la description."]),
("Comprendre la compression moteur et comment la tester",
 "Un test simple qui en dit long sur l'état interne d'un moteur.",
 ["La compression désigne la pression atteinte dans chaque cylindre lors de la phase de compression. Elle dépend directement de l'étanchéité entre piston, segments, cylindre et soupapes : plus ces éléments sont usés, plus la compression chute.",
  "Un test de compression consiste à retirer les bougies, visser un compressiomètre dans chaque cylindre à tour de rôle, et faire tourner le moteur au démarreur sans allumage pour lire la pression maximale atteinte.",
  "Une valeur basse sur un seul cylindre oriente souvent vers un joint de culasse ou une soupape mal étanche ; une baisse homogène sur tous les cylindres évoque plutôt une usure générale des segments.",
  "Un écart de plus de 10 à 15 % entre les cylindres est généralement considéré comme significatif et mérite une investigation plus poussée.",
  "Ce test est particulièrement utile avant l'achat d'un véhicule d'occasion au kilométrage élevé : il donne une idée fiable de l'état interne du moteur, bien plus parlante qu'un simple essai routier."]),
("Fumée à l'échappement : blanche, bleue ou noire, que signifie-t-elle ?",
 "La couleur de la fumée d'échappement est un indice de diagnostic précieux.",
 ["Une fumée blanche épaisse et persistante, surtout accompagnée d'une odeur sucrée, signale souvent la présence de liquide de refroidissement dans la chambre de combustion — un signe classique de joint de culasse défaillant. Une légère fumée blanche au démarrage par temps froid, elle, est normale (simple condensation).",
  "Une fumée bleutée indique que de l'huile moteur brûle dans les cylindres, généralement à cause de segments ou de guides de soupapes usés, ou de joints spi défaillants.",
  "Une fumée noire traduit un mélange trop riche en carburant : injecteur encrassé ou défaillant, filtre à air bouché, ou capteurs de débit d'air mal calibrés.",
  "Sur les moteurs diesel équipés de filtre à particules, une fumée noire peut aussi apparaître lors d'une régénération, ce qui est normal et temporaire.",
  "Dans tous les cas, une fumée anormale et persistante mérite un diagnostic rapide : plus le problème est traité tôt, moins les réparations sont lourdes."]),
("Culasse et joint de culasse : symptômes d'une panne",
 "Une des pannes les plus redoutées des moteurs modernes, à reconnaître le plus tôt possible.",
 ["Le joint de culasse assure l'étanchéité entre le bloc moteur et la culasse, séparant les circuits d'huile, de liquide de refroidissement et les chambres de combustion. Sa défaillance mélange ces circuits, avec des conséquences souvent sévères.",
  "Les signes les plus courants sont une surchauffe moteur répétée, une perte de liquide de refroidissement sans fuite visible au sol, une fumée blanche à l'échappement, ou une émulsion blanchâtre (couleur mayonnaise) visible sous le bouchon d'huile.",
  "Une perte de puissance et des ratés moteur peuvent aussi apparaître si du liquide pénètre dans un cylindre, perturbant la combustion.",
  "Rouler avec un joint de culasse percé aggrave rapidement les dégâts : le liquide de refroidissement qui passe dans l'huile dégrade la lubrification, ce qui peut endommager plus gravement le moteur.",
  "Dès les premiers signes, il vaut mieux arrêter de rouler et faire remorquer le véhicule plutôt que de rejoindre un garage par ses propres moyens."]),
("Pourquoi mon moteur perd-il de la puissance ?",
 "Les causes les plus courantes d'une perte de puissance progressive ou soudaine.",
 ["Un filtre à air encrassé limite l'arrivée d'oxygène dans les cylindres, ce qui appauvrit la combustion et réduit la puissance disponible, tout en augmentant légèrement la consommation.",
  "Des bougies d'allumage usées (essence) ou des injecteurs encrassés (diesel comme essence) perturbent la combustion et provoquent une perte de puissance souvent accompagnée de ratés ou de à-coups.",
  "Un turbo défaillant — fuite d'air, usure interne, actionneur bloqué — réduit nettement la puissance disponible, surtout à bas régime où la suralimentation est la plus utile.",
  "Un capteur de débit d'air (débitmètre) encrassé ou défectueux fausse les informations envoyées au calculateur, qui adapte alors le mélange de façon non optimale.",
  "Enfin, un catalyseur ou un filtre à particules partiellement bouché crée une contre-pression qui étouffe littéralement le moteur. Un diagnostic avec valise OBD reste le moyen le plus rapide de cibler la bonne cause."]),
("Calage moteur : les erreurs qui coûtent cher",
 "Pourquoi le calage de distribution doit être confié à des mains expérimentées.",
 ["Le calage consiste à positionner précisément le vilebrequin et l'arbre (ou les arbres) à cames l'un par rapport à l'autre, via la courroie ou la chaîne de distribution, en respectant des repères très précis fournis par le constructeur.",
  "Un calage décalé, même d'une seule dent sur la poulie, suffit à désynchroniser l'ouverture des soupapes par rapport à la position des pistons, ce qui dégrade fortement les performances et peut, sur certains moteurs, provoquer un contact piston-soupape.",
  "Les erreurs les plus fréquentes viennent d'un outillage de calage inadapté, de repères mal identifiés, ou du vilebrequin qui tourne légèrement pendant la pose de la courroie sans que l'opérateur ne le remarque.",
  "Après un remplacement de distribution, un bruit moteur inhabituel, un voyant moteur allumé ou une perte de puissance franche doivent immédiatement faire suspecter un problème de calage et ramener le véhicule au garage.",
  "C'est une opération où l'expérience et le respect scrupuleux de la procédure constructeur comptent davantage que la rapidité d'exécution."]),
("Entretien du turbo : les bons réflexes",
 "Quelques habitudes simples prolongent nettement la durée de vie d'un turbocompresseur.",
 ["Le turbo tourne à très haute vitesse et à haute température, lubrifié et refroidi par l'huile moteur. Une huile de qualité, changée aux intervalles recommandés, est la première protection du turbo.",
  "Après un trajet soutenu, laisser le moteur tourner au ralenti 30 secondes à une minute avant de le couper permet à l'huile de continuer à refroidir le turbo, évitant qu'elle ne carbonise au contact des parties les plus chaudes.",
  "À froid, il vaut mieux éviter de solliciter fortement le moteur dès le démarrage : laisser l'huile atteindre sa température de fonctionnement limite l'usure des paliers du turbo.",
  "Un sifflement inhabituel, une fumée bleue ou une perte de puissance peuvent signaler une fuite d'huile vers l'admission ou l'échappement, ou un jeu excessif dans les paliers.",
  "Un entretien régulier du filtre à air et du circuit d'admission limite aussi l'usure prématurée des aubes du turbo par des particules abrasives."]),
("Démarrage difficile à froid : les causes possibles",
 "Un moteur qui peine à démarrer le matin n'a pas toujours la même origine.",
 ["Une batterie affaiblie est la cause la plus fréquente, surtout en hiver où le froid réduit sa capacité : un démarreur qui tourne lentement est souvent le premier signe.",
  "Sur les moteurs diesel, des bougies de préchauffage usées ou un relais de préchauffage défaillant allongent nettement le temps nécessaire avant un démarrage franc.",
  "Un filtre à carburant encrassé ou de l'eau présente dans le circuit diesel peut aussi gêner le démarrage par temps froid, le gazole devenant plus visqueux.",
  "Côté essence, des bougies d'allumage usées ou une pompe à carburant fatiguée qui peine à monter en pression peuvent rendre le démarrage à froid capricieux.",
  "Si le problème est récurrent uniquement par temps froid, un contrôle de la batterie, des bougies et, sur diesel, du système de préchauffage permet généralement d'identifier rapidement la cause."]),
],
"electricite": [
("Batterie qui se décharge vite : les causes courantes",
 "Pourquoi une batterie se vide-t-elle plus vite que d'habitude, et comment limiter le phénomène.",
 ["Une batterie vieillissante perd progressivement sa capacité à retenir la charge : au-delà de 4 à 5 ans, ce vieillissement naturel devient une cause très probable si aucune autre anomalie n'est détectée.",
  "Une consommation parasite — un plafonnier resté allumé, un appareil branché en permanence, ou un module électronique qui ne se met pas correctement en veille — peut vider une batterie en une nuit.",
  "Des bornes de batterie oxydées ou mal serrées créent une résistance de contact qui perturbe aussi bien la charge que la décharge.",
  "Un alternateur qui recharge mal, même partiellement, laisse la batterie fonctionner en déficit permanent : elle finit par ne plus tenir la charge correctement.",
  "De nombreux garages et accessoiristes peuvent tester gratuitement une batterie et l'alternateur : un diagnostic rapide permet souvent de trancher entre batterie fatiguée et problème de charge."]),
("Alternateur défectueux : comment le reconnaître",
 "L'alternateur recharge la batterie en roulant ; sa panne se manifeste de façon assez caractéristique.",
 ["Le voyant batterie allumé au tableau de bord pendant la conduite est le signe le plus direct d'un problème de charge, qu'il vienne de l'alternateur lui-même ou de sa courroie d'entraînement.",
  "Un éclairage qui faiblit ou qui varie en intensité, surtout au ralenti, traduit souvent une tension de charge insuffisante.",
  "Des équipements électriques qui fonctionnent de façon erratique (vitres électriques lentes, autoradio qui redémarre) peuvent aussi accompagner une panne d'alternateur.",
  "Un bruit de grincement ou de sifflement provenant de l'avant du moteur évoque plutôt la courroie d'accessoires ou le galet tendeur associé à l'alternateur.",
  "Sans intervention, la batterie finit par se décharger complètement et le véhicule ne redémarre plus : un contrôle de la tension de charge au multimètre (idéalement entre 13,5 et 14,5 volts moteur tournant) permet de confirmer rapidement le diagnostic."]),
("Voyant moteur allumé : que faire en premier ?",
 "Ce voyant orange au tableau de bord ne doit ni être paniqué, ni être ignoré.",
 ["Un voyant moteur fixe signale généralement un défaut détecté par le calculateur, sans urgence immédiate : il est possible de continuer à rouler prudemment jusqu'au prochain contrôle, en évitant les sollicitations fortes du moteur.",
  "Un voyant moteur clignotant, en revanche, indique souvent des ratés d'allumage actifs qui peuvent endommager le catalyseur en quelques minutes seulement : il vaut mieux lever le pied, voire s'arrêter dès que possible.",
  "La première étape utile reste la lecture des codes défauts avec une valise OBD2, qui oriente directement vers le système concerné (allumage, injection, émissions, capteurs).",
  "Certains défauts, comme un bouchon de réservoir mal fermé, déclenchent le voyant pour des raisons bénignes ; d'autres, comme une sonde lambda ou un capteur de vilebrequin défaillant, nécessitent une intervention plus rapide.",
  "Dans le doute, mieux vaut faire lire les codes rapidement plutôt que de rouler plusieurs semaines avec le voyant allumé sans savoir ce qu'il signale."]),
("Les fusibles grillés : comment diagnostiquer",
 "Un fusible grillé coupe net une fonction électrique, mais sa cause mérite d'être recherchée.",
 ["Chaque fusible protège un circuit précis : vitres électriques, autoradio, feux, climatisation... La boîte à fusibles, souvent sous le capot et dans l'habitacle, est accompagnée d'un schéma identifiant chaque fusible.",
  "Un fusible visiblement noirci ou dont le petit filament métallique est rompu confirme la panne ; un multimètre en mode continuité permet de le vérifier plus précisément si le doute persiste.",
  "Remplacer systématiquement par un fusible de même ampérage est essentiel : un fusible surdimensionné ne protège plus correctement le circuit contre un court-circuit.",
  "Si le nouveau fusible grille à nouveau rapidement, cela indique un court-circuit ou une surcharge réelle dans le circuit concerné, qu'il faut rechercher plutôt que de continuer à remplacer le fusible.",
  "Un câblage endommagé par des rongeurs, une installation d'accessoires mal réalisée, ou un composant électrique défaillant sont les causes les plus fréquentes de fusibles qui grillent de façon répétée."]),
("Problèmes de démarreur : symptômes et solutions",
 "Entre batterie faible et démarreur fatigué, la distinction n'est pas toujours évidente.",
 ["Un simple clic au moment de tourner la clé, sans que le moteur ne tourne, évoque souvent un démarreur fatigué (charbons usés, solénoïde défaillant) plutôt qu'une batterie à plat, qui provoque généralement un silence complet.",
  "Un démarreur qui tourne mais qui n'entraîne pas le moteur traduit souvent un pignon ou une couronne de démarreur usée, qui ne s'engrènent plus correctement.",
  "Un bruit de grincement métallique au démarrage, différent du ronronnement habituel, est également un signe classique d'usure du démarreur.",
  "Avant de remplacer le démarreur, il reste utile de vérifier l'état de charge de la batterie et la propreté des cosses : un mauvais contact électrique peut imiter les symptômes d'un démarreur défaillant.",
  "Un démarreur qui peine de façon intermittente, surtout par temps chaud après un trajet, évoque souvent un composant interne qui se dilate et perd son contact électrique — signe qu'un remplacement devient nécessaire."]),
("Comprendre le circuit de charge de la voiture",
 "Batterie, alternateur et régulateur travaillent ensemble pour garder le véhicule alimenté.",
 ["La batterie fournit l'énergie nécessaire au démarrage et alimente les équipements moteur coupé ; une fois le moteur lancé, c'est l'alternateur qui prend le relais pour alimenter le véhicule et recharger la batterie.",
  "Le régulateur de tension, souvent intégré à l'alternateur, ajuste en permanence la tension de charge pour éviter de sous-charger ou de surcharger la batterie selon les besoins électriques du moment.",
  "Une tension de charge trop basse laisse la batterie se décharger progressivement malgré la conduite ; une tension trop élevée peut, à l'inverse, user prématurément la batterie et les équipements électroniques.",
  "La courroie qui entraîne l'alternateur doit rester correctement tendue : une courroie détendue ou glissante réduit la vitesse de l'alternateur et donc la puissance de charge disponible.",
  "Un contrôle du circuit de charge fait généralement partie des vérifications de base lors d'une révision, car une anomalie ici finit toujours par affecter la fiabilité globale du véhicule."]),
("Capteurs électroniques : rôle et pannes fréquentes",
 "Les voitures modernes s'appuient sur des dizaines de capteurs pour fonctionner correctement.",
 ["Le capteur de position vilebrequin informe le calculateur de la position exacte du moteur ; sa défaillance peut empêcher purement et simplement le démarrage.",
  "La sonde lambda mesure la teneur en oxygène des gaz d'échappement et permet d'ajuster finement le mélange air/carburant ; une sonde encrassée ou vieillissante augmente la consommation et les émissions polluantes.",
  "Le capteur de débit d'air (débitmètre) mesure la quantité d'air admise dans le moteur ; encrassé, il fausse les calculs d'injection et peut provoquer des à-coups ou une perte de puissance.",
  "Les capteurs de température (moteur, air d'admission) influencent directement le mélange et le déclenchement du ventilateur de refroidissement ; une valeur erronée peut provoquer surconsommation ou surchauffe apparente.",
  "La majorité de ces capteurs peuvent être testés et leurs codes défauts lus avec une valise de diagnostic, ce qui évite de les remplacer à l'aveugle les uns après les autres."]),
("Phares et éclairage : entretien et remplacement",
 "Un éclairage en bon état est une question de sécurité autant que de confort.",
 ["Les ampoules halogènes, les plus courantes, perdent en luminosité avec l'âge avant de griller complètement ; il est conseillé de remplacer les deux ampoules d'un même essieu en même temps pour garder un éclairage homogène.",
  "Les optiques en plastique ont tendance à jaunir et à s'opacifier avec le temps sous l'effet des UV, ce qui réduit sérieusement la portée de l'éclairage même avec des ampoules neuves : un polissage régulier des optiques peut redonner une bonne partie de leur transparence.",
  "Sur les véhicules équipés de phares au xénon ou LED, une panne est plus souvent liée au ballast ou au module électronique qu'à la source lumineuse elle-même, et nécessite généralement un diagnostic plus poussé.",
  "Un réglage correct des phares évite d'éblouir les autres usagers tout en garantissant une bonne visibilité : un contrôle du réglage est recommandé après tout remplacement d'ampoule ou de suspension avant.",
  "Vérifier régulièrement feux de position, clignotants, feux de recul et feux stop fait partie des contrôles de sécurité les plus simples et les plus rapides à réaliser soi-même."]),
("Climatisation qui ne refroidit plus : causes électriques",
 "Au-delà du simple manque de gaz, plusieurs pannes électriques peuvent expliquer une clim qui ne refroidit plus.",
 ["Le compresseur de climatisation est entraîné électriquement via un embrayage magnétique ; si cet embrayage ne s'enclenche plus (fusible grillé, relais défaillant, bobine usée), le compresseur ne tourne plus du tout.",
  "Un pressostat qui coupe le circuit par sécurité en cas de pression anormale (trop haute ou trop basse) peut empêcher le compresseur de s'enclencher, souvent en lien avec un niveau de gaz insuffisant.",
  "Le ventilateur du condenseur, situé devant le radiateur, doit tourner pour évacuer la chaleur ; s'il est en panne, la climatisation perd beaucoup en efficacité, surtout à l'arrêt ou en circulation lente.",
  "Un capteur de température d'habitacle défaillant peut aussi fausser la régulation automatique de la climatisation sur les systèmes électroniques, donnant une impression de panne alors que le système fonctionne partiellement.",
  "Un contrôle avec une station de climatisation permet de vérifier à la fois la pression du circuit et le bon fonctionnement électrique de chaque composant, plutôt que de recharger en gaz à l'aveugle."]),
("Multiplexage et calculateurs : notions de base",
 "Comprendre, sans jargon excessif, comment les calculateurs communiquent entre eux.",
 ["Une voiture moderne embarque plusieurs dizaines de calculateurs (moteur, freinage, airbags, confort...) qui doivent échanger des informations en permanence sans multiplier les kilomètres de câblage.",
  "Le multiplexage consiste à faire circuler ces informations sur un nombre réduit de lignes partagées, le plus souvent via un réseau appelé bus CAN, chaque calculateur lisant uniquement les messages qui le concernent.",
  "Cette architecture explique pourquoi un simple problème de masse ou de connecteur sur le réseau peut provoquer des symptômes multiples et apparemment sans lien (vitres, éclairage, instruments de bord qui dysfonctionnent ensemble).",
  "Les valises de diagnostic modernes dialoguent directement avec ces calculateurs via le bus, ce qui permet de lire non seulement des codes défauts, mais aussi des paramètres en temps réel très détaillés.",
  "Une mise à jour logicielle d'un calculateur peut parfois résoudre des dysfonctionnements électroniques sans qu'aucune pièce ne soit remplacée, un point à ne pas négliger avant de se lancer dans un remplacement de capteur."]),
],
"diagnostic": [
("Qu'est-ce qu'une valise de diagnostic OBD2 ?",
 "Un outil devenu incontournable pour comprendre ce que dit vraiment le calculateur moteur.",
 ["Une valise OBD2 se branche sur la prise de diagnostic normalisée présente dans l'habitacle de tous les véhicules depuis le milieu des années 2000, et dialogue avec les calculateurs du véhicule.",
  "Elle permet de lire les codes défauts stockés en mémoire, d'effacer le voyant moteur une fois le problème corrigé, et souvent de visualiser des paramètres en temps réel (régime moteur, température, richesse du mélange...).",
  "Les modèles grand public, souvent peu coûteux, couvrent les fonctions OBD2 génériques communes à toutes les marques ; les valises professionnelles ajoutent un accès aux fonctions spécifiques constructeur, bien plus détaillées.",
  "Un code défaut seul ne donne jamais une certitude absolue sur la pièce à changer : il indique un symptôme électronique (par exemple un mélange trop pauvre) qui peut avoir plusieurs origines mécaniques possibles.",
  "La valise reste un excellent point de départ pour orienter un diagnostic, mais elle doit être complétée par une vérification physique des éléments suspectés avant tout remplacement de pièce."]),
("Lire et effacer les codes défauts : le guide",
 "La procédure de base, étape par étape, pour exploiter une valise OBD2.",
 ["Le contact doit généralement être mis sans démarrer le moteur avant de brancher la valise, selon les modèles ; certaines valises nécessitent que le moteur tourne pour certaines fonctions avancées.",
  "Une fois connectée, la valise interroge automatiquement les différents calculateurs du véhicule et affiche la liste des codes défauts présents, souvent accompagnés d'une courte description générique.",
  "Chaque code suit une nomenclature standardisée (par exemple P0171 pour un mélange trop pauvre sur la banque 1) qui permet de rechercher facilement des informations complémentaires fiables.",
  "Effacer un code sans avoir corrigé la cause réelle ne résout rien : le défaut, s'il persiste, finira par redéclencher le voyant après quelques cycles de conduite.",
  "Après une réparation, effacer les codes permet de vérifier que le défaut ne revient pas lors des trajets suivants, confirmant ainsi l'efficacité de l'intervention réalisée."]),
("Code P0300 : ratés d'allumage, que faire ?",
 "L'un des codes les plus fréquents, qui mérite une attention particulière.",
 ["Le code P0300 signale des ratés d'allumage détectés de façon aléatoire sur plusieurs cylindres, sans pouvoir en isoler un seul en particulier (contrairement à un P0301, P0302... qui cible un cylindre précis).",
  "Les causes les plus courantes incluent des bougies d'allumage usées, des bobines d'allumage défaillantes, des injecteurs encrassés, ou une baisse de compression touchant plusieurs cylindres.",
  "Un raté d'allumage laisse passer du carburant non brûlé dans l'échappement, ce qui peut endommager rapidement le catalyseur si le problème n'est pas corrigé : un voyant moteur clignotant associé à ce code impose de lever le pied immédiatement.",
  "Un contrôle visuel des bougies et des bobines, ainsi qu'un test de compression si nécessaire, permettent généralement de cerner rapidement l'origine du problème.",
  "Il ne faut jamais ignorer ce code en espérant qu'il disparaisse de lui-même : les ratés d'allumage répétés finissent presque toujours par endommager des composants plus coûteux à remplacer."]),
("Les capteurs les plus souvent en cause",
 "Un petit tour d'horizon des capteurs qui déclenchent le plus fréquemment le voyant moteur.",
 ["La sonde lambda (ou sonde à oxygène) figure parmi les capteurs les plus souvent défaillants, en particulier sur les véhicules à kilométrage élevé, et provoque fréquemment des codes liés à la richesse du mélange.",
  "Le capteur de débit d'air (débitmètre) s'encrasse progressivement, surtout si le filtre à air est mal entretenu, et fausse les calculs d'injection sans forcément provoquer un code défaut immédiatement évident.",
  "Le capteur de position de l'arbre à cames ou du vilebrequin, lorsqu'il faiblit, peut provoquer des démarrages difficiles ou des calages moteur avant d'enregistrer un code clair.",
  "Le capteur de pression du turbo (sur moteurs suralimentés) est également une source fréquente de perte de puissance accompagnée de codes spécifiques à la suralimentation.",
  "Avant de remplacer un capteur sur la seule foi d'un code défaut, il reste utile de vérifier son câblage et ses connecteurs : un mauvais contact imite souvent une panne de capteur alors que la pièce elle-même est saine."]),
("Diagnostic sans valise : les signes à observer",
 "Tout le monde n'a pas de valise OBD sous la main ; l'observation reste un outil précieux.",
 ["Le comportement du moteur au ralenti (régime stable ou qui varie, vibrations inhabituelles) donne déjà de nombreuses indications sur l'état général de la combustion.",
  "La couleur et l'odeur de la fumée d'échappement, la présence de dépôts sur les bougies une fois démontées, ou une odeur d'essence ou de liquide de refroidissement dans l'habitacle sont autant d'indices précieux.",
  "Le comportement à l'accélération (hésitations, à-coups, perte de puissance progressive ou soudaine) permet souvent de situer le problème entre alimentation, allumage et admission.",
  "Les bruits anormaux, qu'ils proviennent du moteur, de la transmission ou du freinage, orientent également vers des zones précises à inspecter en priorité.",
  "Cette observation attentive ne remplace pas un diagnostic électronique complet, mais elle permet souvent de décrire précisément le problème à un mécanicien, ce qui accélère grandement l'intervention."]),
("Comprendre les données en temps réel (live data)",
 "Au-delà des codes défauts, les valises avancées permettent d'observer le moteur en direct.",
 ["Le mode « données en temps réel » affiche en continu des paramètres comme le régime moteur, la température, la richesse du mélange, la pression d'admission ou la position du papillon des gaz.",
  "Observer ces valeurs pendant un essai routier permet de repérer des anomalies qui n'apparaissent pas forcément au ralenti, comme un capteur qui dérive uniquement en charge ou à haut régime.",
  "Comparer la valeur mesurée par un capteur à la valeur attendue (par exemple la température moteur affichée versus la réalité ressentie) aide à confirmer ou écarter un capteur défaillant.",
  "Les graphiques de tendance, disponibles sur la plupart des valises un peu évoluées, rendent plus visibles les variations brutales ou les dérives progressives qu'un simple chiffre instantané ne montre pas toujours.",
  "Cette approche demande un peu plus d'expérience que la simple lecture de codes, mais elle est souvent décisive pour confirmer un diagnostic avant de remplacer une pièce coûteuse."]),
("Fausses alertes : quand ignorer un code",
 "Tous les codes défauts ne se valent pas, et certains disparaissent d'eux-mêmes.",
 ["Un bouchon de réservoir mal revissé déclenche très fréquemment un code lié à l'étanchéité du circuit d'évaporation des vapeurs d'essence, sans aucune gravité réelle.",
  "Un code ponctuel enregistré après un plein d'un carburant de mauvaise qualité ou après une courte panne de capteur transitoire peut disparaître de lui-même après quelques cycles de conduite sans anomalie persistante.",
  "Il est toutefois risqué de supposer systématiquement qu'un code est une fausse alerte : la prudence recommande de vérifier au moins une fois que le défaut ne se répète pas avant de l'ignorer durablement.",
  "Un voyant moteur qui clignote, lui, ne doit jamais être considéré comme une fausse alerte : il signale presque toujours un problème actif qui peut endommager le catalyseur.",
  "En cas de doute, un contrôle rapide chez un professionnel permet de distinguer un code bénin d'un défaut qui mérite une intervention, sans attendre une panne plus sérieuse."]),
("Les applications mobiles de diagnostic : utiles ou pas ?",
 "De nombreuses applications promettent un diagnostic complet depuis un smartphone ; qu'en est-il vraiment ?",
 ["Associées à un petit boîtier Bluetooth ou Wi-Fi branché sur la prise OBD2, ces applications permettent de lire les codes défauts génériques et d'afficher certains paramètres en temps réel, souvent de façon plus visuelle qu'une valise classique.",
  "Elles sont généralement suffisantes pour un premier niveau de diagnostic : comprendre pourquoi le voyant moteur s'est allumé, ou surveiller la température et la consommation lors d'un trajet.",
  "Leurs limites apparaissent sur les fonctions avancées spécifiques à chaque constructeur (codages, réinitialisations, calibrations), généralement réservées aux valises professionnelles ou aux outils de marque.",
  "La qualité du boîtier Bluetooth utilisé influence beaucoup la fiabilité des données affichées : un boîtier bas de gamme peut donner des informations incomplètes ou légèrement erronées.",
  "Pour un usage personnel et une surveillance régulière du véhicule, ces solutions représentent un excellent rapport qualité-prix, sans toutefois remplacer totalement un diagnostic professionnel complet."]),
("Diagnostic avant achat d'occasion : les points clés",
 "Quelques vérifications simples permettent d'éviter de mauvaises surprises après l'achat.",
 ["Un essai routier suffisamment long, moteur froid au départ, permet d'observer le comportement à froid (démarrage, fumées, bruits) qui révèle souvent plus d'informations qu'un simple tour de pâté de maisons moteur déjà chaud.",
  "La lecture des codes défauts avec une valise, même basique, permet de repérer d'éventuels défauts actifs ou effacés récemment juste avant la visite, un signe qui doit interpeller.",
  "Un test de compression, lorsqu'il est possible de le réaliser, donne une indication fiable sur l'état interne du moteur, particulièrement utile sur un véhicule à kilométrage élevé.",
  "L'examen du carnet d'entretien, avec une attention particulière portée au remplacement de la courroie de distribution et à la régularité des vidanges, renseigne beaucoup sur le soin apporté au véhicule.",
  "Enfin, un contrôle visuel sous le véhicule (fuites, traces de chocs, état des soufflets de cardan et d'amortisseurs) complète utilement le diagnostic avant de s'engager sur l'achat."]),
("Normes OBD2 vs EOBD : les différences",
 "Deux standards proches, mais pas totalement identiques, qu'il est utile de connaître.",
 ["OBD2 est le standard de diagnostic embarqué utilisé notamment en Amérique du Nord, imposant depuis le milieu des années 1990 une prise et des protocoles de communication normalisés sur les véhicules essence puis diesel.",
  "EOBD est son équivalent européen, introduit un peu plus tard, qui reprend largement les mêmes principes et la même prise de diagnostic, avec quelques adaptations réglementaires propres au marché européen.",
  "Dans la pratique, la grande majorité des valises de diagnostic modernes gèrent indifféremment les deux standards, rendant la distinction peu visible pour l'utilisateur final.",
  "Les codes défauts génériques (commençant par P0) restent globalement compatibles entre les deux standards, ce qui permet d'utiliser les mêmes bases de données de codes des deux côtés de l'Atlantique.",
  "La différence se ressent surtout sur les fonctions avancées spécifiques à chaque constructeur, qui dépendent davantage du marché d'origine du véhicule que du standard OBD2 ou EOBD lui-même."]),
],
"carrosserie": [
("Petites rayures : les réparer soi-même",
 "Un stylo retouche et un peu de patience suffisent souvent pour les rayures superficielles.",
 ["Une rayure superficielle qui n'atteint que le vernis peut souvent être atténuée avec un simple polish abrasif, sans qu'il soit nécessaire de repeindre la zone concernée.",
  "Lorsque la rayure atteint la couche de peinture colorée, un stylo retouche de la teinte exacte du véhicule (code couleur généralement indiqué sur une plaque dans le compartiment moteur ou la portière) permet de combler le défaut.",
  "Il est important de bien nettoyer et dégraisser la zone avant application, puis de laisser sécher chaque couche avant d'appliquer la suivante, en respectant les temps indiqués sur le produit.",
  "Une fois la retouche sèche, un léger ponçage très fin suivi d'un polish permet d'harmoniser la brillance avec le reste de la carrosserie.",
  "Pour une rayure profonde qui atteint le métal, il vaut mieux intervenir rapidement afin d'éviter l'apparition de rouille, même si la réparation reste esthétiquement limitée sans intervention professionnelle."]),
("Rouille sur la carrosserie : comment l'arrêter",
 "Détecter et traiter la rouille tôt évite des réparations bien plus lourdes par la suite.",
 ["La rouille apparaît généralement aux endroits où la peinture ou le revêtement anticorrosion ont été endommagés : impacts de gravillons, rayures profondes, ou zones mal protégées d'origine comme le bas de caisse.",
  "Dès les premiers points de rouille superficielle, un ponçage léger jusqu'au métal sain, suivi d'un traitement antirouille (convertisseur de rouille ou apprêt spécifique), permet de stopper la progression avant qu'elle ne s'étende.",
  "La rouille perforante, qui a traversé la tôle, nécessite généralement une réparation plus poussée : découpe de la zone touchée, soudure d'une pièce neuve ou application de résine renforcée selon l'ampleur des dégâts.",
  "Les zones les plus exposées (passages de roues, bas de portières, dessous de caisse) méritent une inspection régulière, en particulier après des hivers où le sel de déneigement accélère fortement la corrosion.",
  "Un traitement anticorrosion préventif appliqué sous caisse tous les quelques années reste l'une des protections les plus efficaces pour retarder l'apparition de la rouille, surtout dans les régions humides."]),
("Débosselage sans peinture : la technique PDR",
 "Une méthode qui permet de réparer de nombreux impacts sans repeindre.",
 ["Le débosselage sans peinture (PDR, pour « paintless dent repair ») consiste à repousser délicatement la tôle depuis l'intérieur à l'aide d'outils spécifiques, sans avoir à poncer ni repeindre la zone.",
  "Cette technique fonctionne particulièrement bien sur les bosses de grêle ou les petits chocs de parking, à condition que la peinture d'origine ne soit pas fissurée ni écaillée au niveau de l'impact.",
  "Elle demande une grande dextérité et un bon éclairage pour repérer précisément les contours de la bosse, ce qui explique pourquoi elle est généralement confiée à des techniciens spécialisés plutôt que tentée soi-même sur une pièce visible.",
  "L'un des grands avantages du PDR est de conserver la peinture d'origine du véhicule, ce qui évite tout risque de différence de teinte avec une retouche de peinture classique.",
  "Toutes les bosses ne sont pas éligibles : un pli trop marqué, une tôle trop étirée ou un accès impossible depuis l'intérieur de la pièce limitent parfois l'efficacité de la méthode."]),
("Choisir la bonne peinture pour retouches",
 "Un détail essentiel pour que la retouche se fonde dans la carrosserie existante.",
 ["Le code couleur exact du véhicule, propre à chaque teinte et parfois même à chaque nuance d'une même couleur selon l'année de fabrication, se trouve généralement sur une plaque signalétique dans le compartiment moteur, le coffre ou l'encadrement de porte.",
  "Une peinture achetée sans vérifier ce code, en se basant uniquement sur l'impression visuelle de la couleur, donne presque toujours un résultat décevant une fois sèche, avec un écart de teinte visible sous certains angles de lumière.",
  "Pour les teintes métallisées ou nacrées, l'application se fait généralement en plusieurs couches : apprêt, couleur de base, puis vernis de protection, chaque couche nécessitant un temps de séchage respecté avant la suivante.",
  "La température et l'humidité ambiantes influencent fortement le résultat final : il est préférable d'effectuer une retouche de peinture dans un endroit tempéré, à l'abri du vent et de la poussière.",
  "Pour une surface réduite, un stylo ou un spray retouche suffit généralement ; au-delà d'une certaine taille, une retouche professionnelle au pistolet donne un résultat beaucoup plus homogène et durable."]),
("Protéger sa peinture : cire, film, céramique",
 "Trois niveaux de protection, du plus simple au plus durable.",
 ["La cire reste la protection la plus accessible et la plus simple à appliquer soi-même : elle apporte brillance et une protection légère contre les salissures, mais s'use en quelques semaines et doit être renouvelée régulièrement.",
  "Les protections céramiques forment une couche beaucoup plus résistante et durable (plusieurs mois à quelques années selon les produits), offrant un excellent effet déperlant et une meilleure résistance chimique, au prix d'une application plus technique.",
  "Le film de protection transparent (PPF), appliqué généralement par des professionnels sur les zones les plus exposées (bouclier avant, bas de portières, rétroviseurs), protège physiquement la peinture contre les impacts de gravillons et les micro-rayures.",
  "Ces trois solutions ne sont pas exclusives : un film de protection peut être recouvert d'une cire ou d'un produit céramique dédié pour renforcer encore la brillance et la facilité d'entretien.",
  "Quelle que soit la protection choisie, un lavage régulier avec des produits adaptés (sans détergents trop agressifs) reste indispensable pour préserver son efficacité dans la durée."]),
("Réparer un pare-chocs fissuré",
 "Les pare-chocs modernes en plastique se réparent souvent sans remplacement complet.",
 ["La plupart des pare-chocs actuels sont en polypropylène, un plastique souple qui se fissure plutôt que de se briser net lors d'un choc léger, ce qui permet souvent une réparation plutôt qu'un remplacement complet.",
  "La réparation consiste généralement à nettoyer soigneusement la zone, à souder ou coller la fissure depuis l'arrière du pare-chocs avec des produits spécifiques, puis à combler et poncer côté visible avant peinture.",
  "Un renfort à l'arrière de la fissure (bande de fibre de verre ou agrafes plastiques selon la technique utilisée) améliore nettement la solidité de la réparation dans la durée.",
  "La finition demande un apprêt adapté au plastique, suivi de la peinture de teinte exacte et d'un vernis de protection, dans les mêmes conditions qu'une retouche de carrosserie classique.",
  "Pour un pare-chocs très endommagé, déformé en profondeur ou avec des fixations cassées, le remplacement reste parfois plus économique et plus sûr qu'une réparation complexe."]),
("Les étapes d'une bonne préparation avant peinture",
 "La qualité d'une peinture dépend presque entièrement du travail de préparation.",
 ["Un dégraissage complet de la zone à traiter élimine les résidus de cire, de graisse ou de pollution qui empêcheraient la nouvelle peinture d'adhérer correctement.",
  "Le ponçage, réalisé avec des grains progressifs, permet de créer une surface suffisamment accrocheuse pour l'apprêt tout en éliminant les défauts (rouille légère, ancienne peinture écaillée).",
  "L'application d'un apprêt adapté au support (métal nu, plastique, ancienne peinture) assure l'adhérence de la couleur et uniformise la surface avant la mise en peinture.",
  "Un masquage soigné des zones à protéger (joints, vitres, chromes) avec du ruban adhésif de qualité évite les débordements de peinture difficiles à rattraper ensuite.",
  "Négliger l'une de ces étapes, même en utilisant une peinture de bonne qualité, se traduit presque toujours par un résultat décevant : cloques, écaillage prématuré ou mauvaise adhérence."]),
("Carrosserie en aluminium : précautions particulières",
 "De plus en plus de véhicules utilisent l'aluminium, qui demande un savoir-faire spécifique.",
 ["L'aluminium se déforme différemment de l'acier : il est plus sensible aux microfissures lors d'un débosselage classique et nécessite souvent des outils et des techniques spécifiques pour éviter de fragiliser la pièce.",
  "Le soudage de l'aluminium requiert un équipement dédié (soudure MIG spécifique à l'aluminium) ainsi qu'un atelier séparé de celui réservé à l'acier, pour éviter toute contamination qui nuirait à la qualité de la soudure.",
  "Le contact direct entre aluminium et acier favorise une corrosion galvanique accélérée : les réparations doivent isoler soigneusement les deux métaux à l'aide de revêtements ou de joints appropriés.",
  "Certains panneaux en aluminium, notamment sur les véhicules haut de gamme, sont conçus pour être remplacés plutôt que réparés en cas de dommage important, en raison de la complexité technique de certaines réparations.",
  "Avant de confier une réparation de carrosserie en aluminium, il est recommandé de s'assurer que l'atelier dispose bien de l'équipement et de la certification nécessaires à ce type d'intervention."]),
("Polissage : redonner de l'éclat à sa carrosserie",
 "Le polissage élimine les micro-rayures et ravive la brillance d'origine.",
 ["Avec le temps, le vernis de la carrosserie accumule de fines micro-rayures (lavages répétés, poussière, frottements) qui ternissent progressivement l'éclat de la peinture sans qu'aucun choc ne soit en cause.",
  "Le polissage utilise une pâte légèrement abrasive, appliquée à la machine ou à la main, pour araser une infime couche de vernis et uniformiser la surface en éliminant ces micro-défauts.",
  "Il existe différents grains de pâte à polir, des plus abrasifs (pour les défauts marqués) aux plus fins (pour la finition et la brillance), à utiliser dans un ordre progressif pour un résultat optimal.",
  "Un polissage trop appuyé ou trop fréquent peut, à terme, user excessivement le vernis et exposer la couche de couleur, d'où l'importance de ne pas répéter l'opération trop souvent sans nécessité.",
  "Après un polissage, l'application d'une protection (cire ou céramique) permet de sceller le travail réalisé et de retarder l'apparition de nouvelles micro-rayures."]),
("Assurance et carrosserie : ce qu'il faut savoir",
 "Quelques repères utiles au moment de faire réparer un véhicule après un sinistre.",
 ["La plupart des contrats d'assurance tous risques couvrent les réparations de carrosserie après un accident responsable, tandis qu'une assurance au tiers ne couvre généralement que les dommages causés à un tiers, pas ceux subis par son propre véhicule.",
  "Un expert mandaté par l'assurance évalue souvent les dégâts avant d'autoriser la réparation, en particulier au-delà d'un certain montant de devis, afin de valider la cohérence entre les dommages constatés et les travaux proposés.",
  "Il est généralement possible de choisir librement son garage réparateur, même si l'assureur propose parfois un réseau de garages partenaires avec des conditions ou des délais avantageux.",
  "Conserver des photos des dommages avant réparation, ainsi que le devis détaillé et la facture finale, facilite grandement le suivi du dossier en cas de désaccord sur le montant pris en charge.",
  "En cas de doute sur l'étendue réelle des dégâts après un choc (notamment sur le châssis, non visible de l'extérieur), un contrôle technique ou un diagnostic professionnel complémentaire reste une précaution utile avant de reprendre la route."]),
],
"pneus": [
("Comment lire l'usure de ses pneus",
 "Les témoins d'usure et la forme de l'usure en disent long sur l'état du véhicule.",
 ["Chaque pneu dispose de petits témoins d'usure intégrés dans les rainures principales : lorsque la bande de roulement arrive à leur niveau (généralement 1,6 mm), le pneu doit impérativement être remplacé.",
  "Une usure centrale plus marquée que sur les côtés évoque souvent une pression de gonflage trop élevée, qui concentre le contact au sol sur le centre de la bande de roulement.",
  "À l'inverse, une usure plus marquée sur les deux épaules évoque généralement un sous-gonflage chronique, qui déforme la zone de contact au sol vers les bords du pneu.",
  "Une usure irrégulière localisée sur un seul côté (intérieur ou extérieur) pointe souvent vers un problème de géométrie (parallélisme) ou de carrossage, qu'il convient de faire contrôler.",
  "Des zones d'usure en plats ou en vagues, elles, trahissent généralement un problème de suspension ou d'équilibrage des roues plutôt qu'un simple problème de pression."]),
("Pression des pneus : pourquoi c'est si important",
 "Un réglage simple, trop souvent négligé, qui influence sécurité et consommation.",
 ["Une pression correcte, indiquée par le constructeur (généralement sur une étiquette collée dans l'encadrement de la portière conducteur), garantit une surface de contact optimale entre le pneu et la route.",
  "Un pneu sous-gonflé chauffe davantage en roulant, s'use plus vite sur les épaules, et augmente sensiblement la consommation de carburant en accroissant la résistance au roulement.",
  "Un pneu surgonflé réduit la surface de contact utile au centre de la bande de roulement, ce qui diminue l'adhérence, en particulier au freinage et dans les virages, tout en provoquant une usure centrale prématurée.",
  "La pression doit idéalement être vérifiée pneus froids (véhicule n'ayant pas roulé depuis plusieurs heures), car la pression augmente naturellement avec la chaleur générée par le roulage.",
  "Un contrôle mensuel de la pression, ainsi qu'avant tout long trajet ou changement important de charge du véhicule, reste l'une des habitudes d'entretien les plus simples et les plus rentables."]),
("Amortisseurs fatigués : les signes",
 "Des amortisseurs usés dégradent silencieusement la tenue de route et la sécurité.",
 ["Un rebond prolongé après un dos d'âne ou un nid de poule, au lieu d'un amortissement rapide et net, est l'un des signes les plus caractéristiques d'amortisseurs fatigués.",
  "Une distance de freinage qui s'allonge, sans que les plaquettes ou les disques ne soient en cause, peut s'expliquer par des amortisseurs qui ne plaquent plus correctement les roues au sol lors du freinage.",
  "Une usure irrégulière des pneus, en particulier des zones localisées plus marquées que le reste de la bande de roulement, accompagne souvent des amortisseurs en fin de vie.",
  "Un bruit de cognement sourd au passage d'une irrégularité de la route évoque parfois une butée de suspension endommagée en plus de l'amortisseur lui-même.",
  "Un test visuel simple consiste à appuyer fermement sur chaque coin du véhicule puis à relâcher : un amortisseur sain stabilise la carrosserie en un seul rebond, tandis qu'un amortisseur fatigué laisse le véhicule osciller plusieurs fois."]),
("Géométrie et parallélisme : à quoi ça sert",
 "Un réglage invisible qui influence directement l'usure des pneus et la tenue de route.",
 ["Le parallélisme désigne l'angle des roues par rapport à l'axe de la voiture ; un mauvais réglage fait « frotter » légèrement les pneus sur la route même en ligne droite, usant la bande de roulement de façon irrégulière.",
  "Un véhicule qui tire légèrement d'un côté sur une route plate, ou un volant qui n'est pas droit alors que les roues le sont, sont des signes classiques d'un parallélisme déréglé.",
  "Les chocs contre un trottoir, un nid de poule profond, ou le remplacement d'éléments de suspension sont les causes les plus fréquentes de déréglage de la géométrie.",
  "Au-delà du parallélisme, la géométrie complète inclut aussi le carrossage et le pincement, des angles qui influencent la stabilité, l'adhérence en virage et l'usure globale des pneus.",
  "Un contrôle de géométrie après tout choc notable, ou simplement tous les 20 000 à 30 000 km, permet de prévenir une usure prématurée et coûteuse du train de pneus."]),
("Pneus été, hiver ou quatre saisons : que choisir",
 "Le choix dépend avant tout du climat et de l'usage du véhicule.",
 ["Les pneus été offrent les meilleures performances (adhérence, freinage, tenue de route) au-dessus de 7°C environ, grâce à une gomme plus dure adaptée aux températures chaudes.",
  "Les pneus hiver utilisent une gomme plus souple qui reste performante en dessous de 7°C, ainsi qu'une sculpture spécifique optimisée pour la neige et les routes mouillées froides.",
  "Les pneus quatre saisons représentent un compromis raisonnable pour les régions aux hivers modérés, sans neige fréquente, mais restent globalement moins performants que des pneus dédiés dans des conditions extrêmes (forte chaleur estivale ou neige abondante).",
  "Dans les régions marocaines aux hivers doux en plaine, des pneus été ou quatre saisons de bonne qualité suffisent généralement, tandis que les zones de montagne enneigées justifient davantage des pneus hiver ou des équipements spécifiques.",
  "Quel que soit le choix, la qualité et l'état général du pneu (âge, usure, pression) restent au moins aussi déterminants pour la sécurité que la catégorie du pneu elle-même."]),
("Bruits de suspension : les causes fréquentes",
 "Grincements, claquements, cognements : un petit guide pour s'y retrouver.",
 ["Un claquement sec au passage d'un dos d'âne ou d'un nid de poule évoque souvent une biellette de barre stabilisatrice usée, une pièce peu coûteuse mais fréquemment sollicitée.",
  "Un grincement continu en roulant à faible vitesse peut provenir d'une rotule de suspension qui manque de graisse ou commence à s'user, nécessitant un contrôle avant qu'elle ne se dégrade davantage.",
  "Un bruit de cognement sourd et grave, surtout sur des routes dégradées, évoque parfois une butée de suspension ou un amortisseur en fin de vie, comme évoqué pour l'usure des amortisseurs.",
  "Un cliquetis métallique qui varie avec la vitesse du véhicule peut aussi provenir d'un élément mal fixé dans le compartiment moteur ou sous la caisse, sans lien direct avec la suspension elle-même.",
  "Localiser précisément l'origine d'un bruit de suspension demande souvent un essai sur route accompagné d'un contrôle visuel sur pont élévateur, les pièces concernées n'étant pas toujours visibles depuis le dessous du véhicule à l'œil nu."]),
("Rotation des pneus : pourquoi et quand",
 "Une opération simple qui prolonge sensiblement la durée de vie du train de pneus.",
 ["Les pneus avant et arrière ne s'usent généralement pas de la même façon : les pneus avant, souvent moteurs et directeurs, s'usent plus vite que les pneus arrière sur la plupart des véhicules à traction.",
  "La rotation consiste à intervertir les pneus avant et arrière (parfois aussi gauche-droite selon le type de pneu) à intervalles réguliers, afin d'homogénéiser leur usure et de prolonger leur durée de vie globale.",
  "Un intervalle de rotation tous les 10 000 à 12 000 km, ou à chaque vidange, est une fréquence couramment recommandée, à ajuster selon les préconisations du fabricant de pneus.",
  "Les pneus asymétriques ou directionnels, identifiables par des marquages spécifiques sur le flanc, ne peuvent être permutés que selon des règles précises (gauche-droite impossible pour certains pneus directionnels).",
  "Une rotation régulière, associée à une pression correcte, reste l'un des moyens les plus économiques de retarder le remplacement complet du train de pneus."]),
("Jantes voilées : symptômes et solutions",
 "Une jante déformée peut passer longtemps inaperçue avant de se manifester clairement.",
 ["Une vibration dans le volant qui s'accentue à une vitesse précise, puis qui s'atténue au-delà, évoque souvent une jante voilée ou un déséquilibrage plutôt qu'un problème de pneu lui-même.",
  "Un choc contre un trottoir ou un nid de poule profond, même sans crevaison immédiate, peut suffire à déformer légèrement une jante, surtout sur les jantes en alliage plus fragiles que l'acier.",
  "Un contrôle visuel attentif, roue démontée, permet parfois de repérer une déformation à l'œil nu en faisant tourner la roue devant un repère fixe ; un contrôle sur banc d'équilibrage la confirme plus précisément.",
  "Selon l'ampleur du voile, certaines jantes en alliage peuvent être redressées par un spécialiste, tandis qu'une déformation trop importante ou une fissure imposent un remplacement pur et simple pour des raisons de sécurité.",
  "Rouler longtemps avec une jante voilée use prématurément le pneu monté dessus et peut, dans les cas sévères, fragiliser la jante jusqu'à la rupture."]),
("Durée de vie d'un pneu : les facteurs qui comptent",
 "Au-delà du kilométrage affiché par les fabricants, plusieurs facteurs influencent la longévité réelle.",
 ["Le style de conduite influence énormément l'usure : accélérations et freinages brusques, virages pris rapidement, usent nettement plus vite la gomme qu'une conduite souple et anticipée.",
  "Une pression mal réglée, qu'elle soit trop basse ou trop haute, réduit sensiblement la durée de vie du pneu en concentrant l'usure sur des zones précises de la bande de roulement.",
  "L'âge du pneu compte autant que son usure visible : même peu roulé, un pneu de plus de 8 à 10 ans voit sa gomme durcir et perdre en souplesse, ce qui dégrade l'adhérence réelle malgré une sculpture encore présente.",
  "Un déséquilibre ou un problème de géométrie non corrigé accélère nettement l'usure localisée d'un pneu, parfois de façon spectaculaire en quelques milliers de kilomètres seulement.",
  "Le stockage des pneus non montés (saisonniers) à l'abri de la lumière directe et de la chaleur excessive préserve également leurs propriétés plus longtemps que s'ils restent exposés en extérieur."]),
("Crevaison : réparer ou remplacer ?",
 "Toutes les crevaisons ne se valent pas, et certaines imposent un remplacement par sécurité.",
 ["Une crevaison causée par un objet pointu (clou, vis) situmay dans la zone centrale de la bande de roulement, de petit diamètre, peut généralement être réparée par une mèche ou une rustine posée de l'intérieur par un professionnel.",
  "Une perforation sur le flanc du pneu, zone qui travaille énormément en flexion, n'est en revanche jamais réparable de façon fiable et impose systématiquement un remplacement pour des raisons de sécurité.",
  "Rouler, même brièvement, avec un pneu complètement à plat peut endommager irrémédiablement la carcasse interne, rendant toute réparation ultérieure impossible même si la crevaison elle-même était réparable.",
  "Sur les véhicules équipés de pneus run-flat (capables de rouler à plat sur une distance limitée), les règles de réparation sont généralement plus strictes, beaucoup de fabricants recommandant un remplacement systématique après une perte de pression notable.",
  "En cas de doute sur la réparabilité d'une crevaison, un contrôle par un professionnel reste indispensable : une réparation mal réalisée peut provoquer une défaillance brutale du pneu en roulant."]),
],
"entretien": [
("À quelle fréquence faire la vidange ?",
 "Un repère simple, mais qui varie selon le type d'huile et l'usage du véhicule.",
 ["Les intervalles de vidange recommandés varient généralement entre 5 000 et 15 000 km selon le type d'huile utilisée (minérale, semi-synthèse, synthèse) et les préconisations spécifiques du constructeur.",
  "Une conduite essentiellement urbaine, avec de nombreux trajets courts et des arrêts fréquents, sollicite davantage l'huile qu'une conduite principalement autoroutière, ce qui peut justifier un intervalle plus resserré.",
  "Au-delà du kilométrage, la durée depuis la dernière vidange compte également : une huile vieillit chimiquement même peu utilisée, un intervalle maximal d'un an étant souvent recommandé même pour les petits rouleurs.",
  "Le niveau d'huile doit être vérifié régulièrement entre deux vidanges, surtout sur les moteurs turbocompressés qui ont tendance à consommer légèrement plus d'huile que les moteurs atmosphériques.",
  "Respecter scrupuleusement les intervalles de vidange reste l'un des gestes d'entretien les plus simples et les plus efficaces pour prolonger la durée de vie du moteur."]),
("Choisir la bonne huile moteur",
 "Viscosité, normes et type de moteur : les critères essentiels à connaître.",
 ["La viscosité, indiquée par un code comme 5W-30 ou 10W-40, décrit le comportement de l'huile à froid (premier chiffre) et à chaud (second chiffre) ; elle doit impérativement correspondre aux préconisations du constructeur.",
  "Les normes constructeur (ACEA, API, ou des spécifications propres à chaque marque) garantissent que l'huile répond aux exigences techniques précises du moteur, notamment en matière de protection du catalyseur ou du filtre à particules.",
  "Une huile 100% synthèse offre généralement une meilleure protection à froid et une plus grande stabilité dans le temps qu'une huile minérale ou semi-synthèse, au prix d'un coût plus élevé.",
  "Utiliser une huile non conforme aux spécifications du constructeur, même de bonne qualité générale, peut dans certains cas endommager le filtre à particules ou réduire la durée de vie de certains composants moteur.",
  "En cas de doute sur l'huile adaptée à un véhicule précis, le manuel du propriétaire ou un professionnel reste la référence la plus fiable, bien plus que les indications génériques affichées en rayon."]),
("Filtre à air encrassé : conséquences et remplacement",
 "Un élément simple à entretenir, mais dont l'impact sur le moteur est réel.",
 ["Le filtre à air protège le moteur des poussières et particules présentes dans l'air admis ; avec le temps, il s'encrasse progressivement et laisse passer moins d'air vers les cylindres.",
  "Un filtre encrassé appauvrit l'admission d'air, ce qui peut entraîner une perte de puissance, une surconsommation de carburant, et dans les cas extrêmes des fumées noires à l'échappement sur les moteurs à injection mal adaptée.",
  "Le remplacement est généralement simple et rapide, accessible même sans grande expérience mécanique : il suffit souvent d'ouvrir le boîtier du filtre à air et d'échanger l'élément filtrant.",
  "L'intervalle de remplacement recommandé se situe généralement entre 15 000 et 30 000 km selon les véhicules et les conditions de circulation (environnement poussiéreux, trajets urbains fréquents).",
  "Un contrôle visuel rapide (filtre tenu devant une source de lumière) permet souvent d'estimer son état sans attendre l'échéance kilométrique si l'environnement de circulation est particulièrement poussiéreux."]),
("Liquide de refroidissement : entretien essentiel",
 "Un circuit souvent négligé, pourtant capital pour la santé du moteur.",
 ["Le liquide de refroidissement ne se contente pas d'éviter la surchauffe : il protège également le circuit contre le gel en hiver et contient des additifs anticorrosion qui protègent les métaux internes du moteur.",
  "Avec le temps, ces additifs s'épuisent progressivement, même si le niveau de liquide reste correct, ce qui justifie un remplacement périodique complet du liquide (généralement tous les 2 à 5 ans selon le type de liquide).",
  "Un niveau qui baisse régulièrement sans fuite visible au sol peut indiquer une fuite interne (joint de culasse) ou une fuite externe discrète au niveau d'un durite ou du radiateur, à faire contrôler rapidement.",
  "Mélanger des liquides de refroidissement de types incompatibles (notamment entre anciennes formules et formules plus récentes à longue durée de vie) peut provoquer la formation de dépôts qui obstruent progressivement le circuit.",
  "Un contrôle régulier du niveau, à froid uniquement pour éviter tout risque de brûlure, fait partie des vérifications de base recommandées entre deux révisions complètes."]),
("Plaquettes et disques de frein : quand les changer",
 "Un élément de sécurité qu'il ne faut jamais négliger.",
 ["L'épaisseur restante des plaquettes de frein, généralement visible à travers les rayons de la jante sans démontage, donne une première indication : en dessous de 3 mm environ, un remplacement devient urgent.",
  "Un grincement aigu et continu au freinage signale souvent un témoin d'usure métallique qui frotte contre le disque, indiquant que les plaquettes arrivent en fin de vie et doivent être changées rapidement.",
  "Les disques de frein, eux, doivent être remplacés lorsqu'ils présentent des rainures profondes, une épaisseur inférieure au minimum indiqué par le constructeur, ou un voile qui provoque des vibrations au freinage.",
  "Il est généralement recommandé de remplacer les disques et les plaquettes par paire d'essieu (les deux côtés avant, ou les deux côtés arrière), afin de conserver un freinage équilibré entre les deux roues.",
  "Un contrôle visuel régulier, au moins à chaque vidange, permet d'anticiper le remplacement avant que l'usure n'affecte les performances de freinage ou n'endommage le disque sous-jacent."]),
("Courroie d'accessoires : usure et remplacement",
 "Souvent confondue avec la courroie de distribution, elle mérite aussi son attention.",
 ["La courroie d'accessoires entraîne généralement l'alternateur, la pompe de direction assistée, le compresseur de climatisation et parfois la pompe à eau, via la poulie du vilebrequin.",
  "Avec le temps, elle se craquelle, s'effiloche sur les bords ou se détend progressivement, ce qui peut provoquer des grincements, surtout au démarrage à froid ou lors de la sollicitation de la climatisation.",
  "Une courroie qui lâche en roulant peut couper instantanément l'alternateur (perte de charge batterie), la direction assistée (direction qui durcit brutalement) et parfois la pompe à eau (risque de surchauffe), selon les éléments qu'elle entraîne.",
  "L'intervalle de remplacement recommandé se situe généralement entre 60 000 et 100 000 km, mais un contrôle visuel régulier de son état (craquelures, effilochage) permet d'anticiper une défaillance prématurée.",
  "Le galet tendeur associé à la courroie mérite également une attention particulière : un galet qui grince ou présente du jeu doit être remplacé en même temps que la courroie pour éviter une panne rapprochée."]),
("Carnet d'entretien : pourquoi le respecter",
 "Un document souvent sous-estimé, pourtant précieux pour la fiabilité et la revente.",
 ["Le carnet d'entretien liste les opérations recommandées par le constructeur à chaque échéance kilométrique ou temporelle, bien au-delà de la simple vidange : filtres, bougies, liquides, courroies, contrôles de sécurité.",
  "Respecter ces échéances permet souvent de bénéficier pleinement de la garantie constructeur, certains constructeurs pouvant refuser une prise en charge si l'entretien n'a manifestement pas été suivi.",
  "Un historique d'entretien complet et à jour rassure fortement un acheteur potentiel lors de la revente du véhicule, et peut avoir un impact réel sur sa valeur argumentée.",
  "Au-delà des opérations obligatoires, le carnet sert aussi de repère pour anticiper les pièces d'usure qui approchent de leur échéance (courroie de distribution, liquide de frein, bougies de préchauffage).",
  "Conserver les factures de chaque intervention, même réalisée hors réseau constructeur, permet de reconstituer un historique fiable si le carnet papier venait à être perdu."]),
("Entretien avant un long trajet",
 "Quelques vérifications simples avant un départ réduisent fortement le risque de panne.",
 ["Un contrôle du niveau et de l'état de l'huile moteur, ainsi que du liquide de refroidissement, permet d'éviter la plupart des pannes mécaniques majeures sur un long trajet.",
  "La pression et l'état général des pneus (usure, absence de corps étrangers, présence d'une roue de secours ou d'un kit de réparation fonctionnel) méritent une vérification systématique avant un départ.",
  "Les niveaux de liquide de frein et de lave-glace, ainsi que l'état des essuie-glaces, sont rapides à contrôler et évitent des désagréments en cas de pluie ou de salissures sur un long trajet.",
  "Un test rapide de l'éclairage complet (feux de croisement, de route, clignotants, feux stop) permet de s'assurer que le véhicule reste bien visible et conforme, surtout pour un trajet de nuit.",
  "Pour un trajet particulièrement long ou dans une région isolée, vérifier la date de validité de l'assistance routière et conserver les numéros utiles à portée de main reste une précaution simple et rassurante."]),
("Liquide de frein : pourquoi le changer régulièrement",
 "Un liquide souvent oublié, pourtant directement lié à la sécurité du freinage.",
 ["Le liquide de frein est hygroscopique : il absorbe progressivement l'humidité de l'air à travers les durites et les joints, même sur un véhicule bien entretenu et peu utilisé.",
  "Cette humidité abaisse son point d'ébullition au fil du temps, ce qui peut, en cas de freinage intensif et prolongé (longue descente en montagne par exemple), provoquer la formation de vapeur dans le circuit et une perte d'efficacité du freinage.",
  "L'eau absorbée favorise également la corrosion interne du circuit de freinage (maître-cylindre, étriers), pouvant à terme entraîner des fuites ou un grippage de certains composants.",
  "Un remplacement tous les 2 ans environ, indépendamment du kilométrage parcouru, est généralement recommandé par la plupart des constructeurs, quel que soit l'usage du véhicule.",
  "Un contrôle du taux d'humidité du liquide de frein, réalisable rapidement avec un testeur électronique peu coûteux, permet de vérifier objectivement si un remplacement est nécessaire plutôt que de se fier uniquement au temps écoulé."]),
("Entretien hivernal de la voiture",
 "Quelques gestes simples pour aborder sereinement la saison froide.",
 ["Vérifier la concentration du liquide de refroidissement (protection antigel) est essentiel avant l'hiver : un liquide trop dilué peut geler et endommager gravement le circuit de refroidissement, voire le bloc moteur dans les cas les plus sévères.",
  "L'état de la batterie mérite une attention particulière, le froid réduisant nettement sa capacité disponible ; un contrôle préventif évite bien des mauvaises surprises au démarrage les matins les plus froids.",
  "Le passage à des pneus adaptés (hiver ou quatre saisons selon la région) améliore sensiblement l'adhérence sur route froide ou mouillée, bien avant même l'apparition de neige ou de verglas.",
  "Un contrôle du niveau de lave-glace, complété par un liquide antigel adapté aux températures négatives, évite que le réservoir ne gèle et que les essuie-glaces ne deviennent inutilisables au moment où ils sont le plus nécessaires.",
  "Enfin, vérifier l'état des balais d'essuie-glace et des joints de portières (anti-gel spécifique pour éviter qu'ils ne collent) complète utilement cette préparation avant l'arrivée du froid."]),
],
}

PAGE_HEAD = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — AutoMécano</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{css_path}style.css">
<style>
.article-body{{max-width:760px;margin:0 auto;padding:36px 24px 64px}}
.article-body h1{{font-size:clamp(26px,4vw,38px);line-height:1.15;margin-bottom:10px}}
.article-meta{{color:var(--muted,#9B9B9E);font-size:13px;margin-bottom:28px}}
.article-body p{{font-size:16px;line-height:1.7;color:#D9D9DB;margin:0 0 20px}}
.back-link{{display:inline-block;margin-bottom:22px;color:var(--accent,#F2A33D);font-size:14px;font-weight:600}}
.breadcrumb{{max-width:760px;margin:0 auto;padding:18px 24px 0;font-size:13px;color:#6E6E71}}
.breadcrumb a{{color:#9B9B9E}}
.article-list{{max-width:900px;margin:0 auto;padding:36px 24px 64px}}
.article-list h1{{font-size:clamp(26px,4vw,34px);margin-bottom:6px}}
.article-list .cat-intro{{color:#9B9B9E;margin-bottom:28px;font-size:15px}}
.article-link-row{{display:flex;justify-content:space-between;align-items:center;gap:14px;padding:18px 0;border-bottom:1px solid #2A2A2D}}
.article-link-row a{{font-weight:600;font-size:16px;color:#EDEDED}}
.article-link-row a:hover{{color:#F2A33D}}
.article-link-row p{{margin:4px 0 0;font-size:13px;color:#9B9B9E;max-width:600px}}
.article-num{{color:#4A4A4D;font-size:13px;flex:none;width:28px}}
</style>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-8288674225191943" crossorigin="anonymous"></script>
</head>
<body>
<header class="site-header">
  <div class="brand"><a href="{root}index.html" style="display:flex;align-items:center;gap:10px"><span class="brand-icon">🔧</span><span class="brand-name">AUTOMÉCANO</span></a></div>
  <nav class="main-nav">
    <a href="{root}index.html#categories">Catégories</a>
    <a href="{root}index.html#stats">Le forum</a>
    <a href="{root}index.html#regles">Règles</a>
  </nav>
  <button class="btn-primary">Connexion</button>
</header>
"""

PAGE_FOOT = """
<footer class="site-footer">
  <p>© 2026 AutoMécano — forum communautaire de mécanique</p>
</footer>
</body>
</html>
"""

def esc(s):
    return html.escape(s, quote=False)

def slugify(title):
    s = title.lower()
    repl = {"é":"e","è":"e","ê":"e","à":"a","â":"a","î":"i","ï":"i","ô":"o","ù":"u","û":"u","ç":"c","'":"-","œ":"oe"}
    for k,v in repl.items():
        s = s.replace(k,v)
    s = re.sub(r"[^a-z0-9]+","-", s).strip("-")
    s = re.sub(r"-+","-", s)
    return s

nav_cats = []
for slug, catname, icon in CATS:
    arts = ARTICLES[slug]
    arts_with_slugs = [(slugify(t), t, teaser, body) for (t, teaser, body) in arts]
    nav_cats.append((slug, catname, icon, arts_with_slugs))

# Build category listing pages
for slug, catname, icon, arts in nav_cats:
    rows = []
    for i, (aslug, title, teaser, body) in enumerate(arts, 1):
        rows.append(f'''  <div class="article-link-row">
    <span class="article-num">{i:02d}</span>
    <div style="flex:1">
      <a href="../articles/{aslug}.html">{esc(title)}</a>
      <p>{esc(teaser)}</p>
    </div>
  </div>''')
    html_out = PAGE_HEAD.format(
        title=f"{catname}", desc=f"Tous les articles de la catégorie {catname} sur AutoMécano.",
        css_path="../", root="../"
    ) + f'''
<div class="breadcrumb"><a href="../index.html">Accueil</a> &rsaquo; {esc(catname)}</div>
<div class="article-list">
  <h1>{icon} {esc(catname)}</h1>
  <p class="cat-intro">{len(arts)} articles pour approfondir le sujet, écrits par la communauté AutoMécano.</p>
''' + "\n".join(rows) + "\n</div>" + PAGE_FOOT
    with open(os.path.join(ROOT, "categories", f"{slug}.html"), "w", encoding="utf-8") as f:
        f.write(html_out)

# Build article pages
for slug, catname, icon, arts in nav_cats:
    for i, (aslug, title, teaser, body) in enumerate(arts, 1):
        paragraphs = "\n".join(f"  <p>{esc(p)}</p>" for p in body)
        html_out = PAGE_HEAD.format(
            title=title, desc=teaser, css_path="../", root="../"
        ) + f'''
<div class="breadcrumb"><a href="../index.html">Accueil</a> &rsaquo; <a href="../categories/{slug}.html">{esc(catname)}</a></div>
<div class="article-body">
  <h1>{esc(title)}</h1>
  <p class="article-meta">{icon} {esc(catname)} · Article {i}/10</p>
{paragraphs}
</div>''' + PAGE_FOOT
        with open(os.path.join(ROOT, "articles", f"{aslug}.html"), "w", encoding="utf-8") as f:
            f.write(html_out)

print("OK:", sum(len(a) for _,_,_,a in nav_cats), "articles,", len(nav_cats), "categories")
