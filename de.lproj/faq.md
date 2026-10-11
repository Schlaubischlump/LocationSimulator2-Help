---json
{
  "metadata": {
    "title": ["Häufig gestellte Fragen"],
    "summary": ["Finde schnelle Antworten zu Verbindungen, Gerätevorbereitung, Entwickler-Images und simulierten Standorten."],
    "tags": ["FAQ", "Fehlerbehebung", "Verbindung", "Gerät", "Entwicklermodus", "Entwickler-Image", "Standort"]
  },
  "navigation": {"order": 1000},
  "presentation": {
    "classes": ["help-faq", "section-support"],
    "eyebrow": "Support"
  }
}
---

Schnelle Antworten zu Verbindungen, Gerätevorbereitung, Entwickler-Images und dem Verhalten simulierter Standorte.

<details>
<summary>Warum findet LocationSimulator LocationSpoofer nicht?</summary>
<div class="faq-answer">

Starte zuerst LocationSpoofer auf einem Mac. Eine Hilfsapp auf demselben Mac wird automatisch verbunden. Eine Hilfsapp in der Nähe musst du in LocationSimulator auswählen; möglicherweise ist dabei der sechsstellige Code aus LocationSpoofer erforderlich. Lass die Hilfsapp geöffnet und achte darauf, dass sich beide Apps im selben lokalen Netzwerk befinden.

</div>
</details>

<details>
<summary>Warum erscheint mein Gerät nicht in der Seitenleiste?</summary>
<div class="faq-answer">

Verbinde ein physisches Gerät über USB, entsperre es und bestätige gegebenenfalls die Vertrauensabfrage. Laufende Xcode-Simulatoren erscheinen in der Gruppe **Simulatoren**. Ein physisches Gerät kann über WLAN erscheinen, nachdem ein Kopplungsdatensatz gespeichert wurde; kopple es zuerst über USB. Wenn USB und WLAN verfügbar sind, bevorzugt LocationSimulator USB.

</div>
</details>

<details>
<summary>Warum sind die Kartensteuerungen deaktiviert?</summary>
<div class="faq-answer">

Das ausgewählte physische Gerät wird möglicherweise noch gekoppelt, wartet auf den Entwicklermodus oder lädt beziehungsweise installiert ein Entwickler-Image. Die Seitenleiste zeigt zunächst den Downloadfortschritt und anschließend die Installationsaktivität an. Warte, bis die Vorbereitung abgeschlossen ist. Wenn die Vorbereitung anhält, öffne über die Informationstaste die **Geräteeinrichtung** oder wähle im Fehlerdialog **Aktualisieren und erneut versuchen**. Weitere Informationen findest du unter [Physisches Gerät vorbereiten](order-1-get-started/topic-2-developerdiskimage.html).

</div>
</details>

<details>
<summary>Welches Entwickler-Image benötigt mein Gerät?</summary>
<div class="faq-answer">

LocationSimulator trifft die Auswahl automatisch. Vor iOS 17 wird ein klassisches Image mit Signatur verwendet. iOS 17–26 verwendet ein personalisiertes Image, einen Trustcache und ein Build-Manifest. Ab iOS 27 bevorzugt die App Cryptex, wenn das Gerät den Dienst bereitstellt. Dieses Format benötigt zusätzlich eine Cryptex-Info-Plist und einen Volume-Root-Hash. Ein bereits auf dem Gerät vorhandenes kompatibles Image kann weiterverwendet werden, unabhängig davon, welches moderne Format die App herunterladen würde. Downloads und manuelle Importe verwaltest du in den [Einstellungen für Entwickler-Images](order-3-preferences/topic-3-developer-images.html).

</div>
</details>

<details>
<summary>Bedeutet „Installiert“ in den Einstellungen, dass das Image auf meinem Gerät aktiv ist?</summary>
<div class="faq-answer">

Nein. Der Eintrag bedeutet, dass das vollständige Paket in der lokalen Bibliothek von LocationSimulator gespeichert ist. **Laden** lädt diese Dateien. Die Gerätevorbereitung installiert sie bei Bedarf auf dem physischen Gerät. Cryptex und personalisierte Images können gleichzeitig in der Bibliothek vorhanden sein. Das Löschen eines lokalen Eintrags entfernt kein aktives Image vom Gerät. Weitere Informationen findest du unter [Einstellungen für Entwickler-Images](order-3-preferences/topic-3-developer-images.html).

