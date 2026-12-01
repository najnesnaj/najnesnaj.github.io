# Slide 1: Titelpagina
**Pakkende titel:** "Veilig Agentic AI in Ons DevOps- en GitOps-Platform"

# Slide 2: De Belofte vs. Het Gevaar
# Slide 3: Het Architectuurprincipe: Scheiding van Creatie & Executie
# Slide 4: Visueel Overzicht (De Brug naar Productie)
# Slide 5: Laag 1 & 2: Infrastructuur & Configuratie (Terraform & Ansible)
# Slide 6: Laag 3: Applicatie-orkestratie (ArgoCD zonder AI)
# Slide 7: Laag 4: Het Platform Zelf Beheren (Forgejo as Code)
# Slide 8: De Veiligheidsgordels (Human-in-the-Loop & Policy-as-Code)
# Slide 9: Vergelijkingstabel
# Slide 10: Conclusie & Volgende Stappen
**Waarom dit model audit-proof en veilig is, plus Proof of Concept**

### Conclusie: Waarom Dit Werkt
1. **Scherpe scheiding:** AI is autoren, traditionele tools zijn executors
2. **Audit-proof:** Elke verandering doorlopen Git + PR + CI - volledige traceerbaarheid
3. **Risk beheersing:** AI nooit in productie = geen onvoorspelbaar gedrag
4. **Innovatie behouden:** Teams profiteren van AI-snelheid zonder productie-risk
5. **Compliance gereed:** Voldoet aan security-, audit- en compliance-eisen

### Concreet Voort voor PoC
**Proof of Concept: "AI-Generated GitOps Pipeline"**

1. **Scope:** Kiezen één niet-kritische dienst of applicatie
2. **Stap 1:** Team leert prompts schrijven voor Terraform/ArgoCD manifesten
3. **Stap 2:** Automatiseer PR-creatie via Forgejo webhooks op AI-output
4. **Stap 3:** Installeer CI-gates (tfsec, checkov, ansible-lint)
5. **Stap 4:** Menselijke review-workflow definiëren (min 2 approvers)
6. **Stap 5:** Uitrollen naar staging-omgeving via traditionele pipelines
7. **Stap 6:** Meten: tijd tot market, kwaliteitsmetrieken, aantal bugs/rollback
8. **Stap 7:** Presentatie van resultaten aan management en beslissing over verdere uitrol

### Directe volgende stappen (komende 4 weken)
- [ ] Workshop: Prompt-writing voor IaC met Team
- [ ] CI-pipeline uitbreiden met security-gates
- [ ] Eén project team test het model op zijn dienst
- [ ] Review sessie met security-team
- [ ] Decision point: Uitbreiden of terugschakelen

### Visuele suggestie
- Samenvattend diagram: "AI → PR → Review → CI → Git → Traditionele Tools → Productie"
- Checklist "Ready for PoC?" met haalbare stappen
- Contactgegevens voor vragen en afspraken
**Lokale AI-Sandbox vs. Productieomgeving (toegang, determinisme, auditability, rollbacks)**

| Criterium | Lokale AI-Sandbox | Productieomgeving |
|-----------|-------------------|-------------------|
| **AI-toegang** | Volledige toegang, autonome uitvoering | Geen AI toegang, 100% beperkt |
| **Determinisme** | Non-deterministisch (hallucinaties mogelijk) | 100% deterministisch (zelfde input = same output) |
| **Auditability** | Moeilijk te achterhalen wat AI precies deed | Volledig traceerbaar via Git history |
| **Blast radius** | Beperkt tot sandbox-omgeving | Kan alles beïnvloeden - daarom AI verboden |
| **Rollback-mechanisme** | Proberen & falen, kan sandbox verwarden | Git-based rollback, onmiddellijk en veilig |
| **Compliance** | Optioneel, na-after | Verplicht, geauditeerd, regelmatig |
| **CI/CD pipelines** | Optioneel, experimenteel | Standaard, vereist, getest |
| **Human-in-the-loop** | Optioneel, traag | **Vereist** bij elke deploy |
| **Resource types** | Kan fictieve/malformed resources genereren | Alleen goedgekeurde, geteste resources |
| **Netwerktoegang** | Kan proberen externe diensten benaderen | Geen onbeperkt netwerkverkeer toegestaan |

### Belangrijkste inzichten
- **Same tooling, different context:** De gegenereerde code (Terraform, ArgoCD, Forgejo) is identiek - het is de uitvoering die verschilt
- **Determinism is key:** Productie vereist voorspellbaarheid boven snelheid
- **Audit trail:** Git is de enige waarheid - zowel in sandbox als productie
- **Zero trust:** AI mag nooit direct communiceren met productie-resources

### Visuele suggestie
- Tabel met gescheiden kleuren of streepjes voor elk criterium
- Belicht de "✓" en "✗" voor direct vergelijk
- Onder de tabel: "Hetzelfde IaC-output, andere uitvoercontext"
**Wat gebeurt er tussen AI-generatie en productie? (Pull Requests, policy checks, verplichte goedkeuring)**

