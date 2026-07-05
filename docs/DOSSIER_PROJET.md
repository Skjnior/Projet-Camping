# DOSSIER DE PROJET — CAMPING GUINÉE

## Mobil-homes en briques cuites — 50 logements sur 3 hectares

| Élément | Valeur |
|---------|--------|
| **Projet** | Camping touristique résidentiel |
| **Localisation** | République de Guinée (Afrique de l'Ouest) |
| **Superficie totale** | 3 hectares (30 000 m²) |
| **Capacité d'hébergement** | 50 logements type mobil-home |
| **Surface unitaire** | 30 m² (2 chambres) |
| **Matériau principal** | Briques cuites traditionnelles |
| **Références visuelles** | Dossier `../img/` + modèles européens Capfun / Idéal Camping |
| **Date du dossier** | Juillet 2026 |
| **Statut** | Avant-projet sommaire (APS) — à valider par bureau d'études local |
| **Schémas** | PNG professionnels dans [`./schemas/`](./schemas/) — générés via `scripts/generate_schemas.py` |

---

## 1. Présentation générale

### 1.1 Contexte et objectif

Ce projet vise la création d'un **camping moderne de standing moyen+** en Guinée, inspiré des modèles européens (Capfun, Idéal Camping, Le Devançon, Les Marmottes) mais **adapté aux contraintes locales** :

- Absence de bois traité → **structure et murs en briques cuites**
- Climat tropical guinéen (saison sèche / saison des pluies)
- Besoin de durabilité, faible entretien, résistance aux termites et à l'humidité
- Densité maîtrisée : **50 logements sur 3 ha** (600 m²/logement en moyenne)

### 1.2 Concept architectural

Chaque « mobil-home » est en réalité un **bungalow permanent en maçonnerie**, reproduisant les proportions et le confort d'un mobil-home européen de 30 m² :

- 2 chambres (4 couchages standard, extensible à 6)
- Salon / coin cuisine
- Salle d'eau (douche, lavabo, WC)
- Terrasse couverte en briques (3 m²)
- Toiture à deux pentes en tôle bac acier sur charpente métallique

### 1.3 Références analysées

Les images de référence (`../img/`) montrent :

| Référence | Enseignement pour le projet |
|-----------|----------------------------|
| Capfun (vue aérienne) | Hub central aquatique + logements en rangées |
| Camping côtier | Haies de séparation, terrasses, parking par parcelle |
| Idéal Camping (plan) | Numérotation des parcelles, sanitaires centraux, boucle routière |
| Le Devançon (plan) | Zonage A/B/C/D, plan d'évacuation incendie |
| Les Marmottes (plan) | Allées nommées, points eau/électricité, PMR |
| Le Roc Del Rey (plan) | Entrée/sortie, aire de vidange, piscine |

---

## 2. Données du site

### 2.1 Superficies

| Zone | Surface (m²) | % du site |
|------|-------------|-----------|
| Parcelles logements (50 × 480 m²) | 24 000 | 80,0 % |
| Voirie et chemins internes | 2 700 | 9,0 % |
| Équipements communs (accueil, piscine, sanitaires, aire de jeux) | 2 400 | 8,0 % |
| Espaces verts tampon / plantation | 900 | 3,0 % |
| **TOTAL** | **30 000** | **100 %** |

### 2.2 Densité

- **Emprise au sol logements** : 50 × 33 m² (fondation) = 1 650 m²
- **Coefficient d'occupation des sols (COS)** : 1 650 / 30 000 = **5,5 %**
- **Espace vert par logement** : ~570 m² (parcelle − emprise)
- Comparaison : densité inférieure aux campings européens de référence → **confort et végétalisation accrus**

### 2.3 Orientation et climat

| Paramètre | Recommandation |
|-----------|----------------|
| Température moyenne | 24–32 °C |
| Pluviométrie | 3 000–4 000 mm/an (pic juin–octobre) |
| Vent dominant | Harmattan (NE) en saison sèche |
| Orientation des bungalows | Façade principale **Sud ou Sud-Est** (éviter soleil direct chambres à l'ouest) |
| Survol toiture | Débord de 60 cm + ventilatio n sous toiture (faux plafond ventilé) |
| Ventilation | Ouvertures croisées, grille haute sous toiture |

---

## 3. Programme fonctionnel

### 3.1 Logements (50 unités)

| Désignation | Quantité | Surface | Remarques |
|-------------|----------|---------|-----------|
| Bungalow T3 camping (2 ch.) | 48 | 30 m² | Standard |
| Bungalow PMR | 2 | 30 m² | Porte 90 cm, SDB adaptée, rampe |
| **Total logements** | **50** | **1 500 m² SHON** | |

### 3.2 Équipements communs

| Équipement | Surface | Capacité |
|------------|---------|----------|
| Accueil / réception / bureau | 80 m² | 2 postes |
| Snack-bar / restaurant couvert | 120 m² | 40 couverts |
| Bloc sanitaire central n°1 | 60 m² | 8 WC + 8 douches (H/F) |
| Bloc sanitaire central n°2 | 60 m² | 8 WC + 8 douches (H/F) |
| Laverie | 30 m² | 4 lave-linge |
| Piscine + plage | 350 m² (150 m² eau) | 50 baigneurs |
| Aire de jeux enfants | 200 m² | 2–12 ans |
| Local technique / compteur | 40 m² | Groupes électrogènes, surpresseur |
| Guérite sécurité | 12 m² | 1 agent |
| Parking visiteurs | 600 m² | 20 places |
| Aire de vidange (camping-cars futurs) | 40 m² | Prévision |
| Point de regroupement urgence | 200 m² | 150 personnes |

### 3.3 Voirie

| Élément | Longueur / surface |
|---------|-------------------|
| Route principale interne (6 m) | 800 m linéaires |
| Allées secondaires (4 m) | 450 m linéaires |
| Allées piétonnes (1,5 m) | 300 m linéaires |
| Place parking par parcelle | 1 place / logement (20 m²) |

---

## 4. Choix constructifs — Adaptation Guinée

### 4.1 Pourquoi les briques cuites ?

| Critère | Bois traité (Europe) | Brique cuite (Guinée) |
|---------|---------------------|----------------------|
| Disponibilité locale | Importée, chère | **Production locale abondante** |
| Termites | Vulnérable | **Résistant** |
| Humidité / pluies | Pourriture | **Durable** |
| Entretien | Traitement régulier | Faible |
| Isolation thermique | Moyenne | Bonne masse thermique |
| Durée de vie | 15–20 ans | **50+ ans** |

### 4.2 Composition des murs

```
Coupe mur extérieur :
┌─────────────────────────────────────┐
│ Enduit ciment 1,5 cm                │
│ Brique cuite pleine 20 cm           │
│ Enduit intérieur 1 cm               │
└─────────────────────────────────────┘
Épaisseur totale : 22,5 cm
```

### 4.3 Toiture

- Charpente : **fer métallique** (IPE 80 / tube carré 40×40)
- Couverture : **tôle bac acier** prélaquée 0,5 mm (couleur rouge terre ou vert)
- Pente : 15 % (8,5°) minimum pour évacuation pluies tropicales
- Gouttière : PVC + descente vers réseau EP
- Faux plafond ventilé : planche PVC ou natte bambou (non structurelle)

### 4.4 Fondations

- Semelles filantes 60 × 30 cm sous murs porteurs
- Longrines béton armé BA dosé à 350 kg/m³
- Dalle béton 8 cm (optionnelle) ou sol brique + carrelage
- Profondeur semelle : **80 cm minimum** (portance sol argileux tropical)

---

## 5. Réseaux et VRD

### 5.1 Eau potable

- Source : forage + château d'eau (surélévation 15 m)
- Réseau enterré PEHD Ø 63 mm en boucle
- Compteur individuel par bungalow (48 + 2 PMR)
- Surpresseur + réservoir 50 m³

### 5.2 Assainissement

- Réseau EU gravitaire PVC Ø 100–160 mm
- Station de traitement compacte (biodisc ou fosse toutes eaux + épandage)
- Regard de visite tous les 25 m
- Séparatif EU/EP obligatoire

### 5.3 Électricité

- Alimentation : réseau SNE ou **groupe électrogène + solaire hybride**
- Puissance totale estimée : 150 kW (50 × 2 kW + communs)
- Réseau enterré câble Cu 3×16 mm² par rangée
- Éclairage public LED sur allées (30 candélabres)

### 5.4 Drainage eaux pluviales

- Noues drainantes le long des voiries
- Bassin de rétention 80 m³ (crue saison des pluies)
- Pentes terrain : 1,5 % minimum vers collecteurs

---

## 6. Phasage de réalisation

| Phase | Contenu | Durée estimée |
|-------|---------|---------------|
| **Phase 0** | Études sol (G2), permis, bornage | 3 mois |
| **Phase 1** | VRD, forage, clôture, accueil | 4 mois |
| **Phase 2** | Blocs sanitaires, piscine, réseaux | 3 mois |
| **Phase 3** | 17 bungalows (secteur A) | 4 mois |
| **Phase 4** | 17 bungalows (secteur B) | 4 mois |
| **Phase 5** | 16 bungalows (secteur C) + finitions | 4 mois |
| **Phase 6** | Paysagisme, signalétique, ouverture | 2 mois |
| **TOTAL** | | **24 mois** |

---

## 7. Estimation budgétaire (ordre de grandeur)

> Prix indicatifs Guinée 2026 — à affiner par devis locaux

| Poste | Coût unitaire | Quantité | Total (GNF) |
|-------|--------------|----------|-------------|
| Bungalow 30 m² clé en main | 85 000 000 | 50 | 4 250 000 000 |
| VRD (voirie, réseaux) | Forfait | 1 | 1 200 000 000 |
| Équipements communs | Forfait | 1 | 800 000 000 |
| Piscine + local technique | Forfait | 1 | 450 000 000 |
| Études + permis + clôture | Forfait | 1 | 300 000 000 |
| **TOTAL ESTIMÉ** | | | **~7 000 000 000 GNF** |
| | | | **(~700 000 EUR)** |

---

## 8. Réglementation et démarches (Guinée)

| Étape | Autorité | Document |
|-------|----------|----------|
| Bornage terrain | Notaire + Géomètre | Certificat de propriété |
| Étude d'impact | Bureau d'études agréé | EIES |
| Permis de construire | Commune / Préfecture | PC |
| Autorisation exploitation | Ministère du Tourisme | Licence camping |
| Contrôle électrique | SNE / bureau agréé | Conformité |
| Assainissement | Direction de l'Hygiène | Visa sanitaire |

> **Important** : Ce dossier constitue une base de conception. La validation par un **architecte et ingénieur inscrits au ordre guinéen** est obligatoire avant tout dépôt de permis.

---

## 9. Index des documents techniques

| Fichier | Contenu |
|---------|---------|
| [ARCHITECTURE.md](./ARCHITECTURE.md) | Document maître — plans et schémas |
| [01-PLAN_MASSE.md](./01-PLAN_MASSE.md) | Plan de masse et implantation |
| [02-ZONAGE.md](./02-ZONAGE.md) | Plan de zonage fonctionnel |
| [03-LOGEMENT_TYPE.md](./03-LOGEMENT_TYPE.md) | Bungalow type 30 m² |
| [04-PLANS_ARCHITECTURAUX.md](./04-PLANS_ARCHITECTURAUX.md) | Coupes, façades, plans |
| [05-STRUCTURE_FONDATIONS.md](./05-STRUCTURE_FONDATIONS.md) | Génie civil — structure |
| [06-VRD_RESEAUX.md](./06-VRD_RESEAUX.md) | VRD, eau, électricité, assainissement |
| [07-EQUIPEMENTS_COMMUNS.md](./07-EQUIPEMENTS_COMMUNS.md) | Accueil, piscine, sanitaires |
| [08-SECURITE_EVACUATION.md](./08-SECURITE_EVACUATION.md) | Sécurité incendie et évacuation |
| [09-ESTIMATION_PHASES.md](./09-ESTIMATION_PHASES.md) | Quantitatif détaillé et phasage |

---

## 10. Hypothèses et données à compléter

Les éléments suivants seront affinés lors de la réception des informations complémentaires :

- [ ] Coordonnées GPS exactes du terrain
- [ ] Région / préfecture / commune
- [ ] Résultat étude géotechnique (G1/G2)
- [ ] Disponibilité raccordement électrique SNE
- [ ] Source d'eau confirmée (forage, rivière, réseau)
- [ ] Budget définitif du maître d'ouvrage
- [ ] Standing visé (économique / confort / premium)

---

*Document rédigé conformément aux pratiques APS (Avant-Projet Sommaire) — Normes de référence : Eurocode 0/1/2 (adapté), DTU maçonnerie, règles parasismiques zone faible.*
