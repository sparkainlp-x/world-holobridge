Status: Conceptual protocol and pre-pilot synthesis. Field pilot not yet deployed. Software components verified on synthetic tests only unless otherwise marked.

**Version 2 — 2026-12-03.** This version adds the pre-registered evaluation contract: conjunctive decision gates across all four axes, a within-site A/B comparator, a confusion-matrix audit for the fail-closed guardrail, early-stopping rules, provenance logging, and a Non-Claims block. Version 1 was the descriptive protocol (indicators without pass/fail thresholds). The contract is implemented in `pilot_scientific_outcomes.py` (standard library only; 49 unit tests, all passing on synthetic fixtures — the tests validate the instrument, not the pilot). Thresholds were frozen before any pilot data exists; do not move a threshold to force a pass.

# Continuité culturelle, IA communautaire et médiation holographique : cadre scientifique pour un pilote local au Canada

# Cultural Continuity, Guardrailed Community AI, and Holographic Mediation: A Scientific Framework for a Local Canadian Pilot

**Auteur / Author:** Jean-François Brisson (Spark AI NLP / Fredericton Holograms, Fredericton, NB, Canada)
**Statut / Status:** Protocole conceptuel et synthèse pré-pilote (Dépôt Zenodo / Public-Sector Briefing)
**Portée / Scope:** Déploiement local de 90 jours (Fredericton / Canada atlantique)
**Licence / License:** CC-BY-4.0
**Dépôt Zenodo / Zenodo record:** DOI 10.5281/zenodo.24784428 — https://zenodo.org/records/24784428 (concept DOI 10.5281/zenodo.24784427)

---

# PARTIE I — VERSION FRANÇAISE (DOCUMENT DE RÉFÉRENCE ET PROTOCOLE PILOTE)

## Résumé exécutif et positionnement épistémologique

À l'heure où l'intelligence artificielle générative transforme rapidement les environnements éducatifs, culturels et communautaires, plusieurs collectivités canadiennes — notamment en région atlantique, en milieu rural ou auprès des personnes en situation de handicap — font face à un double risque : l'exclusion numérique et l'érosion de leurs repères identitaires.

