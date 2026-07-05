# S04 — PLANS ARCHITECTURAUX

**Projet :** Camping Guinée — Bungalow type B-30  
**Échelle :** 1/50 (plans) — 1/20 (détails)  
**Date :** Juillet 2026

---

## 1. Plan de toiture

```
                        7 700 (débord 10 cm chaque côté)

    ┌─────────────────────────────────────────────────────┐
    │                                                     │
    │   ╱                                           ╲     │
    │  ╱              PENTE 15 % (Nord)              ╲    │
    │ ╱                                               ╲   │
    │╱─────────────────────── FAÎTAGE ─────────────────╲  │
    │╲                                                 ╱  │
    │ ╲              PENTE 15 % (Sud)               ╱    │
    │  ╲                                           ╱     │
    │   ╲                                         ╱      │
    │                                                     │
    └─────────────────────────────────────────────────────┘
                        4 200

    Gouttière : côté Sud (façade principale)
    Lucarnes : 2 × 40×40 cm (ventilation chambres)
    Évacuation EP : 2 descentes PVC Ø 80 mm
```

---

## 2. Élévation Façade Sud (principale)

![Élévation façade Sud — échelle 1:50](./schemas/04-bungalow-elevation-sud.png)

| Élément | Cote |
|---------|------|
| Faîtage | +2,80 m |
| Mur haut | +2,40 m |
| Largeur | 7 500 mm |
| Matériaux | Enduit ciment, brique 20 cm, tôle bac acier |

---

## 3. Élévation Façade Nord (arrière)

```
    +2,80 ┬ ─ ─ ─ ─ ─ ─ ─ ─ FAÎTAGE ─ ─ ─ ─ ─ ─ ─ ─
          │          ╱╲
          │         ╱  ╲
    +2,40 ┼────────╱────╲───────────────────────────
          │       │      │
          │       │      │
          │  ┌────┤      ├────┐
          │  │ FEN│      │FEN │   ← fenêtres chambres
          │  │150 │      │120 │
          │  │sal.│      │ch2 │
          │  └────┤      ├────┘
          │       │      │
          │       │ SDB  │       ← petite fenêtre SDB 40×40
          │       │      │
    ±0,00 ┴──────────────────────────────────────────
          │← 7 500 →│

    Note : pas de terrasse côté Nord
    Gouttière + descente EP visible
```

---

## 4. Élévation Façade Est

```
    +2,80 ┬ ─ ─ ─ FAÎTAGE ─ ─ ─ ─
          │      ╱╲
    +2,40 ┼─────╱──╲──────────────
          │    │    │
          │    │    │   Mur aveugle chambre 1
          │    │    │   (sauf fenêtre Nord)
          │    │    │
    ±0,00 ┴──────────────────────
          │← 4 000 →│
```

---

## 5. Élévation Façade Ouest

```
    +2,80 ┬ ─ ─ ─ FAÎTAGE ─ ─ ─ ─
          │      ╱╲
    +2,40 ┼─────╱──╲──────────────
          │    │    │
          │    │    │   Mur aveugle chambre 2
          │    │    │
          │    │    │
    ±0,00 ┴──────────────────────
          │← 4 000 →│
```

---

## 6. Coupe Longitudinale A-A (Sens Est-Ouest)

![Coupe transversale B-B — structure et fondations](./schemas/04-bungalow-coupe-transversale.png)

---

## 7. Coupe Transversale B-B (Sens Nord-Sud)

```
    +2,80 ┬ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─
          │         ╱╲
          │        ╱  ╲
    +2,40 ┼───────╱────╲──────────────────────────
          │      │      │
          │      │      │  ← lucarnes ventilation
          │      │      │
          │ CH1  │ CH2  │  ← cloisons brique 10 cm
          │      │      │
          │      │      │
          │      │ SDB  │
    ±0,00 ┼──────┴──────┴──────────────────────────
          │← 3 000 →│← 2 500 →│← 4 500 →│
          │  Ch.1   │  Ch.2   │ Salon+SDB│
```

---

## 8. Plan plafond (éclairage et ventilation)

```
    ┌───────────────────────────────────────────────────┐
    │                                                   │
    │   ┌─────────┐              ┌─────────┐           │
    │   │ PLAF.   │              │ PLAF.   │           │
    │   │ LED 18W │              │ LED 18W │           │
    │   └─────────┘              └─────────┘           │
    │                                                   │
    │   ┌ LUCARNE VENT. ┐      ┌ LUCARNE VENT. ┐     │
    │   └───────────────┘      └───────────────┘     │
    │                                                   │
    │              ┌─────────┐                          │
    │              │ PLAF.   │                          │
    │              │ LED 36W │                          │
    │              └─────────┘                          │
    │                                                   │
    │   ┌─────────┐   ┌─────────┐                      │
    │   │ PLAF.   │   │ VMC     │                      │
    │   │ LED 18W │   │ SDB     │                      │
    │   └─────────┘   └─────────┘                      │
    │                                                   │
    └───────────────────────────────────────────────────┘

    Éclairage total : 90 W LED / bungalow
    Ventilation : 2 lucarnes + 1 VMC SDB
```

---

## 9. Détail menuiserie — Coupe

```
    Coupe fenêtre type :

         Mur ext.  │ Enduit │ Brique │ Enduit │ Mur int.
                     1,5cm    20cm     1cm
         ──────────┤────────┤────────┤────────┤─────────
                     ┌──────────────────┐
                     │  ALU laqué blanc │
                     │  ┌────────────┐  │
                     │  │ Vitrage 4mm│  │
                     │  └────────────┘  │
                     └──────────────────┘
                     ├── Appui béton ──┤
                     │    15 cm         │
```

---

## 10. Cotes principales — Tableau récapitulatif

| Élément | Cote (mm) |
|---------|-----------|
| Longueur totale (hors tout) | 7 500 |
| Largeur totale (hors tout) | 4 400 (avec terrasse) |
| Hauteur sous plafond | 2 400 |
| Hauteur faîtage | 2 800 |
| Épaisseur mur porteur | 200 |
| Épaisseur cloison | 100 |
| Porte entrée | 900 × 2 100 |
| Fenêtre max | 1 500 × 1 000 |
| Seuil porte | 0 (PMR) / 20 mm (standard) |
| Pente toiture | 15 % |
| Débord toiture | 100 (tous côtés) |

---

## 11. Nomenclature des plans

| Plan n° | Désignation | Échelle |
|---------|-------------|---------|
| A-01 | Plan RDC | 1/50 |
| A-02 | Plan toiture | 1/50 |
| A-03 | Élévation Sud | 1/50 |
| A-04 | Élévation Nord | 1/50 |
| A-05 | Élévation Est | 1/50 |
| A-06 | Élévation Ouest | 1/50 |
| A-07 | Coupe longitudinale A-A | 1/50 |
| A-08 | Coupe transversale B-B | 1/50 |
| A-09 | Plan plafond | 1/50 |
| A-10 | Détail menuiseries | 1/20 |

---

*Référence croisée : [03-LOGEMENT_TYPE.md](./03-LOGEMENT_TYPE.md) | [05-STRUCTURE_FONDATIONS.md](./05-STRUCTURE_FONDATIONS.md)*