### De "Veiligheidsgordels" Laag voor Laag

| Laag | Tool/Proces | Doel |
|------|-------------|------|
| **1️⃣ Pull Request** | Forgejo/GitHub PR | Menselijke review vereist voordat iets merged wordt |
| **2️⃣ Code Review** | Senior engineer | Bevestigen van kwaliteit, business rules |
| **3️⃣ CI Security Gates** | tfsec, checkov, OPA/Conftest | Automatische vulnerability detection |
| **4️⃣ Dependency Scan** | Snyk, Trivy | Third-party componenten scannen |
| **5️⃣ Approval Workflow** | Minimum 2 goedkeuringen | Geen merge zonder tweede paar ogen |
| **6️⃣ Audit Trail** | Git commit history | Altijd wát er is gedaan, door wie, en waarom |

### Policy-as-Code voorbeelden
- **OPA Conftest:** "Geen resources met `*` permissions in Kubernetes"
- **tfsec:** "Geen harde credentials in Terraform code"
- **Checkov:** "Alle resources moeten labels hebben voor kostenverantwoording"
- **Ansible-lint:** "Vermijd onveilige patronen in playbooks"

### Zichtbaarheid & Verantwortung
- Elke AI-gegenereerde regel is traceerbaar naar de PR
- Rollbacks gaan via dezelfde Git-werkflow
- **Geen "black box":** Het is altijd duidelijk wat er deployed is en waar het vandaan komt

### Visuele suggestie
- Vlakken-diagram met 6 duidelijke laagen/levels
- Elk niveau heeft een symbool (bril voor review, slot voor security, etc.)
- Achtergrond: Grijze "AI-zone" die stopt bij de eerste laag
**Hoe Forgejo zelf zonder AI in productie wordt beheerd (via Terraform Provider, Ansible en declaratieve repo-configuraties)**

### Het probleem
"We hebben Forgejo nodig om onze projecten te beheren... maar hoe configureren we Forgejo zelf?"

### Oplossing: Forgejo as Code
**Mogelijkheden om Forgejo te configureren zonder handmatige UI:**
1. **Forgejo Terraform Provider:**
   - Resources: repositories, users, teams, webhooks, integraties
   - IaC-ready configuratie in dezelfde repo waar je infrastructuur staat
   - Voorbeeld: `terraform { required_providers { forgejo = {...} } }`

2. **Ansible playbooks:**
   - Configureer Forgejo API via `community.forgejo` collection
   - Automatiseer gebruikers, rechten, repository creation
   - Draai aan begin van de pipeline, niet in productie

3. **Config-as-Code (app.ini / API-scripts):**
   - `app.ini` bestand versiebeheer in Git
   - API-scripts voor batch-operaties
   - Complete zichtbaarheid van wat er gewijzigd is

### Productie-werkflow
1. AI schrijft Terraform/Ansible code voor Forgejo-configuratie
2. Code gecommit naar Git-repository (samen met andere IaC)
3. Review en CI-gates (eveneens dezelfde pipelines)
4. Traditionele tools (Terraform/Ansible) draaien in CI/CD
5. **Resultaat:** Forgejo staat altijd in de staat die Git zegt - 100% deterministisch

### Visuele suggestie
- Icoon van Forgejo-interface met "code" pijl erdoorheen
- Terraform/Ansible symbolen die naar Forgejo wijzen
- Vermeld: "Forgejo-configuratie wordt behandeld als elke andere resource"
**AI genereert ApplicationSets en App-of-Apps YAML. Productie-ArgoCD trekt dit puur via GitOps binnen.**

### AI-generatie voor ArgoCD
- **ApplicationSets:** AI genereert complexe setups voor multiple applicaties
- **App-of-Apps patroon:** AI creëert hierarchische structuur voor bedrijfsapplicaties
- **YAML manifesten:** Complete ArgoCD App-resources, inclusivé configuraties

### Productie-werkflow (100% GitOps, geen AI)
1. AI genereert ArgoCD-configuratie YAML → commit naar Git-repository
2. **Menselijke review:** Bevestigen dat de App-structuur correct is
3. **CI/CD gates:**
   - Validatie van Kubernetes manifesten
   - Bevestigen van juiste namenruimtes en resources
   - Checken op afhankelijkheden tussen applicaties
4. **ArgoCD in productie:** Werkt puur vanuit Git-state
   - `argocd app sync` draait automatisch
   - Geen AI-agent nodig of aanwezig
   - Alleen Git-veranderingen triggeren deployments

### Belangrijk verschil
- **Sandbox:** AI beheert ArgoCD runtime dynamisch
- **Productie:** ArgoCD is zelfstandig, declaratief, en volledig AI-vrij

