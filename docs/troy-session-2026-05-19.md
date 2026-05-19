# Troy Pain Hunter — Session 2026-05-19

**Profil utilisateur :** Micro-SaaS passif · 5-10h/semaine · Bootstrap + 1000€ max

---

## Sources scrapées

- **292 résultats** (Reddit + Google) — Twitter/Facebook skippés (tokens absents)
- **4 scopes** : annoying (100), saas (65), physical (62), freelance (65)
- **Posts sources clés** : tous datés du 12–19 mai 2026 (très frais)

---

## Top 4 pains identifiés (étape 1)

| # | Pain | Score /15 | Source |
|---|------|-----------|--------|
| 1 | Orthodontiste trie photos patients manuellement | **14/15** | [r/orthodontics 2026-05-19](https://reddit.com/r/orthodontics/comments/1thgx4t/) |
| 2 | Freelancers multi-clients : voix qui se pollue | **11/15** | [r/AIWritingHub 2026-05-17](https://reddit.com/r/AIWritingHub/comments/1tfy5z3/) |
| 3 | UGC = 80% client management, 20% créatif | **10/15** | [r/buhaydigital 2026-05-18](https://reddit.com/r/buhaydigital/comments/1tgbcoq/) |
| 4 | Scope creep freelance impossible à tracker | **10/15** | [r/advancedentrepreneur 2026-05-18](https://reddit.com/r/advancedentrepreneur/comments/1tgi32k/) |

---

## Analyse approfondie — 2 finalistes

### 🦷 Photo Sorter Dentaire

**Concept :** Outil standalone qui auto-organise les photos cliniques reçues par email/WhatsApp/téléphone par patient, date et type (face, profil, intraoral).

#### Concurrence (étape 3)
- Carestream, Dolphin Imaging, Ortho2, WaveOrtho, Sensei Cloud → tous des suites EHR complètes ($300–600/mois)
- Aucun outil standalone pour le tri de photos uniquement
- **Gap confirmé**

#### Trouvabilité clients
- `r/orthodontics`, OrthoTown, Dentaltown, LinkedIn "orthodontist private practice"
- Estimation : **15–30 min** pour trouver un premier prospect

#### Distribution
- **Sales Company** — B2B niche, cold outreach cabinets médicaux nécessaire

#### Sizing financier (étape 4)
```
TAM  : ~$5.1M  (10,800 orthodontistes US + 4,000 FR)
SAM  : ~$2.7M  (7,800 cabinets privés × $348/an)
SOM  : ~$270K  → Low
```
Target réaliste : 100 cabinets × $29/mois = **$2,900/mois**

#### Verdict
| Critère | Score |
|---------|-------|
| Pain réel | ✅ Fort (quotidien, bloquant) |
| Marché | ⚠️ Niche (plafond $270K SOM) |
| Fit 5-10h/week | ⚠️ Acquisition lente (Sales) |
| Fit bootstrap 1000€ | ✅ Outil simple à builder |
| **Global** | **⚠️ Viable mais plafonné** |

---

### ✍️ Voice Guard Freelance

**Concept :** Outil qui permet aux freelancers multi-clients de créer un profil de voix par client, puis de checker leur texte avant envoi ("ce texte sonne-t-il comme le client X ou le client Y ?").

**Angle différenciant :** Jasper/Blaze = génération dans une voix. Voice Guard = *vérification* d'une voix existante. Aucun concurrent direct.

#### Concurrence (étape 3)
| Acteur | Prix | Angle | Différence |
|--------|------|-------|------------|
| Jasper AI | $39–59/mois | Génération brand voice | Génère, ne vérifie pas |
| Blaze AI | $39–85/mois | Multi-brand profiles | Full suite, pas checker |
| HubSpot Brand Voice | Inclus HubSpot | Entreprises | Pas freelancers solo |

- **Gap confirmé** : aucun checker standalone pour freelancers multi-clients

#### Trouvabilité clients
- `r/AIWritingHub`, `r/freelanceWriters`, `r/copywriting`, `r/UGCcreators`
- Twitter : `#freelancewriter` `#copywriter` `#UGCcreator`
- Estimation : **5–10 min** pour trouver un premier prospect

#### Distribution
- **Marketing Company** — B2C, self-serve, $19/mois, onboarding automatisé

#### Sizing financier (étape 4)
```
TAM  : ~$228M  (1M freelancers contenu × $228/an)
SAM  : ~$138M  (605K multi-clients × $228/an)
SOM  : ~$13.8M → Venture (théorique)
```

**Target réaliste micro-SaaS solo :**
| Horizon | Clients | MRR | ARR |
|---------|---------|-----|-----|
| 6 mois | 100 | $1,900 | — |
| 12 mois | 300 | $5,700 | $68K |
| 24 mois | 800 | $15,200 | **$182K** |

#### Verdict
| Critère | Score |
|---------|-------|
| Pain réel | ✅ Fort (chaque brief, chaque client) |
| Marché | ✅ Large + en croissance (UGC +93% en 2025) |
| Fit 5-10h/week | ✅ Marketing self-serve |
| Fit bootstrap 1000€ | ✅ Wrapper LLM, infra légère |
| **Global** | ✅ **Recommandé** |

---

## Recommandation

**→ Voice Guard Freelance** est le choix prioritaire.

- Marché 10× plus grand
- Distribution 100% compatible avec 5-10h/week
- Tech buildable solo (LLM API + interface légère)
- Audience ultra-accessible en ligne
- Aucun concurrent direct sur l'angle "checker"

Le dentaire reste une option de niche solide si Voice Guard ne passe pas le crash-test, mais la contrainte Sales est un risque réel avec le profil bootstrap.

---

## Étape 5 — À faire

Crash-test lean : 10 clients payants, solution la plus dépouillée possible (pas de MVP, pas de landing page pro).