</div>
</details>

<details>
<summary>Was ersetzt „Aktualisieren und erneut versuchen“?</summary>
<div class="faq-answer">

Die App lädt und prüft neue kompatible Dateien. Anschließend entfernt sie das aktive Entwickler-Image vom physischen Gerät und installiert das neue Paket. Schlägt der Download fehl, bleibt das aktive Image unverändert. Weitere Informationen findest du unter [Physisches Gerät vorbereiten](order-1-get-started/topic-2-developerdiskimage.html).

</div>
</details>

<details>
<summary>Wie aktiviere ich den Entwicklermodus?</summary>
<div class="faq-answer">

iOS 16 und neuer benötigen für diesen Ablauf den Entwicklermodus. Öffne über die Informationstaste neben dem Gerät die **Geräteeinrichtung** und führe die angezeigten Aktionen aus. LocationSimulator kann die Option in den Einstellungen sichtbar machen, einen Neustart anfordern und danach die abschließende Bestätigung anstoßen. Lass das Gerät entsperrt und bestätige die Hinweise auf dem Gerät.

</div>
</details>

<details>
<summary>Wie lange bleibt ein simulierter Standort aktiv?</summary>
<div class="faq-answer">

LocationSpoofer verwaltet den aktiven simulierten Standort. Deshalb kann er aktiv bleiben, wenn sich das LocationSimulator-Fenster im Hintergrund befindet oder die Verbindung vorübergehend getrennt wird. Wähle anschließend **Navigation › Standort zurücksetzen**. Ein Neustart des Zielgeräts oder eine Änderung der Ortungsdienste kann die Simulation ebenfalls beenden.

</div>
</details>

<details>
<summary>Kann LocationSimulator die Höhe ändern?</summary>
<div class="faq-answer">

Nein. LocationSimulator übermittelt Breiten- und Längengrad über Apples Dienst für simulierte Standorte; eine Höhensteuerung wird nicht angeboten.

</div>
</details>

<details>
<summary>Funktioniert es mit einer Beta-Version des Betriebssystems?</summary>
<div class="faq-answer">

Das hängt von der Geräteunterstützung und der Verfügbarkeit eines Entwickler-Images ab. Aktualisiere **Einstellungen › Entwickler-Images** und suche nach einem passenden Download. Ist keiner verfügbar, kannst du ein passendes vertrauenswürdiges Image manuell importieren. Die Beta-Unterstützung kann sich zwischen Builds ändern; ein Image für eine frühere Beta muss daher nicht kompatibel bleiben.

</div>
</details>

<details>
<summary>Welche Apple-Plattformen werden derzeit unterstützt?</summary>
<div class="faq-answer">

LocationSimulator unterstützt derzeit iOS-Geräte und Ziele im iOS-Simulator. **watchOS und visionOS werden nicht unterstützt.** Unterstützung für **tvOS ist geplant, funktioniert derzeit aber noch nicht**. Apple Watch, Apple Vision Pro und Apple TV funktionieren mit der aktuellen Version daher voraussichtlich nicht.

</div>
</details>

<details>
<summary>Was kann ich tun, wenn das Ändern des Standorts fehlschlägt?</summary>
<div class="faq-answer">

Prüfe, ob LocationSpoofer verbunden, das Gerät entsperrt, die Vorbereitung abgeschlossen und der Entwicklermodus bei Bedarf aktiviert ist. Wähle das Gerät erneut aus, um seinen Status zu aktualisieren. Entferne bei einem Fehler beim Einbinden das Entwickler-Image, lade es erneut und wähle anschließend **Aktualisieren und erneut versuchen**. Das App-Protokoll enthält hilfreiche Details für die Meldung eines reproduzierbaren Fehlers.

</div>
</details>

<details>
<summary>Sollte ich LocationSimulator zum Schummeln in einem Spiel oder Dienst verwenden?</summary>
<div class="faq-answer">

Nein. LocationSimulator ist für Entwicklung und Tests vorgesehen. Apps und Plattform-APIs können softwareseitig simulierte Standorte erkennen. Spiele oder Dienste können Konten einschränken oder sperren, wenn ihre Regeln verletzt werden. LocationSimulator versucht nicht zu verbergen, dass ein Standort simuliert ist.

</div>
</details>