### Visuele suggestie
- Diagram: AI → Git (ArgoCD YAML) → ArgoCD controller → Kubernetes
- Vermeld: "ArgoCD beheert zichzelf via Git, geen AI nodig in productie"
**Hoe de AI HCL- en YAML-code schrijft, en hoe standaard pipelines dit veilig uitrollen**

### AI-schrijfproces
- **Terraform (HCL):** AI genereert resource definitions, modules, variable sets
- **Ansible:** AI schrijft playbooks, roles, task definitions in YAML
- **Voorbeelden:**
  - AI genereert `main.tf` met correcte resource types en versies
  - AI genereert Ansible playbooks met idempotente taken
  - AI kan helpen bij het oplossen van schema conflicts

### Uitrollingspipeline (Zonder AI in productie)
1. AI schrijft Terraform/Ansible code → commit naar repo
2. Pull Request automatisch geopend in Forgejo
3. **Code review** door senior engineer
4. **CI gates activeren:**
   - `tfsec` / `Checkov` voor Terraform security
   - `ansible-lint` voor playbook kwaliteit
   - Beveiligingsscan van dependencies
5. Bij goedkeuring: Traditionele Terraform/Ansible pipelines draaien
6. **Productie:** `terraform apply` of `ansible-playbook` zonder AI tussenkomst

### Visuele suggestie
- Twee-deel scherm: Links AI gegenereerde HCL/YAML, rechts traditionele pipeline output
- Symbolen: <ai> → <pr> → <review> → <pipeline> → <prod>
**Architectuur van links (Lokale Sandbox met AI-agent) → midden (Forgejo Git + Menselijke Review & CI Gates) → rechts (Productie zonder AI)**

```
┌─────────────────────────────────────────────────────────────┐
│                    LOKALE SANDBOX                         │
│  AI-agent has full access → generates IaC & GitOps configs  │
│  Non-deterministic, experimental                            │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                    FORGEJO GIT + REVIEW                     │
│  PR creation → Human code review → CI gates (security scans)│
│  tfsec, checkov, OPA policies → Automated quality checks    │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                    PRODUCTIE ZONDER AI                      │
│  Traditional tools only: Terraform, Ansible, ArgoCD          │
│  100% deterministic, auditable, immutable                    │
│  No AI agents, no non-deterministic behavior                  │
└─────────────────────────────────────────────────────────────┘
```

### Visuele suggestie
- Drie-colommen diagram met kleurcodering (zand/oranje/klei voor sandbox, groen/blauw voor productie)
- Gebruik pijlen om de vloeiende overgang aan te duiden
- Belangrijk: Markeer dat AI alleen in de linker kolom aanwezig is
**De AI-agent fungeert uitsluitend als een "code-generator", niet als SysAdmin met root-toegang**

### Het Model
| AI-agent rol | Wat het NIET is |
|-------------|----------------|
| **Junior Engineer** | SysAdmin met permanente root-toegang |
| **Code-generator** | Directe executor van commando's |
| **PR-auteur** | Productie-deployer |
| **Ontwerper** | Gate-keeper |

### Werkingswijze
1. AI schrijft declaratieve code (IaC, GitOps)
2. Code wordt gecommit naar Forgejo repository
3. **Mensen** doen code review (security, kwaliteit, business rules)
4. **CI/CD pipelines** draaien geautomatiseerde security-scans
5. Alleen goedgekeurde, geteste code wordt via traditionele tools uitgevoerd
6. AI-agent **verlaat** de productie-omgeving na de generatiefase

### Visuele suggestie
- Diagram van een "walls of separation": AI-werkomgeving → Forgejo (met review gates) → CI/CD pipeline → Productie
- Belangrijk: AI is **buiten** de productie-omgeving na stap 1
**AI-snelheid in onze lokale lab-omgeving vs. waarom dit "no-go" is voor productie*

### De Belofte (Sandbox)
- AI-agent kan volledige infrastructuur opzetten in minuten
- Snel prototyping van nieuwe applicaties en services
- Automatisering van repetitieve taktaktes
- Directe feedbacklussen in lokale omgeving

### Het Risico (Productie)
- **Non-deterministisch gedrag:** same prompt, verschillende resultaten
- **Hallucinaties:** AI kan fictieve resources of configuraties genereren
- **Onvoorspelbare impact:** Onbedoelde gevolgen voor bestaande infrastructuur
- **Blast radius:** Autonome toegang kan ineens heel productie beïnvloeden
- **Compliance & audit:** Moeilijk navertsen wat er precies is gedaan
- Visuele suggestie: Links foto/video van een lokaal lab met AI-werkstroom, rechts een "GEVAAR" / "PRODUCTIE" warning-symbool met gate-icoon
- Onderwerp: Hoe we de innovatiekracht van Agentic AI benutten zonder de productie te riskanteren
- Doelgroep: Technisch management en engineering-team
- Sleutelbegrippen: AI-Authoring, Deterministic Execution, GitOps, IaC
- Visuele suggestie: Minimalistische titel met symbolen voor AI, Git, en beveiliging (slot-sluiting)