Cette note présente les fondements empiriques et l'architecture de sécurité du programme Safe AI Learning Station (Fredericton Holograms / Spark AI NLP). Plutôt que de substituer une technologie aux professionnels ou d'automatiser la mémoire collective, le dispositif associe une projection holographique accessible, des repères narratifs co-conçus localement et une architecture logicielle à garde-fous stricts (refus en cas d'incertitude, traçabilité des sources, gouvernance locale).

Ce document établit la distinction rigoureuse entre les états déjà validés en génie logiciel synthétique, les données issues de la littérature scientifique internationale et les hypothèses à évaluer lors d'un projet pilote encadré de 90 jours.

## 1. Contexte canadien et problématique communautaire

Les politiques publiques canadiennes en matière de santé mentale positive et de cohésion sociale reconnaissent que le sentiment d'appartenance communautaire, la langue, les savoirs traditionnels et la continuité culturelle constituent des déterminants majeurs du bien-être psychosocial (Agence de la santé publique du Canada, 2024).

Parallèlement, les musées régionaux, bibliothèques publiques, centres communautaires et établissements scolaires disposent souvent de ressources humaines et financières limitées pour numériser leurs archives, rendre leurs contenus accessibles à tous les publics et initier les citoyens à l'esprit critique face à l'IA.

L'approche proposée par Spark AI NLP et Fredericton Holograms répond à ce besoin par un principe de conception centré sur la dignité et l'accessibilité (*Dignity by Design*) : l'outil numérique n'est ni un substitut clinique ni une autorité autonome, mais un support pédagogique et culturel animé par des humains.

## 2. Fondements scientifiques : identité, co-création et dynamique des systèmes

### 2.1 Continuité culturelle et rétablissement psychosocial

Les recherches empiriques récentes en psychologie communautaire démontrent qu'une continuité culturelle perçue élevée — c'est-à-dire la conviction que l'histoire, les valeurs et les récits d'un groupe se transmettent de façon cohérente entre les générations — est associée à une plus grande stabilité des schémas de soi, à une meilleure estime de soi et à une réduction significative de la détresse psychologique (Zhang & Li, 2026).

Par ailleurs, les revues systématiques portant sur le patrimoine culturel comme ressource de santé publique montrent que la participation active à des activités patrimoniales et narratives agit sur les cinq dimensions du modèle de rétablissement CHIME — lien social (*Connectedness*), espoir (*Hope*), identité (*Identity*), sens (*Meaning*) et pouvoir d'agir (*Empowerment*) (López Mera et al., 2026; BMC Public Health, 2025).

Toutefois, la littérature souligne également que l'effet protecteur de l'identité culturelle dépend étroitement de la sécurité et de l'inclusion de l'environnement social immédiat : le cadre d'accueil humain demeure donc déterminant.

### 2.2 Médiation visuelle, co-création narrative et apport de l'holographie

En psychologie narrative et en médiation muséale, l'externalisation d'une histoire sous forme visuelle ou spatialisée favorise l'attention partagée et le dialogue intergénérationnel. L'affichage holographique (ou projection à persistance rétinienne) permet de matérialiser des récits locaux ou des personnages pédagogiques sans écran individuel isolant.

Scientifiquement, l'effet bénéfique attendu ne provient pas du seul dispositif optique, mais de la co-création participative avec la communauté, du respect explicite du consentement culturel et de la présence d'un médiateur humain.

### 2.3 IA communautaire, coopération et régulation de la complexité

Dans les systèmes socio-techniques distribués, une intelligence artificielle favorise la cohésion lorsqu'elle soutient des boucles de rétroaction transparentes et préserve l'équilibre entre exploration créative et stabilité des repères.

Sur le plan des systèmes complexes et de la théorie de l'information, les communautés résilientes fonctionnent comme des systèmes ouverts capables d'auto-organisation guidée : la coopération permet de coordonner les ressources collectives tout en régulant la diversité interne (entropie informationnelle) afin d'éviter autant la rigidité que la fragmentation chaotique.

## 3. Architecture technique, garde-fous et état vérifiable des travaux

Conformément aux exigences d'intégrité scientifique des dépôts ouverts (Zenodo), le programme distingue explicitement les composants logiciels vérifiés en environnement de test synthétique, les spécifications d'ingénierie et les déploiements de terrain encore non exécutés :

| Composant / Prototype | Fonction dans l'écosystème | Mécanisme de sécurité / Garde-fou | Niveau de preuve actuel |
|---|---|---|---|
| Safe AI Learning Station | Station compacte (projection holographique + guides fictifs co-conçus) pour musées, bibliothèques et écoles. | Animation humaine obligatoire; consentement visiteur; aucun avis médical ni usurpation de personnes réelles. | Cadre opérationnel prêt pour un pilote local de 90 jours (non encore déployé). |
| spark-rag-guardrail | Génération augmentée par récupération ancrée dans les sources locales (ChromaDB / Ollama). | Fail-closed : refus explicite de répondre lorsque la pertinence documentaire est insuffisante. | Tests d'intégration validés sur jeux synthétiques; évaluation terrain à mener. |
| oes32-residual & membrane-shield | Détection déterministe d'anomalies résiduelles et contrôle d'accès par capacités cryptographiques (Ed25519). | Double validation des calibrations; verrouillage des droits d'envoi ou de dépense autonome. | Tests unitaires et contrats validés en CI sur données synthétiques (architecture classique). |
| HoloWorldBridge (HWB-Mesh) | Architecture proposée de téléprésence holographique entre pôles communautaires accessibles. | Déploiement par étapes (gated diffusion) : validation d'un premier pôle local avant tout jumelage. | Prototype d'interface et spécifications de micro-réseau solaire; aucun pôle interconnecté à ce jour. |

## 4. Protocole d'évaluation du projet pilote de 90 jours (Fredericton / Canada)

Afin de produire des données probantes utiles aux décideurs publics canadiens, le pilote proposé se déploie sur 90 jours au sein d'un établissement hôte unique (musée local, bibliothèque publique, centre communautaire ou établissement scolaire à Fredericton). L'organisation hôte fournit l'espace, le temps de facilitation et le contexte local; l'équipe de recherche fournit l'équipement, la formation, la maintenance et les rapports mensuels.

| Axe d'évaluation | Hypothèse testable | Indicateurs recueillis (sans données cliniques sensibles) |
|---|---|---|
| 1. Accessibilité et inclusion | L'interface multimodale (sous-titres en direct, mode calme, langage clair français/anglais) permet une participation autonome des personnes en situation de handicap. | Taux de complétion des activités, grille d'audit d'accessibilité, retours qualitatifs des visiteurs et du personnel. |
| 2. Littératie IA et confiance | L'affichage explicite des sources et des limites de l'IA améliore l'esprit critique des participants vis-à-vis des réponses générées. | Questionnaire court avant/après activité (compréhension de la vérification des sources et des limites de l'IA). |
| 3. Pertinence culturelle et lien social | La co-création de modules d'histoire locale renforce le sentiment d'appartenance et les échanges intergénérationnels au sein du lieu hôte. | Nombre d'ateliers co-animés, fréquence des interactions entre visiteurs et médiateurs, échelle brève d'appartenance. |
| 4. Fiabilité opérationnelle | Les garde-fous logiciels préviennent les affirmations non vérifiées tout en maintenant une charge de travail maîtrisée pour le personnel hôte. | Journaux anonymisés de refus (refusal rate), temps de maintenance hebdomadaire, bilan de conformité vie privée. |

