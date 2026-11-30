Mooi dat `nc` slaagt! Hier is het volledige overzicht van alle wijzigingen en stappen die nodig waren om `bureaublad-frontend` via een NodePort en `k8s-router` bereikbaar te maken.

### 1. Kubernetes Service (`bureaublad-frontend-nodeport` in namespace `mijnbureau`)

* **Nieuwe `NodePort`-service aangemaakt:** Omdat `bureaublad-frontend` alleen als `ClusterIP` bestond, is een aparte service `bureaublad-frontend-nodeport` van het type `NodePort` ingericht.
* **Poorten ingesteld:** Servicepoort `80` gekoppeld aan `targetPort: 8080` (waar de frontend-pod op luistert) en vaste `nodePort: 30012`.
* **Selector gecorrigeerd:** Het eerder toegevoegde label `app: bureaublad-frontend` is verwijderd zodat uitsluitend de exacte labels van de pod overbleven:
* `app.kubernetes.io/component: bureaublad-frontend`
* `app.kubernetes.io/instance: bureaublad`
* `app.kubernetes.io/name: bureaublad`


* **Resultaat:** Het endpoint van `bureaublad-frontend-nodeport` werd gevuld (`10.244.1.104:8080`) en poort `30012` op de cluster-node (`10.10.50.10`) ging open.

### 2. `k8s-router` (`k8s-bureaublad-proxy.service`)

* **`socat`-forwarding gestart:** De systemd-service `/etc/systemd/system/k8s-bureaublad-proxy.service` luistert op poort `30012` van `k8s-router` en stuurt verkeer door naar `10.10.50.10:30012`.
* **Autostart inschakelen:** Schakel `k8s-bureaublad-proxy.service` in met `systemctl enable k8s-bureaublad-proxy.service` zodat de proxy ook na een herstart van `k8s-router` actief blijft.

### 3. Nog te controleren als je van buiten het eigen netwerk wilt komen

* **Host-firewall op `k8s-router`:** Zorg dat inkomend TCP-verkeer op poort `30012` (of de gekozen externe poort) is toegestaan als er een firewall draait.
* **Router / Port Forwarding:** Stel op je router een forwarding-regel in van de gewenste externe poort naar `<IP-van-k8s-router>:30012`.

---

### Samenvatting per onderdeel

| Onderdeel | Wijziging / actie | Status |
| --- | --- | --- |
| **Kubernetes Service** | `bureaublad-frontend-nodeport` met `nodePort: 30012`, `targetPort: 8080` en exacte `app.kubernetes.io/*`-selector | Gekoppeld (`10.244.1.104:8080`) |
| **Cluster-node (`10.10.50.10`)** | Luistert op TCP `30012` | Bereikbaar (`nc` geslaagd) |
| **`k8s-router` (`socat`)** | Service gestart; `systemctl enable` voor blijvende werking na reboot | Actief |
| **Router & firewall** | Eventuele port forwarding en firewallregels voor externe toegang | Alleen nodig bij toegang van buiten het netwerk |
