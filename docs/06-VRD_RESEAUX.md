# S06 — VRD ET RÉSEAUX

**Projet :** Camping Guinée — 3 hectares — 50 bungalows  
**Échelle plans :** 1/500 (général) — 1/200 (détails)  
**Date :** Juillet 2026

---

## 1. Vue d'ensemble des réseaux

![Synoptique VRD — eau, électricité, assainissement](./schemas/06-vrd-synoptique.png)

---

## 2. Voirie

### 2.1 Composition des routes

| Couche | Épaisseur | Matériau |
|--------|-----------|----------|
| Couche de roulement | 15 cm | Latérite stabilisée (ou béton C20/25) |
| Couche de base | 20 cm | Graveleux latérite |
| Couche de forme | 15 cm | Graveleux compacté |
| Plateforme | Variable | Déblai/remblai compacté |

### 2.2 Inventaire voirie

| Type | Largeur | Longueur | Surface |
|------|---------|----------|---------|
| Route principale | 6,0 m | 800 m | 4 800 m² |
| Allées secondaires | 4,0 m | 450 m | 1 800 m² |
| Chemins piétons | 1,5 m | 300 m | 450 m |
| Places parking | 5×4 m | 50 + 20 | 1 400 m² |
| **Total imperméabilisé** | | | **~8 450 m²** |

### 2.3 Drainage voirie

```
    COUPE TRANSVERSALE ROUTE :

         Surface route
    ═══════════════════════════════ ±0,00
         │                    │
    ─────┤   Caniveau EP U100  ├───── -0,05
         │                    │
         │   Grave base 20 cm  │
    ─────┴────────────────────┴───── -0,35
         │   Fourreaux réseaux │
    ─────┴────────────────────┴───── -0,80 à -1,00
         Pente transversale : 2 % vers caniveaux
         Pente longitudinale : 1,5 % minimum
```

---

## 3. Eau potable

### 3.1 Source et stockage

| Élément | Spécification |
|---------|--------------|
| Forage | Ø 150 mm, profondeur 60–80 m (à confirmer) |
| Débit forage | 5 m³/h minimum |
| Pompe immergée | 2,2 kW, 3 m³/h |
| Surpresseur | 1,5 kW, 3 bars |
| Château d'eau | 15 m hauteur (béton ou métal) |
| Réservoir stockage | 50 m³ (béton armé enterré) |
| Traitement | Chloration légère (0,3 mg/L) |

### 3.2 Réseau de distribution

| Paramètre | Valeur |
|-----------|--------|
| Matériau | PEHD PN16 |
| Diamètre collecteur principal | Ø 63 mm |
| Diamètre branchements | Ø 25 mm |
| Profondeur | 0,80 m minimum |
| Pression service | 2,5 – 3,5 bars |
| Compteurs | 1 par bungalow + 1 général |

### 3.3 Schéma hydraulique

```mermaid
flowchart LR
    FOR[Forage] --> POMPE[Pompe 2,2kW]
    POMPE --> RES[Réservoir 50m³]
    RES --> SURP[Surpresseur]
    SURP --> COL[Collecteur Ø63]
    COL --> A[Secteur A ×17]
    COL --> B[Secteur B ×17]
    COL --> C[Secteur C ×16]
    COL --> COM[Communs]
```

### 3.4 Besoins estimés

| Usage | Consommation |
|-------|-------------|
| Par bungalow / jour | 200 L (4 pers.) |
| Équipements communs / jour | 5 m³ |
| Piscine (appoint) | 2 m³/mois |
| **Total journalier** | **~15 m³/jour** |
| **Total annuel** | **~5 500 m³/an** |

---

## 4. Assainissement

### 4.1 Réseau EU

| Paramètre | Valeur |
|-----------|--------|
| Matériau | PVC CR8 |
| Diamètre collecteur | Ø 160 mm |
| Diamètre branchement | Ø 100 mm |
| Pente | 2 % minimum |
| Profondeur | 1,00 – 1,50 m |
| Regards | 1 tous les 25 m + changements direction |

### 4.2 Station de traitement

| Paramètre | Valeur |
|-----------|--------|
| Type | Biodisc compact ou fosse toutes eaux |
| Capacité | 50 EH (équivalent-habitants) |
| Dimensionnement | 50 bungalows × 4 pers. = 200 EH → station 200 EH |
| Rejet | Épandage agricole ou filière plantée |
| Distance minimum puits | 30 m (norme OMS) |

### 4.3 Schéma assainissement

