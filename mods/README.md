# Créer un mod pour Survaïa

Ce guide explique pas à pas comment créer un **mod** pour Survaïa, sans être
programmeur. Un mod est un petit paquet que l'on ajoute au jeu pour le
changer : un nouvel objet, une nouvelle recette, un objet renommé, une
fenêtre d'information, ou même de nouvelles règles (« une chasse sur quatre
rapporte plus »).

> Les mods de données arrivent avec la v0.3.1. Les règles en Lua arriveront
> avec la prochaine version publiée après le 10 décembre 2026.

---

## Sommaire

1. [Ce qu'un mod peut faire, et ce qu'il ne peut pas faire](#1-ce-quun-mod-peut-faire-et-ce-quil-ne-peut-pas-faire)
2. [Installer un mod (pour les joueurs)](#2-installer-un-mod-pour-les-joueurs)
3. [Votre premier mod en 10 minutes](#3-votre-premier-mod-en-10-minutes)
4. [Le fichier mod.cfg](#4-le-fichier-modcfg)
5. [Ajouter un objet](#5-ajouter-un-objet)
6. [Ajouter une recette](#6-ajouter-une-recette)
7. [Modifier un objet du jeu](#7-modifier-un-objet-du-jeu)
8. [Ajouter une fenêtre](#8-ajouter-une-fenêtre)
9. [Des règles en Lua](#9-des-règles-en-lua)
10. [Fabriquer l'archive .zip](#10-fabriquer-larchive-zip)
11. [Jouer en ligne avec des mods](#11-jouer-en-ligne-avec-des-mods)
12. [Quand ça ne marche pas](#12-quand-ça-ne-marche-pas)
13. [Aide-mémoire](#13-aide-mémoire)

Fichiers utiles dans ce dossier :

- [`exemples/exemple_galet/`](exemples/exemple_galet) : un mod de données (objet,
  recette, objet modifié, fenêtre). Déjà construit : [`exemple_galet.zip`](exemples/exemple_galet.zip).
- [`exemples/exemple_lua/`](exemples/exemple_lua) : un mod avec des règles en
  Lua. Déjà construit : [`exemple_lua.zip`](exemples/exemple_lua.zip).
- [`exemples/construire_mod.py`](exemples/construire_mod.py) : fabrique le `.zip` d'un mod.
- [`objets.md`](objets.md) : la liste des identifiants des objets du jeu.

---

## 1. Ce qu'un mod peut faire, et ce qu'il ne peut pas faire

**Un mod peut :**

- ajouter des **objets** (avec leur forme 3D et leur couleur) ;
- ajouter des **recettes** de fabrication ;
- ajouter des **périples** (quêtes), des **bâtiments** de village, des
  **fenêtres** d'information ;
- **remplacer** un fichier du jeu (renommer un objet, changer un butin…) ;
- avoir des **règles en Lua** : réagir à ce que font les joueurs, envoyer des
  messages, donner des objets, changer le butin de la chasse.

**Un mod ne peut pas** (c'est voulu, pour que les mods soient sans danger) :

- contenir du code Godot (`.gd`), du C#, un programme ou une bibliothèque ;
- lire ou écrire des fichiers sur l'ordinateur, aller sur Internet, lancer
  un programme ;
- bloquer le jeu : un script Lua trop long ou trop gourmand est arrêté.

Le jeu **inspecte chaque mod avant de le charger**. Un mod qui contient quelque
chose d'interdit est refusé, et la page Mods dit pourquoi.

---

## 2. Installer un mod (pour les joueurs)

1. Dans le menu d'accueil, cliquez sur **Mods**.
2. Cliquez sur **Ouvrir le dossier des mods** : un dossier s'ouvre.
3. Copiez-y le fichier `.zip` du mod (ne le décompressez pas).
4. Revenez dans le jeu, cliquez sur **Actualiser** : le mod apparaît.
5. **Cochez la case** à gauche du mod pour l'activer.
6. Cliquez sur **Relancer le jeu pour appliquer**.

Quelques précisions :

- **Plusieurs mods** : l'ordre compte. Si deux mods changent le même fichier,
  celui qui est chargé en dernier gagne. Les boutons **Plus tôt** et
  **Plus tard** changent l'ordre.
- **Droits Lua** : un mod avec des règles en Lua affiche ce qu'il demande
  (afficher des messages, donner des objets, changer le butin). Décochez un
  droit pour le refuser.
- **Retirer un mod** d'une partie déjà commencée : les objets qui venaient de
  lui sont mis de côté, pas perdus. Ils reviennent si vous remettez le mod.
- **Un mod casse tout ?** Lancez le jeu avec l'option `--sans-mods` : aucun mod
  n'est chargé, et vous pouvez le décocher.

---

## 3. Votre premier mod en 10 minutes

On va créer un mod qui ajoute une recette : **un bâton avec 1 bois**, à la main.

**Ce qu'il faut :** un éditeur de texte (le Bloc-notes suffit, Notepad++ ou
VS Code c'est mieux) et un outil pour faire des `.zip` (celui de Windows
suffit).

### Étape 1 : créer le dossier

Créez un dossier `mon_premier_mod`. Dedans, créez cette arborescence :

```
mon_premier_mod/
├── mod.cfg
└── mods/
    └── premier/
        └── recettes/
            └── baton_facile.tres
```

> Convention : tout ce qui est à vous va dans `mods/<identifiant du mod>/`.
> Comme ça, vous ne risquez pas d'écraser un fichier du jeu par erreur.

### Étape 2 : écrire `mod.cfg`

```ini
[mod]
id="premier"
nom="Mon premier mod"
version="1.0.0"
auteur="Votre nom"
description="Un bâton avec un seul bois."

[ajouts]
recettes=["res://mods/premier/recettes/baton_facile.tres"]
```

### Étape 3 : écrire la recette `baton_facile.tres`

```
[gd_resource type="Resource" script_class="Recette" load_steps=2 format=3]

[ext_resource type="Script" path="res://systemes/fabrication/recette.gd" id="1"]

[resource]
script = ExtResource("1")
identifiant = &"baton_facile"
resultat = &"baton"
atelier = &"main"
ingredients = {&"bois": 1}
```

### Étape 4 : faire le `.zip`

Sélectionnez **le contenu** du dossier (`mod.cfg` et `mods`), clic droit,
**Compresser dans un fichier ZIP**. Nommez-le `premier.zip`.

> Important : `mod.cfg` doit être **à la racine** du zip, pas dans un
> sous-dossier. Si vous compressez le dossier `mon_premier_mod` lui-même,
> le jeu ne trouvera pas `mod.cfg`.

### Étape 5 : essayer

Installez le zip comme au [chapitre 2](#2-installer-un-mod-pour-les-joueurs),
lancez une partie, ramassez du bois, ouvrez le sac (**E**) : la recette est
là.

Bravo, vous avez fait un mod !

---

## 4. Le fichier mod.cfg

C'est la carte d'identité du mod. Il est obligatoire, à la racine du zip.

```ini
[mod]
id="galet"                 ; obligatoire : minuscules, chiffres et _ (40 au plus)
nom="Galet porte-bonheur"  ; le nom affiché
version="1.0.0"
auteur="Votre nom"
description="Ce que fait le mod, en une ou deux phrases."

[ajouts]                   ; facultatif : ce que le mod ajoute aux listes du jeu
objets=["res://mods/galet/objets/galet.tres"]
recettes=["res://mods/galet/recettes/galet.tres"]
periples=[]
batiments=[]
fenetres=["res://mods/galet/fenetres/carnet.tres"]

[lua]                      ; facultatif : des règles en Lua (chapitre 9)
script="res://mods/galet/regles.lua"
droits=["messages"]
```

**Les chemins.** Dans un mod, un fichier a le même chemin que dans le jeu,
avec `res://` devant. Le fichier `mods/galet/objets/galet.tres` du zip
s'appelle `res://mods/galet/objets/galet.tres`.

**Ajouter ou remplacer ?**

- Un fichier **nouveau** (par exemple sous `mods/galet/`) s'ajoute. Pour que
  le jeu s'en serve, il faut le déclarer dans `[ajouts]`.
- Un fichier qui a **le même chemin** qu'un fichier du jeu le **remplace**.
  Pas besoin de le déclarer.

**L'`identifiant`.** Si un objet ou une recette ajouté porte le même
`identifiant` qu'un élément du jeu, il le remplace. Sinon, il s'ajoute.

---

## 5. Ajouter un objet

Un objet, c'est un fichier `.tres` (texte) qui décrit l'objet, et en général
un modèle 3D pour le voir dans le sac et dans la main.

### Le fichier de l'objet

`mods/galet/objets/galet.tres` :

```
[gd_resource type="Resource" script_class="DefinitionObjet" load_steps=3 format=3]

[ext_resource type="Script" path="res://objets/definition_objet.gd" id="1"]
[ext_resource type="PackedScene" path="res://mods/galet/modeles/galet.tscn" id="modele"]

[resource]
script = ExtResource("1")
identifiant = &"galet"
nom = "Galet porte-bonheur"
description = "Un galet bien rond, poli par la mer."
categorie = &"ressource"
taille_pile = 20
couleur = Color(0.42, 0.62, 0.72, 1)
modele_icone = ExtResource("modele")
point_de_vue = Vector3(0.5, 0.9, 1)
```

| Champ | Ce que c'est |
|---|---|
| `identifiant` | Le nom interne, unique, en minuscules sans accents (`&"galet"`). |
| `nom` | Le nom affiché dans le jeu. |
| `description` | Le texte d'aide (facultatif). |
| `categorie` | L'onglet du sac : `ressource`, `aliment`, `graine`, `outil`, `arme`, `vetement`, `construction`, `mobilier`, `atelier`. |
| `taille_pile` | Combien on en empile dans une case (1 à 9999). |
| `couleur` | Couleur de secours, rouge/vert/bleu/opacité entre 0 et 1. |
| `modele_icone` | La scène 3D de l'objet (voir plus bas). |
| `point_de_vue` | D'où la caméra regarde l'objet pour faire son icône. |

Puis déclarez-le dans `mod.cfg` :

```ini
[ajouts]
objets=["res://mods/galet/objets/galet.tres"]
```

### Le modèle 3D

Le plus simple : une scène `.tscn` en texte faite de **formes de base**
(sphère, boîte, cylindre, capsule…). `mods/galet/modeles/galet.tscn` :

```
[gd_scene load_steps=3 format=3]

[sub_resource type="StandardMaterial3D" id="matiere"]
albedo_color = Color(0.42, 0.62, 0.72, 1)
roughness = 0.35

[sub_resource type="SphereMesh" id="forme"]
material = SubResource("matiere")
radius = 0.12
height = 0.24

[node name="Galet" type="Node3D"]

[node name="Pierre" type="MeshInstance3D" parent="."]
transform = Transform3D(1, 0, 0, 0, 0.45, 0, 0, 0, 0.8, 0, 0.06, 0)
mesh = SubResource("forme")
```

Les formes disponibles : `BoxMesh`, `SphereMesh`, `CylinderMesh`,
`CapsuleMesh`, `PrismMesh`, `TorusMesh`, `PlaneMesh`. Un objet peut avoir
plusieurs `MeshInstance3D` (le manche et la lame d'un outil, par exemple).
`Transform3D` place et étire la forme : les 9 premiers nombres disent
l'étirement et la rotation, les 3 derniers la position (en mètres).

> **Astuce** : installez **Godot 4.7** (gratuit, godotengine.org), créez un
> projet vide et dessinez votre modèle avec les formes de base dans
> l'éditeur. Enregistrez la scène en `.tscn` et copiez-la dans votre mod.
> N'ajoutez **aucun script** : le mod serait refusé.

**Modèles faits dans Blender, images, sons.** Godot doit d'abord les
« importer ». Mettez-les dans un projet Godot 4.7 aux mêmes chemins que dans
votre mod (`mods/<id>/…`), puis faites **Projet > Exporter > Exporter
PCK/ZIP** en ZIP, avec seulement vos fichiers. Ajoutez votre `mod.cfg` à la
racine de ce zip. Un `.png` ou un `.glb` brut, non importé, ne se charge pas.

### Obtenir l'objet en jeu

Un objet ajouté ne tombe pas du ciel : il faut une **recette** pour le
fabriquer (chapitre suivant), ou un **script Lua** qui le donne. Pour les
essais, le code de triche `full` (touche **Entrée**, tapez `full`) remplit le
sac de tous les objets, y compris ceux des mods.

---

## 6. Ajouter une recette

`mods/galet/recettes/galet.tres` :

```
[gd_resource type="Resource" script_class="Recette" load_steps=2 format=3]

[ext_resource type="Script" path="res://systemes/fabrication/recette.gd" id="1"]

[resource]
script = ExtResource("1")
identifiant = &"galet"
atelier = &"main"
ingredients = {&"pierre": 2}
```

| Champ | Ce que c'est |
|---|---|
| `identifiant` | Nom de la recette. C'est aussi l'objet fabriqué si `resultat` est vide. |
| `resultat` | L'objet fabriqué, s'il diffère de l'identifiant (facultatif). |
| `nombre` | Combien d'objets elle donne d'un coup (1 par défaut). |
| `atelier` | Où on la fabrique : `main` (dans le sac), `etabli`, `feu` (feu de camp, cheminée ou cuisinière), `cuisiniere`, `fonderie`. |
| `ingredients` | Ce qu'il faut : `{&"bois": 2, &"pierre": 1}`. |
| `duree` | Secondes de travail à un poste (facultatif). |

Les identifiants des ingrédients sont dans [`objets.md`](objets.md).

> Dans Survaïa, une recette n'apparaît que quand le joueur a déjà eu tous ses
> ingrédients dans le sac au moins une fois.

---

## 7. Modifier un objet du jeu

Pour changer un élément du jeu, mettez dans votre mod un fichier **au même
chemin** que celui du jeu. Exemple tiré du mod Galet : renommer le bâton.

`objets/definitions/baton.tres` (à la racine du zip, pas sous `mods/`) :

```
[gd_resource type="Resource" script_class="DefinitionObjet" load_steps=3 format=3]

[ext_resource type="Script" path="res://objets/definition_objet.gd" id="1"]
[ext_resource type="PackedScene" path="res://objets/modeles/baton.tscn" id="modele"]

[resource]
script = ExtResource("1")
identifiant = &"baton"
nom = "Bâton (modifié par le mod Galet)"
taille_pile = 50
couleur = Color(0.54, 0.34, 0.20, 1)
modele_icone = ExtResource("modele")
point_de_vue = Vector3(0.15, 0.35, 1)
```

Chaque objet du jeu est dans `objets/definitions/<identifiant>.tres`. Le
fichier de votre mod remplace **tout** le fichier : recopiez tous les champs,
pas seulement celui que vous changez.

Autre méthode, souvent plus simple : déclarez dans `[ajouts] objets=[…]` un
objet qui porte **le même identifiant** (`&"baton"`) ; il remplace celui du
jeu.

Chemins promis aux mods (ils ne bougeront pas) :

| Fichier | Contenu |
|---|---|
| `res://objets/catalogue.tres` | La liste des objets (`[ajouts] objets`). |
| `res://objets/definitions/<id>.tres` | Un objet du jeu. |
| `res://systemes/fabrication/recettes.tres` | Les recettes (`[ajouts] recettes`). |
| `res://systemes/quetes/periples.tres` | Les périples (`[ajouts] periples`). |
| `res://monde/villages/batiments.tres` | Les bâtiments de village (`[ajouts] batiments`). |
| `res://interface/fenetres/fenetres.tres` | Les grandes fenêtres (`[ajouts] fenetres`). |
| `res://monde/vegetation/butins_vegetation.tres` | Ce que donnent arbres, buissons et rochers (à remplacer en entier). |

---

## 8. Ajouter une fenêtre

Un mod peut ajouter une page aux grandes fenêtres du jeu (les onglets en
haut de l'écran), par exemple un carnet qui explique ce qu'il ajoute.

Il faut deux fichiers. D'abord la **définition**,
`mods/galet/fenetres/carnet.tres` :

```
[gd_resource type="Resource" script_class="DefinitionFenetre" load_steps=3 format=3]

[ext_resource type="Script" path="res://interface/fenetres/definition_fenetre.gd" id="1"]
[ext_resource type="PackedScene" path="res://mods/galet/fenetres/carnet.tscn" id="2"]

[resource]
script = ExtResource("1")
identifiant = &"carnet_galet"
onglet = "Galets"
titre = "Carnet des galets"
accroche = "Exemple de fenêtre ajoutée par un mod."
rang = 65
touche = 74
contenu = ExtResource("2")
```

- `onglet` : le texte de l'onglet ; `titre` et `accroche` : le haut de la page.
- `rang` : la place de l'onglet (plus petit = plus à gauche).
- `touche` : la touche qui ouvre la fenêtre (74 = J). Une touche déjà prise
  par le jeu est ignorée.

Puis le **contenu**, `mods/galet/fenetres/carnet.tscn` : une scène faite de
nœuds d'interface ordinaires (`VBoxContainer`, `Label`, `RichTextLabel`,
`TextureRect`…), **sans script**. Voyez l'exemple complet dans
[`exemples/exemple_galet`](exemples/exemple_galet/mods/galet/fenetres).

---

## 9. Des règles en Lua

Pour qu'un mod **fasse** quelque chose pendant la partie, on écrit un petit
script en **Lua**, un langage simple, très utilisé pour les mods de jeux.

### Un premier script

`mods/chance/regles.lua` :

```lua
-- Toutes les 10 pierres minées, un charbon en cadeau.
local pierres = {}

survaia.quand("action", function(e)
	if e.type == "miner" and e.objet == "pierre" then
		pierres[e.joueur] = (pierres[e.joueur] or 0) + e.nombre
		if pierres[e.joueur] >= 10 then
			pierres[e.joueur] = pierres[e.joueur] - 10
			survaia.donner(e.joueur, "charbon", 1)
			survaia.message("10 pierres : un charbon pour toi !", e.joueur)
		end
	end
end)
```

Et dans `mod.cfg` :

```ini
[lua]
script="res://mods/chance/regles.lua"
droits=["messages", "cadeaux"]
```

Le principe : `survaia.quand("événement", fonction)` dit au jeu « quand cet
événement arrive, appelle ma fonction ». La fonction reçoit `e`, une table
qui décrit ce qui s'est passé.

### Les événements

| Événement | Ce que contient `e` | Quand |
|---|---|---|
| `demarrage` | rien | la partie commence |
| `nouveau_jour` | `e.jour` | à minuit dans le jeu |
| `action` | `e.joueur`, `e.type`, `e.objet`, `e.nombre` | un joueur réussit une action |
| `chasse` | `e.joueur`, `e.espece`, `e.butin` | un joueur abat une bête |

Les types d'**action** : `miner`, `recolter`, `ramasser`, `fabriquer`,
`construire`, `semer`, `planter`, `tondre`, `installer_animal`, `service`.
`e.objet` est l'identifiant concerné (`pierre`, `bois`, `hache_pierre`…).

Les **espèces** chassables : `cerf`, `cochon`, `lapin`, `loup`, `mouton`,
`poule`, `renard`, `vache`, `cheval`.

`e.joueur` est le numéro du joueur : 1 pour l'hôte, un autre nombre pour
chaque ami connecté.

### Les fonctions de `survaia`

| Fonction | Droit nécessaire | Ce qu'elle fait |
|---|---|---|
| `survaia.quand(evenement, fonction)` | aucun | s'abonner à un événement |
| `survaia.journal(texte)` | aucun | écrire dans le journal (pour vos essais) |
| `survaia.objet(id)` | aucun | les infos d'un objet : `nom`, `description`, `categorie`, `pile` |
| `survaia.objets()` | aucun | la liste de tous les identifiants d'objets |
| `survaia.jour()` | aucun | le numéro du jour |
| `survaia.message(texte)` | `messages` | message à tous les joueurs |
| `survaia.message(texte, joueur)` | `messages` | message à un seul joueur |
| `survaia.donner(joueur, objet, nombre)` | `cadeaux` | met des objets dans son sac |

`print(...)` écrit aussi dans le journal.

### Changer le butin de la chasse

Avec le droit `butin`, la fonction de l'événement `chasse` peut **rendre** un
nouveau butin :

```lua
-- Une chasse sur quatre donne une viande de plus.
survaia.quand("chasse", function(e)
	if math.random(4) == 1 and e.butin.viande then
		local butin = {}
		for objet, nombre in pairs(e.butin) do
			butin[objet] = nombre
		end
		butin.viande = butin.viande + 1
		return butin
	end
end)
```

Si la fonction ne rend rien, le butin ne change pas. Rendre `{}` supprime
tout le butin.

### Les droits

Un script ne peut rien faire qui touche les joueurs sans l'avoir **déclaré**
dans `droits=[…]` :

| Droit | Permet |
|---|---|
| `messages` | `survaia.message` |
| `cadeaux` | `survaia.donner` |
| `butin` | changer le butin rendu par `chasse` |

Le joueur voit ces droits sur la page Mods et peut en refuser. Un appel sans
le droit ne fait rien (le journal le note). Votre mod doit donc continuer à
marcher, même moins bien, si un droit est refusé.

### Le bac à sable

Votre script tourne dans un **bac à sable** : un espace fermé dont il ne peut
pas sortir.

- **Disponible** : `string`, `math`, `table`, `utf8`, et les fonctions de base
  (`pairs`, `ipairs`, `tostring`, `tonumber`, `type`, `pcall`, `error`,
  `select`, `setmetatable`…).
- **Absent** : `io`, `os`, `require`, `load`, `dofile`, `debug`,
  `coroutine`. Pas de fichiers, pas de réseau, pas d'accès au moteur du jeu.
- **Temps limité** : 0,2 seconde pour démarrer, **20 millisecondes** par
  événement. **Mémoire limitée** : 32 Mo. Au-delà, le mod est arrêté jusqu'à
  la fin de la partie et un message prévient le joueur.
- **Erreurs** : une erreur n'arrête que l'appel en cours. Au bout de
  **5 erreurs**, le mod est arrêté.
- `string.rep` est limité à un million de caractères, les recherches
  (`find`, `match`, `gsub`, `gmatch`) à des textes de 20 000 caractères.

En pratique : gardez vos fonctions courtes, sans grosses boucles. Tout ce qui
se compte en millions d'opérations n'a pas sa place dans un événement.

### Garder des informations

Les variables `local` en haut du script (comme `pierres` dans l'exemple)
durent toute la partie. Elles **ne sont pas sauvegardées** : en relançant la
partie, elles repartent de zéro.

### Le journal

`survaia.journal` et `print` écrivent des lignes `[mod <id>] …` dans le
journal de Godot :

- en jouant depuis l'éditeur Godot : dans la console en bas ;
- sinon : dans le fichier `godot.log` du dossier de données du jeu (le dossier
  parent de celui des mods, sous-dossier `logs`).

Les erreurs de votre script y sont aussi, avec le numéro de la ligne.

### Petit cours de Lua

```lua
local n = 3                   -- une variable
local nom = "galet"           -- un texte
local liste = {"a", "b"}      -- une liste (commence à 1 : liste[1] == "a")
local sac = {bois = 2}        -- une table nom -> valeur (sac.bois == 2)

if n > 2 and nom == "galet" then
	print("oui")
elseif n == 0 then
	print("zéro")
else
	print("non")
end

for i = 1, 10 do print(i) end            -- compter
for cle, valeur in pairs(sac) do end     -- parcourir une table
print("Jour " .. survaia.jour())         -- .. colle des textes
if x ~= nil then end                     -- ~= veut dire « différent »
```

Le manuel complet (en anglais) : [lua.org/manual/5.4](https://www.lua.org/manual/5.4/).

---

## 10. Fabriquer l'archive .zip

Deux façons :

- **À la main** : sélectionnez le contenu du dossier du mod (`mod.cfg` et
  les sous-dossiers), clic droit, **Compresser**. `mod.cfg` doit être à la
  racine du zip.
- **Avec le script** [`construire_mod.py`](exemples/construire_mod.py) (il
  faut Python) :

  ```
  python construire_mod.py mon_premier_mod
  ```

  Il crée `mon_premier_mod.zip` à côté du dossier. Avantage : le même dossier
  donne toujours exactement le même zip, ce qui compte pour le jeu en ligne.

Fichiers acceptés dans un mod : ressources Godot (`.tres`, `.tscn`, `.res`),
images, sons, modèles importés, shaders, polices, textes (`.txt`, `.md`,
`.json`, `.csv`, `.cfg`) et scripts `.lua`. Tout le reste est refusé.

---

## 11. Jouer en ligne avec des mods

- L'**hôte impose ses mods**. Pour rejoindre, il faut **exactement** les
  mêmes : même fichier zip (le jeu compare leur empreinte), dans le même
  ordre. Sinon, le jeu dit ce qui manque ou ce qu'il faut désactiver.
- Pour une nouvelle version de votre mod, changez `version` et redonnez le
  zip à vos amis.
- Les **scripts Lua ne tournent que chez l'hôte**. Les actions des amis lui
  sont envoyées, et les messages et cadeaux reviennent chez eux.

---

## 12. Quand ça ne marche pas

| Problème | Cause probable |
|---|---|
| Le mod n'apparaît pas dans la page Mods | Le fichier n'est pas un `.zip`, ou il n'est pas dans le dossier des mods. Cliquez sur **Actualiser**. |
| « Pas de mod.cfg à la racine » | Vous avez compressé le dossier au lieu de son contenu. |
| « Identifiant du mod invalide » | `id` en minuscules, chiffres et `_` seulement, sans accents ni espaces. |
| « Code refusé » ou « contient du code » | Un `.gd`, ou une scène avec un script. Enlevez-le. |
| « Ajout absent de l'archive » | Un chemin de `[ajouts]` ne correspond à aucun fichier du zip. Vérifiez l'orthographe. |
| « renvoie vers un script Lua » | Une ressource (`.tres`, `.tscn`) cite un `.lua`. Seul `mod.cfg` peut le faire. |
| Le mod est coché mais rien ne change | Avez-vous relancé le jeu ? Les mods se chargent au lancement. |
| L'objet n'a pas d'icône ou de modèle | Le chemin de `modele_icone` est faux, ou le modèle n'a pas été importé par Godot. |
| « Mod … arrêté : trop long » | Une boucle trop longue (ou sans fin) dans un script Lua. |
| « Droit … refusé » dans le journal | Droit non déclaré dans `mod.cfg`, ou décoché par le joueur. |

Les problèmes de chargement s'affichent en haut de la page Mods. Ceux des
scripts Lua s'affichent dans la boîte de messages de la partie et dans le
journal.

---

## 13. Aide-mémoire

```
mon_mod.zip
├── mod.cfg                          ← obligatoire
├── mods/mon_mod/objets/truc.tres    ← nouvel objet (déclaré dans [ajouts])
├── mods/mon_mod/modeles/truc.tscn   ← son modèle 3D, sans script
├── mods/mon_mod/recettes/truc.tres  ← sa recette (déclarée dans [ajouts])
├── mods/mon_mod/regles.lua          ← règles en Lua (déclarées dans [lua])
└── objets/definitions/bois.tres     ← remplace l'objet bois du jeu
```

```ini
[mod]
id="mon_mod"
nom="Mon mod"
version="1.0.0"
auteur="Moi"
description="…"

[ajouts]
objets=["res://mods/mon_mod/objets/truc.tres"]
recettes=["res://mods/mon_mod/recettes/truc.tres"]

[lua]
script="res://mods/mon_mod/regles.lua"
droits=["messages", "cadeaux", "butin"]
```

Bon modding !
