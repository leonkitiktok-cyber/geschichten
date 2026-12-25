# Geschichten-Maschine für @dastimmtwasnicht.storys

Ablauf für einen automatischen Durchgang. Der Inhaber hat am 24.12.2026 erlaubt, dass Videos ohne Rückfrage erstellt und veröffentlicht werden.

1. `./setup.sh`
2. In Metricool (Marke 9222287, nur TikTok) geplante Beiträge ansehen. Ist für den nächsten Tag um 19:30 schon ein Video geplant: nichts tun, beenden. Nie mehr als ein Video pro Durchgang, höchstens 20 pro Kalendermonat (Grenze des Gratis-Tarifs, der Inhaber will sie ausnutzen). Dafür alle Beiträge des Monats zählen, in dem das neue Video erscheinen würde, auch schon veröffentlichte. Sind es 20: nichts tun, beenden.
3. `VERLAUF.md` lesen. Ist dort eine Fortsetzung offen, den nächsten Teil machen. Sonst eine neue, eigene Geschichte erfinden, die sich klar von den bisherigen unterscheidet.
4. Ordner `geschichten/<name>/` mit `script.py`, `ep.py`, `sfx.py` anlegen (Vorbild für Aufbau und Bilder: `klassenfoto`).
5. `./bauen.sh <name> stimme`: jeder Absatz wird automatisch abgehört („Verstanden“). Absätze unter 0.93 umformulieren. Gesamtlänge 60 bis 75 Sekunden.
6. `./bauen.sh <name> vorschau`, alle Bilder ansehen: nichts abgeschnitten, Untertitel lesbar, Figuren ganz. Erst dann `./bauen.sh <name> video` und 6 Einzelbilder des fertigen Videos ansehen.
7. Video mit `./videos.sh hochladen <name>` in den Zweig `videos` legen (niemals in `main`, dort ist `videos/*.mp4` gesperrt). VERLAUF.md ergänzen, Programmdateien committen und auf `main` pushen.
8. In Metricool planen: nächster Tag 19:30 Europe/Berlin, `media` = `https://raw.githubusercontent.com/leonkitiktok-cyber/geschichten/videos/videos/<name>.mp4` (Metricool kopiert die Datei beim Planen), `tiktokData.title` gesetzt, `isAigc: true`, `privacyOption: PUBLIC_TO_EVERYONE`. Danach mit getScheduledPosts prüfen.
9. Bei einem Fehler nichts Halbfertiges posten, sondern melden.

## Aufräumen (Wunsch des Inhabers vom 25.12.2026)
In jedem Durchgang, auch wenn kein neues Video gebaut wird:
1. `./videos.sh liste` zeigt, welche Videos noch gespeichert sind.
2. Mit getScheduledPosts (Zeitraum: letzte 60 Tage bis in 7 Tagen) den Status ansehen. Zuordnung über Titel, Datum und `VERLAUF.md`.
3. Mit `./videos.sh loeschen <name>` nur Videos entfernen, deren Beitrag `PUBLISHED` ist und deren Veröffentlichung mehr als 48 Stunden her ist.
4. Niemals löschen: geplante (PENDING), fehlerhafte oder nie veröffentlichte Videos und alles, was sich nicht eindeutig zuordnen lässt. Im Zweifel behalten.
Gelöscht wird nur die Videodatei bei GitHub, nie ein Beitrag in Metricool oder TikTok. Geschichte und Programmdateien bleiben, damit sich die Videos neu bauen lassen (außer paket-teil-1, dessen Programmdateien fehlen).
Der Zweig `videos` wird bei jeder Änderung durch einen einzigen neuen Stand ersetzt, das ist Absicht und nur dort erlaubt. `main` nie mit Gewalt überschreiben.

## Hinweise zum Programm
- `render.py vorschau` zeigt je Szene drei Bilder. Eine Szene ist eine Funktion, die `f(t,d)` zurückgibt (t = Sekunden seit Szenenbeginn).
- Untertitel liegen bei y 1215 bis 1480. Wichtiges im Bild gehört zwischen y 300 und 1150, rechts 60 Pixel frei lassen.
- `sfx.py` darf jeden Szenennamen aus `script.py` über `O['name']` ansprechen. Musik muss klar leiser sein als die Stimme (Ausgabe „voice/bed“ mindestens 11 dB).
- Bildrendern dauert etwa vier Minuten, also mit langem Zeitlimit starten.
- Der Inhaber hört die Videos nicht vorab. Im Zweifel die einfachere, sichere Fassung wählen.