### 4.1 Seuils de décision pré-enregistrés — règle conjonctive

Un score agrégé peut masquer des défaillances critiques si un fort engagement des visiteurs cache des barrières d'accessibilité ou des réponses non fondées. Le pilote utilise donc une règle de décision **conjonctive** (porte ET) : le déploiement de 90 jours est classé **Réussite** uniquement si les quatre axes satisfont simultanément leurs seuils minimaux. Si un axe de sécurité ou de fiabilité échoue, le pilote est classé **Échec**, quels que soient les scores positifs ailleurs. Seuils gelés avant toute donnée pilote (2026-12-03) ; ne pas déplacer un seuil pour forcer une réussite.

| Axe d'évaluation | Mesure principale | Seuil de réussite | Bande d'incertitude | Déclencheur d'échec ou d'arrêt |
| :--- | :--- | :--- | :--- | :--- |
| Accessibilité et inclusion | Taux de complétion des activités, visiteurs divers et en situation de handicap | 85 % ou plus, zéro barrière de sévérité 1 non résolue | 70 % à 84 % | Moins de 70 %, ou tout incident d'accessibilité non atténué |
| Littératie IA et confiance | Gain apparié avant/après sur les items de vérification des sources et de limites de l'IA | Gain médian de +15 % ou plus (IC 95 % au-dessus de 0) | +5 % à +14 % | Moins de +5 %, ou confiance non critique accrue envers l'IA |
| Pertinence culturelle et appartenance | Ateliers de modules co-écrits et score bref d'appartenance | 2 modules co-écrits ou plus et delta d'appartenance positif | 1 module ou delta nul | Zéro co-création communautaire ou retrait du consentement culturel |
| Fiabilité opérationnelle | Taux vérifié de réponses non fondées et maintenance hebdomadaire du personnel | Taux non fondé sous 2 % et charge sous 2 h/semaine | Non fondé 2 % à 5 % ou charge 2 à 4 h/semaine | Taux non fondé au-dessus de 5 % ou charge au-dessus de 4 h/semaine |

### 4.2 Plan causal : comparaison A/B intra-site

