# S05 — STRUCTURE ET FONDATIONS

**Projet :** Camping Guinée — Bungalow type B-30  
**Normes de référence :** Eurocode 0/1/2 (adapté), BAEL (vérification)  
**Zone sismique :** Faible (Guinée — pas de calcul sismique obligatoire)  
**Date :** Juillet 2026

---

## 1. Hypothèses géotechniques (provisoires)

> **À confirmer par étude G2 obligatoire avant exécution**

| Paramètre | Valeur supposée |
|-----------|----------------|
| Nature du sol | Latérite / argile sableuse |
| Cohésion c | 20 kPa |
| Angle frottement φ | 28° |
| Contrainte admissible σ_adm | 150 kPa |
| Nappe phréatique | > 3 m (saison sèche) |
| Profondeur semelle | 80 cm minimum |

---

## 2. Charges de calcul

### 2.1 Charges permanentes (G)

| Élément | Charge (kN/m²) |
|---------|---------------|
| Toiture (tôle + charpente) | 0,35 |
| Plafond + isolation | 0,15 |
| Murs brique (surface développée) | 3,50 (linéaire) |
| Dalle sol 8 cm | 2,00 |
| **Total G toiture** | **0,50 kN/m²** |

### 2.2 Charges d'exploitation (Q)

| Élément | Charge (kN/m²) |
|---------|---------------|
| Plancher RDC (habitation légère) | 1,50 |
| Toiture (non accessible) | 0,00 |
| Vent (zone faible) | 0,60 |

### 2.3 Combinaison ELU

```
    q_ELU = 1,35 × G + 1,50 × Q
    q_ELU toiture = 1,35 × 0,50 + 1,50 × 0,60 = 1,58 kN/m²
    q_ELU plancher = 1,35 × 2,00 + 1,50 × 1,50 = 4,95 kN/m²
```

---

## 3. Plan de fondations

![Plan de fondations — semelles filantes et dalle BA](./schemas/05-fondations.png)

---

## 4. Semelles filantes

### 4.1 Semelle sous murs porteurs

| Paramètre | Valeur |
|-----------|--------|
| Section | 600 × 300 mm (L × H) |
| Béton | C25/30 (dosage 350 kg/m³ ciment) |
| Armature inférieure | 4 HA10 (2 par nappe) |
| Armature transversale | HA8 espacés 20 cm |
| Enrobage | 3 cm |
| Longueur totale | ~36 m (périmètre + cloisons porteuses) |
| Volume béton | ~6,5 m³ / bungalow |

### 4.2 Semelle sous cloisons (non porteuses légères)

| Paramètre | Valeur |
|-----------|--------|
| Section | 400 × 200 mm |
| Armature | 2 HA8 |
| Longueur | ~8 m |

---

## 5. Dalle de sol

| Paramètre | Valeur |
|-----------|--------|
| Épaisseur | 80 mm |
| Béton | C20/25 |
| Treillis soudé | ST25 (6,00 × 3,00 m) |
| Joint de dilatation | Mousse polyéthylène périphérie |
| Revêtement | Carrelage 45×45 sur chape 3 cm |

---

## 6. Murs porteurs — Maçonnerie brique cuite

### 6.1 Composition

```
    COUPE MUR PORTEUR :

    ┌─────────────────────────────────────────┐
    │ Enduit extérieur ciment 15 mm           │
    ├─────────────────────────────────────────┤
    │ BRIQUE CUITE PLEINE 200 mm              │
    │ (20 × 10 × 40 cm)                       │
    │ Mortier ciment/sable 1:4                │
    ├─────────────────────────────────────────┤
    │ Enduit intérieur ciment 10 mm           │
    └─────────────────────────────────────────┘
    Épaisseur totale : 225 mm
```

### 6.2 Vérification portance

```
    Mur porteur le plus sollicité :
    - Longueur de flambement : L₀ = 2,40 m (HSP)
    - Épaisseur : e = 20 cm
    - Slenderness : λ = L₀/e = 12 (< 20 → OK)

    Charge linéaire mur :
    G_mur = 0,20 × 1,00 × 2,40 × 18 kN/m³ = 8,64 kN/m
    G_toiture reprise = 0,50 × 3,75/2 = 0,94 kN/m
    Q_toiture = 0 kN/m
    N_ELU = 1,35 × (8,64 + 0,94) = 12,9 kN/m

    Contrainte : σ = N / A = 12900 / (200 × 1000) = 0,065 MPa
    σ_adm brique : 1,5 MPa → Marge : 23× → OK
```

