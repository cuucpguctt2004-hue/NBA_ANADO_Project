# ENSIIE · Projet d’ANDO · Novembre 2026

# Les cinq postes historiques de la NBA à l'épreuve du tir à 3 points
### Fiche intermédiaire de description des données
**Corentin SABATIER · [Nom du binôme]**

---

Durant plusieurs décennies, la NBA s'est structurée autour d'une répartition rigide en cinq postes (meneur, arrière, ailier, ailier fort, pivot), fondée sur la taille physique et la proximité du panier. L'essor récent du *Pace & Space* et la valorisation de l'efficacité géométrique du tir extérieur ont bouleversé cette organisation : des pivots mesurant plus de 2,10 m créent le jeu et tirent derrière l'arc, tandis que des ailiers polyvalents défendent sur toutes les positions.

> *À l'ère du tir à 3 points, dans quelle mesure les 5 postes historiques de la NBA sont-ils devenus obsolètes, et quels nouveaux profils de joueurs émergent lorsque l'on analyse leurs données réelles de jeu ?*

---

### D'où viennent les données ?
Nous exploitons les statistiques officielles de la saison régulière 2023–2024 compilées par *Basketball-Reference*. La base regroupe les données par match (*Per Game*) et les métriques avancées de possession (*Advanced Stats*).

Le fichier brut totalise 736 lignes pour 573 joueurs uniques répartis dans 30 franchises. Une ligne correspond aux performances d'un joueur sous le maillot d'une équipe précise ; un joueur transféré en cours de saison apparaît donc plusieurs fois. Sur les 50 colonnes initiales, nous délaissons les totaux bruts (tributaires du temps de jeu global et du rythme propre à chaque équipe) pour privilégier des ratios normalisés par possession ou par tentative.

---

### Quelles variables avons-nous retenues ?
Nous conservons le poste déclaré (`Pos`), l'équipe, ainsi que huit indicateurs quantitatifs majeurs décrivant le style de jeu, l'efficacité et l'impact global :

| Variable | Ce qu'elle mesure |
| :--- | :--- |
| `3PAr` | **Fréquence à 3 points** : part des tirs totaux pris derrière l'arc ($\text{3PA}/\text{FGA}$). |
| `TS%` | **True Shooting** : efficacité globale au tir intégrant tirs à 2 pts, 3 pts et lancers-francs. |
| `USG%` | **Taux d'usage** : estimation du pourcentage de possessions d'équipe conclues par le joueur. |
| `AST%` | **Passes décisives** : pourcentage de paniers des coéquipiers assistés par ce joueur. |
| `TRB%` | **Rebonds totaux** : pourcentage des rebonds disponibles captés sur le terrain. |
| `BLK%` | **Contres** : pourcentage de tirs à 2 points adverses contrés lors de son passage en jeu. |
| `STL%` | **Interceptions** : pourcentage de possessions adverses conclues par un ballon volé. |
| `BPM` | **Box Plus/Minus** : différentiel net de points produit pour 100 possessions vs joueur moyen. |

---

### Comment allons-nous aborder la question ?
**Corentin** examinera si la fréquence de tir extérieur (`3PAr`) et la création (`AST%`) présentent encore des écarts statistiquement significatifs entre les cinq postes historiques, à l'aide de tests d'ANOVA ou de Kruskal-Wallis. Il modélisera ensuite l'impact global (`BPM`) par régression linéaire multiple pour identifier les compétences clés du basket moderne.

**[Nom du binôme]** réalisera une ACP normée sur les ratios de jeu standardisés afin de dégager les composantes latentes indépendantes (ex. volume de création vs impact physique sous le panier). Il appliquera ensuite un partitionnement non supervisé (K-Means et CAH) sur ces coordonnées factorielles pour découvrir les véritables archétypes fonctionnels (*3-and-D*, *Playmaking Big*, *Rim Protector*), et confrontera ces résultats aux postes d'origine via une table de contingence.

---

## Sélection et nettoyage des données

