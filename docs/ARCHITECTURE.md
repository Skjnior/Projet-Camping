# ARCHITECTURE — DOCUMENT MAÎTRE

## Camping Guinée — 50 bungalows briques cuites — 3 hectares

**Échelle plan de masse : 1/500** | **Échelle bungalows : 1/50**  
**Schémas générés :** Matplotlib (style plans techniques CAD) — dossier `./schemas/`

---

## Vue d'ensemble

![Vue d'ensemble architecture — plans bungalow B-30](./schemas/00-architecture-overview.png)

---

## Sommaire des schémas

| N° | Schéma | Image | Document |
|----|--------|-------|----------|
| S01 | Plan de masse | [01-plan-masse.png](./schemas/01-plan-masse.png) | [01-PLAN_MASSE.md](./01-PLAN_MASSE.md) |
| S02 | Zonage | [02-zonage.png](./schemas/02-zonage.png) | [02-ZONAGE.md](./02-ZONAGE.md) |
| S03 | Bungalow RDC | [03-bungalow-plan-rdc.png](./schemas/03-bungalow-plan-rdc.png) | [03-LOGEMENT_TYPE.md](./03-LOGEMENT_TYPE.md) |
| S04 | Façades & coupes | [04-bungalow-elevation-sud.png](./schemas/04-bungalow-elevation-sud.png) | [04-PLANS_ARCHITECTURAUX.md](./04-PLANS_ARCHITECTURAUX.md) |
| S05 | Fondations | [05-fondations.png](./schemas/05-fondations.png) | [05-STRUCTURE_FONDATIONS.md](./05-STRUCTURE_FONDATIONS.md) |
| S06 | VRD réseaux | [06-vrd-synoptique.png](./schemas/06-vrd-synoptique.png) | [06-VRD_RESEAUX.md](./06-VRD_RESEAUX.md) |
| S07 | Hub central | [07-hub-central.png](./schemas/07-hub-central.png) | [07-EQUIPEMENTS_COMMUNS.md](./07-EQUIPEMENTS_COMMUNS.md) |
| S08 | Évacuation | [08-evacuation.png](./schemas/08-evacuation.png) | [08-SECURITE_EVACUATION.md](./08-SECURITE_EVACUATION.md) |

---

## S01 — Plan de masse général

![Plan de masse — 3 ha, 50 bungalows](./schemas/01-plan-masse.png)

**Dimensions site :** 200 m × 150 m = 30 000 m² (3 ha)  
**Clôture périmétrique :** 700 m linéaires (hauteur 2,5 m)

---

## S02 — Plan de zonage

![Plan de zonage fonctionnel](./schemas/02-zonage.png)

---

## S03 — Plan RDC bungalow B-30

![Plan RDC — 30 m², 2 chambres](./schemas/03-bungalow-plan-rdc.png)

**Surface habitable :** 30,0 m² | **Emprise au sol :** 33,0 m² (avec terrasse)

---

## S04 — Élévation et coupes

### Façade Sud

![Élévation façade Sud — échelle 1:50](./schemas/04-bungalow-elevation-sud.png)

### Coupe transversale B-B

![Coupe transversale B-B — structure](./schemas/04-bungalow-coupe-transversale.png)

---

## S05 — Plan de fondations

![Plan de fondations — semelles et dalle](./schemas/05-fondations.png)

---

## S06 — Synoptique VRD

![Synoptique réseaux VRD](./schemas/06-vrd-synoptique.png)

---

## S07 — Hub central

![Plan hub central — équipements communs](./schemas/07-hub-central.png)

---

## S08 — Plan évacuation incendie

![Plan évacuation et sécurité incendie](./schemas/08-evacuation.png)

---

## Nomenclature des bungalows

| Secteur | Numéros | Quantité | Particularités |
|---------|---------|----------|----------------|
| A | A01 – A17 | 17 | A01 PMR, A02 PMR |
| B | B01 – B17 | 17 | Standard |
| C | C01 – C16 | 16 | Standard |
| **Total** | | **50** | |

---

## Matériaux — Palette générale

| Élément | Matériau | Finition |
|---------|----------|----------|
| Murs porteurs | Brique cuite 20×10×40 cm | Enduit ciment blanc ext. |
| Cloisons | Brique creuse 10 cm | Enduit intérieur |
| Toiture | Tôle bac acier RAL 8004 | — |
| Charpente | Fer IPE / tube carré | Peinture antirouille |
| Menuiseries | Aluminium laqué blanc | Vitrage clair 4 mm |
| Sol intérieur | Carrelage grès cérame 45×45 | Antidérapant SDB |

---

## Régénérer les schémas

```bash
python3 scripts/generate_schemas.py
```

Les fichiers PNG sont exportés dans `docs/schemas/` à 200 DPI.