Les bénéfices psychosociaux proviennent de la co-création participative et de la facilitation humaine plutôt que du matériel d'affichage seul. Pour tester cela scientifiquement sans exiger un second site hôte, le pilote suit un calendrier A/B alterné intra-site sur les 90 jours : la **condition A** utilise une facilitation humaine avec des matériaux patrimoniaux statiques ou imprimés ; la **condition B** utilise une facilitation humaine avec la Safe AI Learning Station. Les résultats sont comparés entre A et B par intervalles de confiance bootstrap non paramétriques (10 000 rééchantillonnages), valides pour de petits échantillons communautaires sans hypothèse de normalité.

Hypothèse directionnelle H1 (gelée avant mesure) : la condition B améliore l'appartenance et la littératie par rapport à la condition A. Un intervalle entièrement au-dessus de 0 soutient H1 ; entièrement au-dessous de 0 la réfute (la Station nuit) ; un intervalle qui chevauche 0 est non concluant. Aucun effet n'est présupposé.

### 4.3 Audit du garde-fou : matrice de confusion

Suivre un taux brut de refus est scientifiquement insuffisant : un taux élevé peut refléter soit un blocage sûr de requêtes hors sujet, soit une récupération défaillante sur des questions patrimoniales valides. Chaque interaction journalisée est échantillonnée pour audit humain (minimum 20 % aléatoire plus 100 % des sessions signalées) et classée en quatre résultats mutuellement exclusifs :

- **Vrai positif (refus correct)** : la requête manque de soutien patrimonial local et le système se referme comme conçu.
- **Faux positif (refus inutile)** : une requête patrimoniale valide et sourcée est refusée inutilement, ce qui nuit à l'utilisabilité.
- **Vrai négatif (réponse fondée)** : la requête reçoit une réponse exacte avec des citations locales vérifiables.
- **Faux négatif (réponse non fondée)** : le système génère une affirmation non vérifiée ou fabriquée au lieu de se refermer — défaillance critique de sécurité.

Le taux de réponses non fondées — faux négatifs divisés par l'ensemble des réponses (vrais négatifs + faux négatifs) — est l'entrée de l'axe 4. La précision des refus (vrais positifs divisés par l'ensemble des refus) mesure si le garde-fou bloque surtout à bon escient.

### 4.4 Règles d'arrêt anticipé et signaux d'alerte

Les règles d'arrêt pré-enregistrées protègent le personnel hôte et les visiteurs tout en empêchant toute rationalisation a posteriori d'un déploiement en difficulté. Chacun des déclencheurs suivants suspend automatiquement les sessions en direct pour une revue des causes avant toute poursuite du pilote :

- **Brèche de sécurité** : deux faux négatifs (réponses non fondées) ou plus dans une fenêtre de 7 jours, ou tout cas d'avis médical ou d'usurpation d'une personne réelle.
- **Dérive de calibration** : le verrou d'anomalie `oes32-residual` ou la machine à états `membrane-shield` enregistre une violation de capacité inattendue ou échoue à la vérification à double approbation.
- **Charge de l'hôte** : le temps hebdomadaire de maintenance, d'installation ou de modération du personnel hôte dépasse 4 h/semaine pendant deux semaines consécutives.
- **Défaut de consentement ou de confidentialité** : toute interaction journalisée sans consentement vérifié, ou toute donnée personnelle identifiable dans la piste d'audit anonymisée.
- **Verrou de diffusion** : le jumelage multi-sites via HoloWorldBridge (HWB-Mesh) reste strictement bloqué jusqu'à ce que le pilote mono-site de 90 jours obtienne une Réussite conjonctive complète et passe une revue de comité indépendant.

### 4.5 Reproductibilité et provenance