### De 736 observations à 385 joueurs
Le tableau brut comprend des lignes répétées correspondant aux en-têtes de pagination HTML de Basketball-Reference, que nous avons immédiatement éliminées. 

Lorsqu'un joueur a changé de franchise durant la saison, la source fournit une ligne par franchise fréquentée ainsi qu'une ligne agrégée dénommée `TOT` (*Total*). Nous avons conservé uniquement cette ligne synthétique afin d'évaluer chaque athlète sur l'ensemble de son exercice régulier, réduisant l'effectif à 573 individus uniques. Nous avons également harmonisé les désignations de postes hybrides (ex. `PG-SG`) vers le poste dominant. Enfin, les taux de réussite aux tirs extérieurs présentant des valeurs manquantes pour les joueurs n'ayant tenté aucun tir lointain ont été imputés à 0,0.

### Pourquoi avons-nous fixé un seuil à 400 minutes ?
À ce stade, plusieurs dizaines de joueurs affichent des valeurs extrêmes dénuées de sens statistique en raison d'un temps de jeu insignifiant. 

Chez Markquis Nowell, par exemple, le `BPM` atteint $+43,3$ et le `PER` $55,5$, pour seulement 4 minutes disputées sur l'année entière. Chez Hamidou Diallo, le `BPM` grimpe à $+18,5$ en 5 minutes. À l'opposé, Trey Jemison enregistre un `BPM` catastrophique de $-33,9$ pour une seule minute de jeu, et Kenneth Lofton Jr. cumule $-32,2$ en 9 minutes. L'inclusion de ces observations créerait des leviers artificiels désastreux pour l'ACP et la classification.

Nous avons donc restreint l'échantillon aux joueurs ayant cumulé au moins 400 minutes sur la saison (soit l'équivalent d'environ 5 à 6 minutes par match ou une vingtaine de rencontres régulières). Ce filtre écarte 188 profils anecdotiques sans amputer la moindre rotation régulière des franchises. L'échantillon final compte ainsi **385 joueurs**, répartis de façon équilibrée entre les postes nominaux : 84 arrières (SG), 82 ailiers (SF), 77 ailiers forts (PF), 71 meneurs (PG) et 71 pivots (C).

### Que montre l'échantillon après nettoyage ?

| Indicateur | Effectif | Minimum | 1er Quartile | Médiane | Maximum |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Fréquence à 3 points (`3PAr`) | 385 | 0,00 | 0,29 | 0,42 | 0,94 |
| Efficacité globale (`TS%`) | 385 | 40,8 % | 54,8 % | 57,6 % | 73,8 % |
| Taux d'usage (`USG%`) | 385 | 5,3 % | 14,5 % | 17,5 % | 39,6 % |
| Passes décisives (`AST%`) | 385 | 3,1 % | 8,1 % | 12,3 % | 45,1 % |
| Rebonds totaux (`TRB%`) | 385 | 3,3 % | 6,8 % | 8,9 % | 29,3 % |
| Contres (`BLK%`) | 385 | 0,1 % | 0,9 % | 1,5 % | 10,0 % |
| Impact global (`BPM`) | 385 | -9,00 | -2,30 | -0,80 | +13,10 |

La médiane du ratio `3PAr` s'établit à 0,42 : plus de quatre tirs sur dix proviennent désormais de l'arrière de l'arc chez un joueur moyen. La dispersion de ce tir chez les ailiers forts (`PF`), qui s'étend de 0 % à plus de 75 %, suggère une très forte hétérogénéité interne au sein d'un même poste. Par ailleurs, le lien négatif structurel observé entre le rebond (`TRB%`) et le tir extérieur ($r = -0,58$) indique que l'espace des performances sera idéalement résumé par une ACP.

**Limites et questions ouvertes :** Les statistiques individuelles de feuille de match mesurent imparfaitement l'activité défensive sans ballon (placement dissuasif, communication). De plus, l'attribution d'un poste unique dans la source d'origine reste conventionnelle. Enfin, nous devrons tester la sensibilité du partitionnement au nombre d'axes factoriels retenus lors de l'ACP.