### 6.3 Chaînages

| Type | Section | Armature | Position |
|------|---------|----------|----------|
| Chaînage bas | 20 × 20 cm | 4 HA10 | En fond de semelle |
| Chaînage haut | 20 × 20 cm | 4 HA10 | Sous toiture |
| Chaînage linteau | 20 × 20 cm | 4 HA10 + 2 HA8 | Au-dessus ouvertures |
| Poteau d'angle | 20 × 20 cm | 4 HA12 | 4 angles bungalow |

---

## 7. Charpente métallique

### 7.1 Principe

Pas de bois traité → **charpente 100 % métallique**

```
    PRINCipe TOITURE 2 PENTES :

              FAÎTAGE
                │
         ╱──────┼──────╲
        ╱       │       ╲
       ╱   IPE 120      ╲    ← faîtière
      ╱    (portée 7,5m) ╲
     ╱                     ╲
    ╱──── IPE 80 ──────────╲  ← panne faîtière
   ╱                         ╲
  ╱──── IPE 80 esp. 1,2 m ────╲  ← panne intermédiaire
 ╱                               ╲
╱──── IPE 80 (pannes) ────────────╲
│                                  │
MUR PORTEUR                   MUR PORTEUR
```

### 7.2 Sections

| Élément | Section | Longueur | Poids |
|---------|---------|----------|-------|
| Faîtière | IPE 120 | 7,50 m | 94 kg |
| Pannes | IPE 80 (esp. 1,2 m) | 7 × 4,00 m | 168 kg |
| Contreventement | Tube 40×40 | 8 ml | 25 kg |
| **Total acier** | | | **~290 kg/bungalow** |

### 7.3 Fixation

- Platine soudée base pannes → chevilles chimiques M12 dans chaînage haut
- Traitement anticorrosion : peinture 3 couches (primaire + 2 finitions)
- Liaison tôle : vis autoforeuses every 30 cm

---

## 8. Couverture

| Paramètre | Valeur |
|-----------|--------|
| Matériau | Tôle bac acier prélaquée 0,5 mm |
| Couleur | RAL 8004 (cuivre) ou RAL 6028 (vert) |
| Pente | 15 % minimum |
| Fixation | Vis autoforeuse + EPDM |
| Gouttière | PVC demi-ronde Ø 125 mm |
| Descente EP | PVC Ø 80 mm |

---

## 9. Quantitatif structure par bungalow

| Poste | Unité | Quantité |
|-------|-------|----------|
| Brique cuite 20×10×40 | unité | 2 800 |
| Mortier ciment (m³) | m³ | 1,2 |
| Béton fondations C25/30 | m³ | 7,0 |
| Acier HA (kg) | kg | 350 |
| Acier charpente (kg) | kg | 290 |
| Tôle bac acier (m²) | m² | 38 |
| Treillis ST25 (m²) | m² | 30 |
| Enduit (m²) | m² | 120 |

---

## 10. Quantitatif structure TOTAL (50 bungalows)

| Poste | Quantité totale |
|-------|----------------|
| Briques | 140 000 unités |
| Béton | 350 m³ |
| Acier HA | 17 500 kg |
| Acier charpente | 14 500 kg |
| Tôle bac acier | 1 900 m² |

---

## 11. Notes d'exécution

1. **Ne pas démarrer** sans rapport géotechnique G2
2. Cure béton : 7 jours minimum (arrosage 2×/jour)
3. Maçonnerie : joints 10 mm, arase tous les 1,20 m
4. Chaînages : couler en continu, pas de joints froids
5. Charpente : montage après 28 jours séchage chaînage haut
6. Contrôle : 1 essai béton / 50 m³ (éprouvette 28 jours)

---

*Référence croisée : [03-LOGEMENT_TYPE.md](./03-LOGEMENT_TYPE.md) | [06-VRD_RESEAUX.md](./06-VRD_RESEAUX.md)*