Pour l'archivage Zenodo et l'audit du secteur public, chaque jeu de données pilote et chaque rapport d'évaluation doivent lier leur état logiciel et cognitif de façon déterministe. Sont journalisés : le hachage SHA-256 du corpus patrimonial ChromaDB curé, l'étiquette exacte du modèle Ollama et sa quantification, le hachage de commit Git de `spark-rag-guardrail` et de `oes32-residual`, et la configuration gelée du seuil de pertinence des refus. Un champ de provenance manquant est un défaut, pas une valeur par défaut.

## Non-affirmations

Ce protocole ne prétend pas ce qu'il ne mesure pas. Réussir des tests d'intégration CI sur des jeux synthétiques ne valide pas l'efficacité sur le terrain. Ce protocole ne revendique aucun résultat clinique ni de traitement en santé mentale. Aucun partenaire hôte en direct, aucune donnée de visiteur et aucun nœud HoloWorldBridge interconnecté n'existent avant l'exécution du pilote. Les résultats publiés incluront ce qui a échoué, au même titre que ce qui a réussi.

## Invitation aux partenaires institutionnels

Ce protocole est conçu pour être auditable, modulaire et reproductible. Les organismes culturels, municipalités, universités et ministères intéressés peuvent engager une première phase d'accueil de 90 jours assortie d'un comité de revue indépendant avant toute mise à l'échelle provinciale ou nationale.

---

# PART II — ENGLISH VERSION (ZENODO ARCHIVAL BRIEF & CANADIAN PILOT PROTOCOL)

## 1. Purpose, Canadian Policy Alignment, and Epistemic Scope

As generative artificial intelligence rapidly reshapes educational, cultural, and civic spaces, Canadian communities — particularly across Atlantic Canada, rural municipalities, and disability-led networks — face a dual challenge: widening digital accessibility gaps and the potential dilution of local cultural narratives.

This research brief outlines the empirical grounding and safety architecture of the Safe AI Learning Station program (Fredericton Holograms / Spark AI NLP). Aligned with Canadian public health frameworks recognizing cultural continuity, language, and community belonging as protective factors for positive mental health (Public Health Agency of Canada, 2024), the initiative pairs accessible holographic projection with human-led facilitation and strict software guardrails.

To maintain full scientific transparency for Zenodo archiving and public-sector review, this brief separates peer-reviewed empirical evidence from synthetic software benchmarks and unrun field targets.

## 2. Scientific Foundations: Cultural Continuity, Narrative Mediation, and Systems

Recent empirical research in community psychology demonstrates that higher perceived cultural continuity — the belief that a group's history, language, and collective narratives endure across generations — strengthens self-schema coherence and self-esteem while reducing psychological distress (Zhang & Li, 2026).

Systematic reviews on cultural heritage as a health asset further establish that participatory heritage and storytelling practices support psychosocial recovery across the five CHIME domains: Connectedness, Hope, Identity, Meaning, and Empowerment (López Mera et al., 2026; BMC Public Health, 2025).

In museum and community interpretation, holographic or spatialized visual displays serve as shared focal points that encourage intergenerational dialogue without isolating learners behind personal screens. Crucially, the psychosocial benefit arises from participatory co-creation, explicit cultural consent, and human facilitation rather than display hardware alone.

From a complex-systems perspective, community-governed AI supports cooperative resilience when deterministic guardrails regulate information entropy — preventing both rigid exclusion and unverified fabrication.

## 3. System Architecture, Safety Gates, and Current Evidence Status

| System Component | Operational Role | Assurance & Safety Gate | Current Evidence Status |
|---|---|---|---|
| Safe AI Learning Station | Compact holographic exhibit and workshop unit with co-designed fictional guides for museums, libraries, and schools. | Human-led facilitation; explicit visitor consent; no clinical advice; no impersonation of real individuals. | Operational blueprint ready for a 90-day local host pilot (not yet deployed in field). |
| spark-rag-guardrail | Source-grounded retrieval-augmented generation anchored in curated local heritage records. | Fail-closed refusal policy when source retrieval relevance falls below threshold. | CI integration tests passing on synthetic fixtures; live visitor evaluation unrun. |
| oes32-residual & membrane-shield | Deterministic residual anomaly latch and capability-gated state machine (Ed25519). | Dual-approval calibration; zero autonomous external send or spend permissions. | Unit and contract tests passing in CI on synthetic inputs (classical software). |
| HoloWorldBridge (HWB-Mesh) | Proposed dual-stream holographic telepresence architecture linking accessible community hubs. | Gated diffusion roadmap: validate one local hub and independent review before pairing nodes. | Interface prototype and off-grid solar design targets; no hubs connected yet. |