```
    BUNGALOW ── Ø100 ──┐
    BUNGALOW ── Ø100 ──┤
    BUNGALOW ── Ø100 ──┼── COLLECTEUR Ø160 ── STATION ── REJET
    ...                │                    TRAITEMENT
    SANITAIRE ── Ø100 ─┤
    RESTAU. ── Ø125 ───┘
```

---

## 5. Électricité

### 5.1 Alimentation générale

| Source | Puissance | Rôle |
|--------|-----------|------|
| Solaire photovoltaïque | 80 kWc (200 × 400 Wc) | Production jour |
| Groupe électrogène | 100 kVA diesel | Secours + nuit |
| Réseau SNE (si dispo) | 63 kVA | Alimentation principale |

### 5.2 Besoins

| Poste | Puissance unitaire | Quantité | Total |
|-------|-------------------|----------|-------|
| Bungalow | 2 kW | 50 | 100 kW |
| Piscine (pompe + filtration) | 5 kW | 1 | 5 kW |
| Éclairage public | 0,05 kW | 30 | 1,5 kW |
| Restaurant / cuisine | 15 kW | 1 | 15 kW |
| Surpresseur eau | 1,5 kW | 1 | 1,5 kW |
| **Total installé** | | | **~125 kW** |
| **Simultanéité (0,6)** | | | **~75 kW** |

### 5.3 Réseau BT

| Paramètre | Valeur |
|-----------|--------|
| Tension | 220/380 V — 50 Hz |
| Câble collecteur | Cu 3×95 + 1×50 mm² |
| Câble branchement | Cu 3×6 mm² / bungalow |
| Protection | Disjoncteur différentiel 30 mA par unité |
| Éclairage public | LED 50 W sur candélabre 4 m |
| Mise à la terre | Prise de terre < 10 Ω |

### 5.4 Schéma unifilaire simplifié

```
    [SOLAIRE 80kWc] ──┐
                      ├── [COFFRET GENERAL] ── [TGBT] ── Réseaux
    [GROUPE 100kVA] ──┤                              │
                      │                              ├── Secteur A
    [SNE 63kVA] ──────┘                              ├── Secteur B
                                                       ├── Secteur C
                                                       └── Communs
```

---

## 6. Eaux pluviales

### 6.1 Calcul de crue (simplifié)

```
    Surface imperméabilisée : 5 200 m²
    Coefficient de ruissellement : 0,7
    Intensité pluie (Guinée, 10 ans) : 120 mm/h
    Durée : 1 h

    Débit : Q = C × i × S = 0,7 × 0,033 × 5200 = 120 L/s
    Volume à stocker (1h) : 120 × 3600 / 1000 = 432 m³

    → Bassin de rétention dimensionné : 80 m³ (crue 15 min)
    + Noues drainantes le long voiries
```

### 6.2 Réseau EP

| Élément | Spécification |
|---------|--------------|
| Caniveaux | U100 béton le long routes |
| Noues | Gravier + géotextile, largeur 0,5 m |
| Bassin rétention | 20 × 4 × 1 m = 80 m³ |
| Rejet | Vers espace vert ou exutoire naturel |
| EP toitures | Gouttières → caniveaux (pas de mélange EU) |

---

## 7. Télécommunications

| Réseau | Spécification |
|--------|--------------|
| WiFi site | 6 points d'accès (1 par secteur + hub) |
| Fibre / 4G | Backhaul depuis opérateur local |
| Interphone | Guérite ↔ accueil |
| Caméras | 8 caméras IP (entrée, piscine, hub) |

---

## 8. Plan de récolement

| Réseau | Couleur repère | Profondeur |
|--------|---------------|------------|
| Eau potable | Bleu | 0,80 m |
| Assainissement | Vert | 1,00 – 1,50 m |
| Électricité | Rouge | 0,60 m |
| Télécom | Orange | 0,50 m |
| EP | Jaune | 0,30 m (caniveau) |

---

## 9. Quantitatif VRD

| Poste | Unité | Quantité |
|-------|-------|----------|
| Déblai/remblai | m³ | 3 500 |
| Grave/voirie | m³ | 1 800 |
| PEHD Ø63 | ml | 1 200 |
| PEHD Ø25 | ml | 1 500 |
| PVC EU Ø160 | ml | 800 |
| PVC EU Ø100 | ml | 2 000 |
| Câble Cu 3×95 | ml | 900 |
| Câble Cu 3×6 | ml | 2 500 |
| Candélabres LED | unité | 30 |
| Regards EU | unité | 35 |
| Bassin rétention | m³ | 80 |

---

*Référence croisée : [01-PLAN_MASSE.md](./01-PLAN_MASSE.md) | [07-EQUIPEMENTS_COMMUNS.md](./07-EQUIPEMENTS_COMMUNS.md)*