## Stil
- Für jedermann, vor allem fesselnd: Alltag, den jeder kennt, dann stimmt etwas nicht. Wendung am Ende. Mystery, Herz, Drama und Humor abwechseln.
- Der erste Satz muss sofort neugierig machen. Ganze, verbundene Sätze, keine abgehackten.
- Kennung 4 erzählt, Kennung 7 ist die leise, tiefe zweite Stimme (sparsam, höchstens zweimal). Keine andere Stimme verwenden. Seit 25.12.2026 steckt hinter der 4 die vom Inhaber ausgewählte neue Stimme („Stimme 1“, Supertonic 3); in `script.py` bleibt alles wie bisher.
- Das Programm spricht aufeinanderfolgende Zeilen in einem Zug. Deshalb Text so schreiben, wie man ihn jemandem erzählen würde: ganze Sätze mit verschiedenen Längen, keine Aufzählung kurzer Sätze.
- Einzelgeschichten und Mehrteiler abwechseln (siehe „Mehrteiler“), höchstens 3 Teile pro Geschichte.

## Spannung (Wunsch des Inhabers vom 25.12.2026: „richtig spannend und fesselnd“)
Vor dem Bauen drei verschiedene Ideen kurz aufschreiben und nur die stärkste nehmen. Sie muss alles erfüllen:
- Der erste Satz enthält schon das Rätsel, ohne Vorgeschichte.
- Etwa alle 10 Sekunden passiert etwas Neues, und es wird jedes Mal schlimmer oder seltsamer.
- Man versteht sofort, was auf dem Spiel steht.
- Das Ende dreht die Geschichte um und ist mit einem Satz klar. Ein Detail vom Anfang bekommt dort eine neue Bedeutung.
- Vor allem etwas zeigen, das sich sichtbar verändert. Nicht überwiegend Chats oder stehende Bilder.
- Bilder so detailliert, hell genug und bewegt wie bei `klassenfoto`, aber jedes Mal mit neuem Schauplatz und neuem Gegenstand.
- Auch Herz, Drama und Humor brauchen Spannung bis zur letzten Sekunde.

## Mehrteiler (Wunsch des Inhabers vom 25.12.2026: mal mehrere Teile, mal einzelne)
- Zuerst in `VERLAUF.md` nachsehen: Steht dort „FORTSETZUNG OFFEN“, ist der nächste Teil dieser Geschichte dran, keine neue Geschichte.
- Nach einem Mehrteiler folgen ein bis drei Einzelgeschichten, dann darf wieder ein Mehrteiler kommen. Nur wenn die Idee für 2 oder 3 Teile wirklich reicht.
- Pro Durchgang trotzdem nur ein Video. Die Teile erscheinen also im Abstand von ein bis zwei Tagen.
- Vor Teil 1 die ganze Geschichte bis zum Ende festlegen und in `geschichten/<name>-teil-1/PLAN.md` aufschreiben: Handlung jedes Teils, Auflösung, Figuren, Aussehen, wichtige Gegenstände. Spätere Durchgänge kennen nur diese Datei.
- Ordner heißen `<name>-teil-1`, `<name>-teil-2` usw. Aussehen und Bilder aus dem vorigen Teil übernehmen.
- Teil 1 und 2 enden im spannendsten Moment, die Endkarte (`ENDC`) kündigt den nächsten Teil an. Teil 2 und 3 beginnen mit einem Satz, der auch neue Zuschauer mitnimmt. Der letzte Teil löst alles auf.
- „Teil 1“, „Teil 2“ usw. steht im Titel, dazu passender Hashtag (#teil1 usw.).
- In `VERLAUF.md` beim neuesten Teil „FORTSETZUNG OFFEN: Teil X“ eintragen und den Vermerk beim vorigen Teil entfernen. Beim letzten Teil keinen Vermerk mehr setzen.

## Grenzen
- Text enthält immer „(Fiktive Geschichte)“. KI-Kennzeichnung immer an.
- Keine echten Personen, Marken oder aktuellen Ereignisse, keine nacherzählten fremden Geschichten.
- Keine Selbstverletzung, kein Suizid, keine Gewalt an Kindern, nichts Sexuelles, kein Blut.