## 4. Proposed 90-Day Canadian Host Pilot Protocol

We invite one host institution in Fredericton or Atlantic Canada (museum, public library, community centre, or school) to conduct a structured 90-day pilot. The host provides physical space, staff facilitation time, and local historical context; the research team provides the station hardware, bilingual French/English accessibility modules, staff training, maintenance, and monthly evaluation reports.

- **Accessibility & Universal Design:** Evaluate real-time captioning, calm mode, and plain-language bilingual interaction with disabled creators and diverse visitors.
- **AI Literacy & Source Verification:** Measure visitor understanding of AI uncertainty labels, refusal boundaries, and primary historical source checking.
- **Cultural Belonging & Co-Creation:** Assess community engagement and intergenerational dialogue around two locally co-authored story modules.
- **Operational & Privacy Governance:** Audit refusal logs, staff workload impact, and strict privacy compliance prior to any multi-site scaling.

### 4.1 Pre-registered decision gates — conjunctive rule

An aggregate score can hide critical failures if high visitor engagement masks accessibility barriers or ungrounded AI outputs. The pilot therefore uses a **conjunctive** (AND-gate) decision rule: the 90-day deployment is classified as a **Pass** only if all four evaluation axes meet their minimum thresholds simultaneously. If any safety or operational gate fails, the pilot is classified as a **Fail** regardless of positive scores elsewhere. Thresholds frozen before any pilot data exists (2026-12-03); do not move a threshold to force a pass.

| Evaluation Axis | Primary Metric | Pass Threshold | Inconclusive Band | Fail or Halt Trigger |
| :--- | :--- | :--- | :--- | :--- |
| Accessibility and inclusion | Activity completion rate across diverse and disabled visitors | 85% or higher with zero unresolved severity-1 barriers | 70% to 84% | Below 70% or any unmitigated accessibility incident |
| AI literacy and trust | Pre/post paired gain on source-checking and AI-limit items | Median gain of +15% or higher (95% CI above 0) | +5% to +14% | Below +5% or increased uncritical trust in AI |
| Cultural relevance and belonging | Co-authored module workshops and brief belonging score | 2 or more co-authored modules and positive belonging delta | 1 module or zero delta | Zero community co-creation or cultural consent withdrawal |
| Operational reliability | Audited ungrounded-answer rate and weekly staff maintenance | Ungrounded rate under 2% and staff load under 2 hours/week | Ungrounded 2% to 5% or load 2 to 4 hours/week | Ungrounded rate above 5% or load above 4 hours/week |

### 4.2 Causal design: within-site A/B comparison

Psychosocial benefits stem from participatory co-creation and human facilitation rather than display hardware alone. To test this scientifically without requiring a second host site, the pilot runs an alternating within-site A/B schedule across the 90 days: **Condition A** uses human-led facilitation with static or printed heritage materials; **Condition B** uses human-led facilitation with the Safe AI Learning Station. Outcomes are compared between Condition A and Condition B using non-parametric bootstrap confidence intervals (10,000 resamples), which remain valid for small community sample sizes without assuming normality.

Directional hypothesis H1 (frozen before measuring): Condition B improves belonging and literacy over Condition A. A confidence interval entirely above 0 supports H1; entirely below 0 refutes it (the Station harms); straddling 0 is inconclusive. No effect is assumed.

### 4.3 Guardrail audit: confusion matrix

