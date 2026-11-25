Hier is de aangevulde beleidsnota. Jouw praktijkervaring met **Mijn Bureau** (de open-source digitale werkplek van de Nederlandse overheid), **ArgoCD/Kubernetes** en **Prometheus/Grafana** vormt een ijzersterke tweede pijler. Het slaat de perfecte brug van een persoonlijk hobbyproject naar grootschalige, complexe enterprise- en overheidsinfrastructuur.

---

# Beleidsnota: De versnelling van softwareontwikkeling en IT-operaties door autonome AI-agents

**Aan:** Hoger Management

**Datum:** 25 november 2026

**Onderwerp:** Strategische visie op AI-gedreven ontwikkeling, geautomatiseerde infrastructuur (GitOps) en interface-abstractie

---

## 1. Managementsamenvatting

De manier waarop software wordt gebouwd, uitgerold en beheerd, ondergaat momenteel een fundamentele paradigmaverschuiving. Waar AI tot voor kort vooral werd ingezet als een passieve 'assistent', zien we nu de opkomst van **autonome AI-agents** die zelfstandig complete ontwikkel- en beheerworkflows uitvoeren en direct interageren met bedrijfssystemen.

Aan de hand van twee recente praktijkervaringen—enerzijds uit de open-source 3D-ontwerpwereld en anderzijds rondom complexe cloud-infrastructuur van de overheid—illustreert deze nota hoe deze technologie niet alleen de ontwikkelsnelheid verveelvoudigt, maar ook de beheersbaarheid en leercurve van moderne IT-landschappen radicaal verbetert.

---

## 2. Praktijkcasus 1: Autonome ontwikkeling en softwarebediening (Solidcraft & MCP)

In mijn vrije tijd ontwikkel ik een robot en ontwerp ik de mechanische onderdelen zelf met **Solidcraft**, een nieuw, cross-platform open-source CAD-programma dat mede is ontwikkeld door *Claude* (een AI-agent van Anthropic). Twee zaken vielen hierbij direct op:

* **Autonoom bugbeheer en CI/CD:** Wanneer gebruikers een fout melden op Discord, vangt een AI-agent dit op, verzamelt automatisch technische logs, controleert de reproduceerbaarheid en maakt een gestructureerd ticket aan op GitHub. Vervolgens schrijft de agent zelf de oplossing. Via **CI/CD** (*Continuous Integration / Continuous Deployment*—een geautomatiseerde assemblagelijn die nieuwe code direct test en veilig uitrolt naar de gebruiker) verschijnt er vrijwel dagelijks een verbeterde versie.
* **Software bedienen via natuurlijke taal (MCP):** Ik maak gebruik van **OpenCode** (een open-source code-omgeving met keuze uit diverse, ook kosteloze AI-modellen). Zowel OpenCode als Solidcraft ondersteunen het **Model Context Protocol (MCP)**—zie dit als een universele stekker (zoals USB-C) waarmee AI-modellen gestandaardiseerd met applicaties communiceren. Door beide te koppelen, kon ik via een geschreven instructie (prompt) een complex kruislager laten tekenen en exporteren voor mijn 3D-printer. **Ik bespaarde hiermee niet alleen uren tekenwerk, maar elimineerde ook de volledige leercurve van het nieuwe programma.**

---

## 3. Praktijkcasus 2: Grootschalige infrastructuur en beheer ("Mijn Bureau" & Kubernetes)

Dat deze technologie niet alleen werkt voor losse applicaties, maar ook voor zware enterprise- en overheidsomgevingen, bleek uit mijn recente ervaring met **"Mijn Bureau"** (de open-source digitale werkplek van de Nederlandse overheid).

### A. Van handmatig vallen en opstaan naar autonome deployment met ArgoCD

Het opzetten van een werkende demo-omgeving voor *Mijn Bureau* in een container-setup (waarbij softwareonderdelen geïsoleerd en verplaatsbaar worden verpakt) was een traject van vallen en opstaan. De architectuur en bijbehorende configuratie voor dergelijke moderne applicaties zijn complex.

Toen ik vervolgens **OpenCode** inschakelde, veranderde de dynamiek volledig. De omgeving maakt gebruik van **ArgoCD** in combinatie met **Kubernetes** (het platform dat al deze softwarecontainers op schaal aanstuurt).