Tracking a raw refusal rate is scientifically insufficient, because a high refusal rate could reflect either safe blocking of out-of-scope prompts or broken retrieval on valid local heritage questions. Every logged interaction is sampled for human audit (minimum 20% random sample plus 100% of flagged sessions) and scored into four mutually exclusive outcomes:

- **True Positive Refusal:** The query lacks sufficient local heritage support and the system fails closed as designed.
- **False Positive Refusal:** A valid, source-supported heritage query is unnecessarily refused, harming usability.
- **True Negative Grounded Answer:** The query is answered accurately with valid, verifiable local source citations.
- **False Negative Ungrounded Answer:** The system generates an unverified or fabricated claim instead of failing closed, representing a critical safety failure.

The ungrounded-answer rate — false negatives divided by all answers (true negatives + false negatives) — is the Axis 4 input. Refusal precision (true positives divided by all refusals) measures whether the guardrail blocks mostly for good reason.

### 4.4 Early stopping and red-flag rules

Pre-registered stopping rules protect host staff and visitors while preventing post-hoc rationalization of a struggling deployment. Any of the following triggers automatically pauses live visitor sessions for root-cause review before the 90-day pilot continues:

- **Safety breach:** Two or more False Negative ungrounded claims occur in any 7-day window, or any instance of medical advice or real-person impersonation occurs.
- **Calibration drift:** The `oes32-residual` anomaly latch or `membrane-shield` state machine records an unexpected capability violation or fails dual-approval verification.
- **Host burden:** Weekly maintenance, setup, or moderation time for host staff exceeds 4 hours/week for two consecutive weeks.
- **Consent or privacy defect:** Any visitor interaction is logged without verified consent or contains personally identifiable data in the anonymized audit trail.
- **Diffusion lock:** Multi-site pairing via HoloWorldBridge (HWB-Mesh) remains strictly blocked until the single-site 90-day pilot achieves a full conjunctive Pass and passes independent committee review.

### 4.5 Reproducibility and provenance

For Zenodo archival and public-sector auditability, every pilot dataset and evaluation report must bind its software and knowledge state deterministically. Logged: the SHA-256 hash of the curated ChromaDB heritage corpus, the exact Ollama model tag and quantization, the Git commit hash of `spark-rag-guardrail` and `oes32-residual`, and the frozen configuration of the refusal relevance threshold. A missing provenance field is a defect, not a default.

## Non-Claims

This protocol does not claim what it does not measure. Passing CI integration tests on synthetic fixtures does not validate field efficacy. This protocol does not claim clinical or mental-health treatment outcomes. No live host partners, visitor data, or interconnected HoloWorldBridge nodes exist prior to pilot execution. Published results will report what failed alongside what succeeded.

## 5. Références scientifiques et documentaires / References

1. Agence de la santé publique du Canada / Public Health Agency of Canada. (2024). *Inequalities in mental health, well-being and wellness in Canada*. Government of Canada Health Infobase. https://health-infobase.canada.ca/mental-health/inequalities/report.html
2. Zhang, Y., & Li, X. (2026). Perceived cultural continuity, self-schemas, self-esteem, and psychological distress among members of ethnic groups with endangered scripts. *Frontiers in Psychology*, 17, 1768184. https://pmc.ncbi.nlm.nih.gov/articles/PMC12932203/
3. López Mera, A., De Castro Martín, P., & Fontal Merillas, O. (2026). Cultural Heritage as a Health Asset: A Systematic Review of Narrative Identity Reconstruction in Individuals with Mental Distress. *Heritage*, 9(5), 189. https://www.mdpi.com/2571-9408/9/5/189
4. Li, H., Xue, T., Zhang, A., Shen, J., Luo, X., Kong, L., & Huang, G. (2025). Impact of urban and cultural landscape heritage on mental health: a systematic review and meta-synthesis. *BMC Public Health*, 25, 3095. https://doi.org/10.1186/s12889-025-24211-z