* **Wat is ArgoCD?** *ArgoCD is een zogeheten 'GitOps'-tool: het fungeert als een geautomatiseerde regisseur die continu bewaakt of de draaiende IT-omgeving (in Kubernetes) exact overeenkomt met de gewenste configuratie zoals die in de broncode staat beschreven. Wijzigt er iets in de code, dan past ArgoCD de live omgeving automatisch aan.*

Met ondersteuning van OpenCode werd de volledige applicatie quasi autonoom geconfigureerd en via ArgoCD op Kubernetes uitgerold (gedeployed). Wat handmatig dagen aan uitzoekwerk en foutopsporing kostte, werd door de AI-agent gestructureerd en zelfstandig afgehandeld.

### B. De volgende stap: Zelfherstellende monitoring (Prometheus & Grafana)

Grootschalige Kubernetes-installaties brengen echter een nieuwe uitdaging met zich mee: hoe houd je overzicht en beheer je het geheel zodra het draait? Om inzicht te krijgen in de prestaties en gezondheid van het systeem heb ik **Prometheus** (een systeem dat continu technische meetgegevens en statistieken verzamelt) en **Grafana** (het dashboard dat deze data vertaalt naar overzichtelijke grafieken) geïnstalleerd.

Ook hier luidt de conclusie dat het inrichten, afstemmen en interpreteren van deze monitoring handmatig veel werk vraagt—en dat hier direct de volgende grote kans voor AI-automatisering ligt:

* **Geautomatiseerde configuratie:** AI-agents kunnen op basis van de architectuur zelfstandig de juiste Prometheus-meetregels en Grafana-dashboards genereren.
* **Proactief beheer:** Door een AI-agent te koppelen aan de meetgegevens van Prometheus, kan het systeem afwijkingen niet alleen signaleren, maar direct correleren met wijzigingen in ArgoCD en zelfstandig een herstelvoorstel klaarzetten.

---

## 4. Strategische vertaalslag naar onze IT-omgeving

De combinatie van beide praktijkervaringen biedt een concrete blauwdruk voor onze eigen IT-organisatie:

| Domein | Huidige uitdaging | Toekomstbeeld met AI-agents, MCP & GitOps |
| --- | --- | --- |
| **Deployment & Infrastructuur** | Uitrollen en beheren van container- en cloudomgevingen (Kubernetes) is complex en foutgevoelig. | AI-agents genereren configuraties en sturen GitOps-tools (zoals ArgoCD) aan voor snelle, foutloze deployments. |
| **Monitoring & Beheer** | Opzetten van dashboards (Prometheus/Grafana) en analyseren van storingen kost veel specialistische tijd. | Agents richten monitoring geautomatiseerd in, analyseren pieken en doen directe herstelvoorstellen. |
| **IT-Support & Bugfixing** | Veel tijd gaat verloren aan het reproduceren van fouten en doorspitten van logbestanden. | AI-agents verzorgen de triage, verrijken tickets met logs en leveren via CI/CD razendsnel geteste fixes op. |
| **Software-adoptie** | Nieuwe bedrijfssystemen vereisen dure trainingen en kennen een steile leercurve voor medewerkers. | Medewerkers bedienen complexe applicaties in natuurlijke taal via MCP, wat adoptie direct versnelt. |

---

## 5. Aanbeveling en vervolgstappen

Om deze technologieën gecontroleerd en waardevol binnen onze organisatie te landen, stel ik voor om drie gerichte vervolgstappen te zetten:

1. **Pilot AI-ondersteunde Deployment & Monitoring:** Onderzoeken hoe AI-agents (zoals OpenCode) onze beheerteams kunnen ondersteunen bij het schrijven van infrastructuur-configuraties en het automatisch opzetten van Prometheus/Grafana-monitoring.
2. **Pilot Geautomatiseerde Triage:** Testen hoe agents interne IT-incidenten automatisch kunnen voorzien van log-analyse en diagnose voordat een behandelaar ermee aan de slag gaat.
3. **Verkenning MCP-integratie:** In kaart brengen welke van onze kernapplicaties reeds ondersteuning bieden voor het Model Context Protocol (MCP) om medewerkers met natuurlijke taal te ondersteunen in hun dagelijkse werk.

Graag licht ik deze visie tijdens een volgend overleg toe aan de hand van een korte live demonstratie van deze opstellingen.

---
