#!/usr/bin/env python3
"""Build a --restore JSON that sets only `whatsNew` (release notes) for
version 4.1 across all 50 App Store Connect locales. The other three
fields are null (= leave untouched). Brand names 'Captured' and
'iCloud' are kept verbatim in every language."""
import json

EN = """What's New in Version 4.1

• Clear progress feedback: long operations (iCloud resync, backup, restore, AI text, cleanup…) now tell you when they start and when they finish, and a panel at the bottom of the screen lists the tasks in progress.
• Confirmation with a Cancel button before disabling or stopping iCloud sync, explaining what will happen.
• More reliable iCloud sync: folders no longer reappear or disappear when sync is turned on and off quickly, and synced folders missing from iCloud are uploaded again automatically.
• After “Disable iCloud sync”, this device no longer receives anything from iCloud until you sync a folder or resync on it.
• Restoring a backup and cleaning up files no longer freeze the app on large libraries.
• Stability improvements and bug fixes.

Thanks for using Captured!"""

FR = """Nouveautés de la version 4.1

• Suivi clair des opérations : les opérations longues (resynchronisation iCloud, sauvegarde, restauration, texte IA, nettoyage…) indiquent désormais quand elles commencent et quand elles se terminent, et un panneau en bas de l'écran liste les tâches en cours.
• Confirmation avec un bouton Annuler avant de désactiver ou d'arrêter la synchronisation iCloud, avec une explication de ce qui va se passer.
• Synchronisation iCloud plus fiable : les dossiers ne réapparaissent ni ne disparaissent plus quand la synchronisation est activée et désactivée rapidement, et les dossiers synchronisés absents d'iCloud y sont renvoyés automatiquement.
• Après « Désactiver la synchronisation iCloud », cet appareil ne reçoit plus rien d'iCloud tant que vous n'y synchronisez pas un dossier ou ne le resynchronisez pas.
• La restauration d'une sauvegarde et le nettoyage des fichiers ne figent plus l'app sur les grandes bibliothèques.
• Améliorations de stabilité et corrections de bugs.

Merci d'utiliser Captured !"""

DE = """Neu in Version 4.1

• Klare Fortschrittsanzeige: Lange Vorgänge (iCloud-Neusynchronisierung, Sicherung, Wiederherstellung, KI-Text, Bereinigung …) zeigen jetzt an, wann sie beginnen und enden, und ein Bereich unten auf dem Bildschirm listet die laufenden Aufgaben.
• Bestätigung mit Abbrechen-Taste, bevor die iCloud-Synchronisierung deaktiviert oder beendet wird, mit einer Erklärung der Folgen.
• Zuverlässigere iCloud-Synchronisierung: Ordner tauchen nicht mehr auf oder verschwinden, wenn die Synchronisierung schnell ein- und ausgeschaltet wird, und synchronisierte Ordner, die in iCloud fehlen, werden automatisch erneut hochgeladen.
• Nach „iCloud-Synchronisierung deaktivieren“ empfängt dieses Gerät nichts mehr aus iCloud, bis du darauf einen Ordner synchronisierst oder neu synchronisierst.
• Das Wiederherstellen einer Sicherung und das Bereinigen von Dateien frieren die App bei großen Bibliotheken nicht mehr ein.
• Stabilitätsverbesserungen und Fehlerbehebungen.

Danke, dass du Captured nutzt!"""

ES = """Novedades de la versión 4.1

• Seguimiento claro: las operaciones largas (resincronización con iCloud, copia de seguridad, restauración, texto de IA, limpieza…) ahora indican cuándo empiezan y cuándo terminan, y un panel en la parte inferior de la pantalla muestra las tareas en curso.
• Confirmación con un botón Cancelar antes de desactivar o detener la sincronización con iCloud, con una explicación de lo que ocurrirá.
• Sincronización con iCloud más fiable: las carpetas ya no reaparecen ni desaparecen al activar y desactivar la sincronización rápidamente, y las carpetas sincronizadas que faltan en iCloud se vuelven a subir automáticamente.
• Tras «Desactivar la sincronización con iCloud», este dispositivo deja de recibir nada de iCloud hasta que sincronices una carpeta o vuelvas a sincronizar en él.
• Restaurar una copia de seguridad y limpiar archivos ya no bloquea la app en bibliotecas grandes.
• Mejoras de estabilidad y corrección de errores.

¡Gracias por usar Captured!"""

IT = """Novità della versione 4.1

• Avanzamento chiaro: le operazioni lunghe (risincronizzazione iCloud, backup, ripristino, testo IA, pulizia…) ora indicano quando iniziano e quando finiscono, e un pannello in fondo allo schermo elenca le attività in corso.
• Conferma con un pulsante Annulla prima di disattivare o interrompere la sincronizzazione iCloud, con una spiegazione di ciò che accadrà.
• Sincronizzazione iCloud più affidabile: le cartelle non ricompaiono né scompaiono più quando la sincronizzazione viene attivata e disattivata rapidamente, e le cartelle sincronizzate assenti da iCloud vengono ricaricate automaticamente.
• Dopo “Disattiva sincronizzazione iCloud”, questo dispositivo non riceve più nulla da iCloud finché non sincronizzi una cartella o risincronizzi su di esso.
• Il ripristino di un backup e la pulizia dei file non bloccano più l'app con librerie di grandi dimensioni.
• Miglioramenti della stabilità e correzioni di bug.

Grazie per usare Captured!"""

PT_BR = """Novidades da versão 4.1

• Acompanhamento claro: operações longas (ressincronização do iCloud, backup, restauração, texto de IA, limpeza…) agora avisam quando começam e quando terminam, e um painel na parte inferior da tela lista as tarefas em andamento.
• Confirmação com um botão Cancelar antes de desativar ou interromper a sincronização com o iCloud, explicando o que vai acontecer.
• Sincronização com o iCloud mais confiável: as pastas não reaparecem nem desaparecem mais quando a sincronização é ativada e desativada rapidamente, e pastas sincronizadas ausentes do iCloud são enviadas de novo automaticamente.
• Depois de “Desativar a sincronização com o iCloud”, este dispositivo não recebe mais nada do iCloud até que você sincronize uma pasta ou ressincronize nele.
• Restaurar um backup e limpar arquivos não travam mais o app em bibliotecas grandes.
• Melhorias de estabilidade e correções de bugs.

Obrigado por usar o Captured!"""

PT_PT = """Novidades da versão 4.1

• Acompanhamento claro: as operações longas (ressincronização do iCloud, cópia de segurança, restauro, texto de IA, limpeza…) indicam agora quando começam e quando terminam, e um painel na parte inferior do ecrã lista as tarefas em curso.
• Confirmação com um botão Cancelar antes de desativar ou parar a sincronização com o iCloud, com uma explicação do que vai acontecer.
• Sincronização com o iCloud mais fiável: as pastas já não reaparecem nem desaparecem quando a sincronização é ativada e desativada rapidamente, e as pastas sincronizadas em falta no iCloud são novamente carregadas de forma automática.
• Depois de “Desativar a sincronização com o iCloud”, este dispositivo deixa de receber o que quer que seja do iCloud até sincronizar uma pasta ou voltar a sincronizar nele.
• Restaurar uma cópia de segurança e limpar ficheiros já não bloqueia a app em bibliotecas grandes.
• Melhorias de estabilidade e correções de erros.

Obrigado por usar o Captured!"""

NL = """Nieuw in versie 4.1

• Duidelijke voortgang: lange bewerkingen (iCloud opnieuw synchroniseren, reservekopie, herstel, AI-tekst, opschonen…) laten nu zien wanneer ze beginnen en eindigen, en een paneel onder in het scherm toont de lopende taken.
• Bevestiging met een knop Annuleer voordat iCloud-synchronisatie wordt uitgeschakeld of gestopt, met uitleg over wat er gebeurt.
• Betrouwbaardere iCloud-synchronisatie: mappen verschijnen of verdwijnen niet meer wanneer synchronisatie snel aan en uit wordt gezet, en gesynchroniseerde mappen die in iCloud ontbreken worden automatisch opnieuw geüpload.
• Na 'iCloud-synchronisatie uitschakelen' ontvangt dit apparaat niets meer van iCloud totdat je er een map synchroniseert of opnieuw synchroniseert.
• Een reservekopie terugzetten en bestanden opschonen laten de app bij grote bibliotheken niet meer vastlopen.
• Stabiliteitsverbeteringen en bugfixes.

Bedankt dat je Captured gebruikt!"""

DA = """Nyt i version 4.1

• Tydelig fremdrift: lange handlinger (ny iCloud-synkronisering, sikkerhedskopi, gendannelse, AI-tekst, oprydning …) viser nu, hvornår de starter og slutter, og et panel nederst på skærmen viser de igangværende opgaver.
• Bekræftelse med en Annuller-knap, før iCloud-synkronisering slås fra eller stoppes, med en forklaring af, hvad der sker.
• Mere pålidelig iCloud-synkronisering: mapper dukker ikke længere op eller forsvinder, når synkronisering slås hurtigt til og fra, og synkroniserede mapper, der mangler i iCloud, uploades automatisk igen.
• Efter “Slå iCloud-synkronisering fra” modtager denne enhed intet fra iCloud, før du synkroniserer en mappe eller ressynkroniserer på den.
• Gendannelse af en sikkerhedskopi og oprydning af filer fryser ikke længere appen ved store biblioteker.
• Stabilitetsforbedringer og fejlrettelser.

Tak, fordi du bruger Captured!"""

NO = """Nytt i versjon 4.1

• Tydelig fremdrift: lange operasjoner (ny iCloud-synkronisering, sikkerhetskopi, gjenoppretting, AI-tekst, opprydding …) viser nå når de starter og slutter, og et panel nederst på skjermen viser oppgavene som pågår.
• Bekreftelse med en Avbryt-knapp før iCloud-synkronisering slås av eller stoppes, med en forklaring av hva som skjer.
• Mer pålitelig iCloud-synkronisering: mapper dukker ikke lenger opp eller forsvinner når synkronisering slås raskt av og på, og synkroniserte mapper som mangler i iCloud, lastes opp igjen automatisk.
• Etter «Slå av iCloud-synkronisering» mottar denne enheten ingenting fra iCloud før du synkroniserer en mappe eller synkroniserer på nytt på den.
• Gjenoppretting av en sikkerhetskopi og opprydding av filer fryser ikke lenger appen med store biblioteker.
• Stabilitetsforbedringer og feilrettinger.

Takk for at du bruker Captured!"""

SV = """Nytt i version 4.1

• Tydlig förloppsvisning: långa åtgärder (ny iCloud-synkronisering, säkerhetskopiering, återställning, AI-text, rensning …) visar nu när de startar och slutar, och en panel längst ned på skärmen visar pågående uppgifter.
• Bekräftelse med en Avbryt-knapp innan iCloud-synkronisering stängs av eller stoppas, med en förklaring av vad som händer.
• Pålitligare iCloud-synkronisering: mappar dyker inte längre upp eller försvinner när synkronisering slås på och av snabbt, och synkroniserade mappar som saknas i iCloud laddas upp igen automatiskt.
• Efter ”Stäng av iCloud-synkronisering” tar den här enheten inte emot något från iCloud förrän du synkroniserar en mapp eller synkroniserar om på den.
• Att återställa en säkerhetskopia och rensa filer fryser inte längre appen med stora bibliotek.
• Stabilitetsförbättringar och buggfixar.

Tack för att du använder Captured!"""

FI = """Uutta versiossa 4.1

• Selkeä edistymisen seuranta: pitkät toiminnot (iCloud-uudelleensynkronointi, varmuuskopiointi, palautus, tekoälyteksti, siivous…) kertovat nyt, milloin ne alkavat ja päättyvät, ja näytön alareunan paneeli näyttää käynnissä olevat tehtävät.
• Vahvistus Kumoa-painikkeella ennen iCloud-synkronoinnin poistamista käytöstä tai lopettamista, sekä selitys siitä, mitä tapahtuu.
• Luotettavampi iCloud-synkronointi: kansiot eivät enää ilmesty tai katoa, kun synkronointi kytketään nopeasti päälle ja pois, ja iCloudista puuttuvat synkronoidut kansiot ladataan automaattisesti uudelleen.
• Kun ”Poista iCloud-synkronointi käytöstä” on valittu, tämä laite ei vastaanota mitään iCloudista, ennen kuin synkronoit siinä kansion tai synkronoit uudelleen.
• Varmuuskopion palautus ja tiedostojen siivous eivät enää jumiuta appia suurilla kirjastoilla.
• Vakauden parannuksia ja virhekorjauksia.

Kiitos, että käytät Capturedia!"""

PL = """Nowości w wersji 4.1

• Przejrzysty postęp: długie operacje (ponowna synchronizacja iCloud, kopia zapasowa, przywracanie, tekst AI, czyszczenie…) informują teraz o rozpoczęciu i zakończeniu, a panel u dołu ekranu pokazuje trwające zadania.
• Potwierdzenie z przyciskiem Anuluj przed wyłączeniem lub zatrzymaniem synchronizacji iCloud, z wyjaśnieniem, co się stanie.
• Bardziej niezawodna synchronizacja iCloud: foldery nie pojawiają się już ani nie znikają przy szybkim włączaniu i wyłączaniu synchronizacji, a zsynchronizowane foldery, których brakuje w iCloud, są automatycznie wysyłane ponownie.
• Po „Wyłącz synchronizację iCloud” to urządzenie nie odbiera niczego z iCloud, dopóki nie zsynchronizujesz na nim folderu lub nie wykonasz ponownej synchronizacji.
• Przywracanie kopii zapasowej i czyszczenie plików nie zawieszają już aplikacji przy dużych bibliotekach.
• Poprawki stabilności i błędów.

Dziękujemy za korzystanie z Captured!"""

CS = """Novinky ve verzi 4.1

• Přehledný průběh: dlouhé operace (opětovná synchronizace s iCloudem, záloha, obnovení, text AI, úklid…) nyní oznamují začátek i konec a panel v dolní části obrazovky ukazuje probíhající úlohy.
• Potvrzení s tlačítkem Zrušit před vypnutím nebo zastavením synchronizace s iCloudem, s vysvětlením, co se stane.
• Spolehlivější synchronizace s iCloudem: složky se už neobjevují ani nemizí při rychlém zapínání a vypínání synchronizace a synchronizované složky, které v iCloudu chybí, se automaticky znovu nahrají.
• Po „Vypnout synchronizaci s iCloudem“ toto zařízení z iCloudu nic nepřijímá, dokud v něm nezačnete synchronizovat složku nebo nespustíte opětovnou synchronizaci.
• Obnovení zálohy a úklid souborů už u velkých knihoven aplikaci nezmrazí.
• Vylepšení stability a opravy chyb.

Děkujeme, že používáte Captured!"""

SK = """Novinky vo verzii 4.1

• Prehľadný priebeh: dlhé operácie (opätovná synchronizácia s iCloudom, záloha, obnovenie, text AI, upratovanie…) teraz oznamujú začiatok aj koniec a panel v spodnej časti obrazovky zobrazuje prebiehajúce úlohy.
• Potvrdenie s tlačidlom Zrušiť pred vypnutím alebo zastavením synchronizácie s iCloudom, s vysvetlením, čo sa stane.
• Spoľahlivejšia synchronizácia s iCloudom: priečinky sa už neobjavujú ani nemiznú pri rýchlom zapínaní a vypínaní synchronizácie a synchronizované priečinky, ktoré v iCloude chýbajú, sa automaticky znova nahrajú.
• Po „Vypnúť synchronizáciu s iCloudom“ toto zariadenie z iCloudu nič neprijíma, kým v ňom nezačnete synchronizovať priečinok alebo nespustíte opätovnú synchronizáciu.
• Obnovenie zálohy a upratovanie súborov už pri veľkých knižniciach aplikáciu nezmrazí.
• Vylepšenia stability a opravy chýb.

Ďakujeme, že používate Captured!"""

HU = """Újdonságok az 4.1-as verzióban

• Áttekinthető folyamatjelzés: a hosszú műveletek (iCloud-újraszinkronizálás, biztonsági mentés, visszaállítás, MI-szöveg, takarítás…) mostantól jelzik, mikor kezdődnek és érnek véget, a képernyő alján pedig egy panel mutatja a folyamatban lévő feladatokat.
• Megerősítés Mégse gombbal az iCloud-szinkronizálás kikapcsolása vagy leállítása előtt, a várható hatások ismertetésével.
• Megbízhatóbb iCloud-szinkronizálás: a mappák már nem jelennek meg vagy tűnnek el a szinkronizálás gyors be- és kikapcsolásakor, az iCloudból hiányzó szinkronizált mappák pedig automatikusan újra feltöltődnek.
• Az „iCloud-szinkronizálás kikapcsolása” után ez az eszköz semmit sem kap az iCloudból, amíg nem szinkronizálsz rajta egy mappát, vagy nem szinkronizálsz újra.
• A biztonsági mentés visszaállítása és a fájlok takarítása nagy könyvtáraknál már nem fagyasztja le az appot.
• Stabilitási javítások és hibajavítások.

Köszönjük, hogy a Capturedet használod!"""

RO = """Noutăți în versiunea 4.1

• Progres clar: operațiunile lungi (resincronizare iCloud, backup, restaurare, text IA, curățare…) indică acum când încep și când se termină, iar un panou din partea de jos a ecranului afișează sarcinile în curs.
• Confirmare cu un buton Anulează înainte de a dezactiva sau opri sincronizarea iCloud, cu o explicație a ceea ce se va întâmpla.
• Sincronizare iCloud mai fiabilă: dosarele nu mai reapar și nu mai dispar când sincronizarea este activată și dezactivată rapid, iar dosarele sincronizate care lipsesc din iCloud sunt reîncărcate automat.
• După „Dezactivează sincronizarea iCloud”, acest dispozitiv nu mai primește nimic din iCloud până când nu sincronizezi un dosar sau resincronizezi pe el.
• Restaurarea unui backup și curățarea fișierelor nu mai blochează aplicația în bibliotecile mari.
• Îmbunătățiri de stabilitate și remedieri de erori.

Îți mulțumim că folosești Captured!"""

HR = """Novosti u verziji 4.1

• Jasan napredak: dugotrajne radnje (ponovna sinkronizacija s iCloudom, sigurnosna kopija, vraćanje, AI tekst, čišćenje…) sada pokazuju kada počinju i kada završavaju, a ploča pri dnu zaslona prikazuje zadatke u tijeku.
• Potvrda s gumbom Odustani prije isključivanja ili zaustavljanja sinkronizacije s iCloudom, uz objašnjenje što će se dogoditi.
• Pouzdanija sinkronizacija s iCloudom: mape se više ne pojavljuju niti nestaju kad se sinkronizacija brzo uključuje i isključuje, a sinkronizirane mape koje nedostaju na iCloudu automatski se ponovno prenose.
• Nakon „Isključi sinkronizaciju s iCloudom” ovaj uređaj ne prima ništa s iClouda dok na njemu ne sinkronizirate mapu ili ponovno ne sinkronizirate.
• Vraćanje sigurnosne kopije i čišćenje datoteka više ne zamrzavaju aplikaciju kod velikih biblioteka.
• Poboljšanja stabilnosti i ispravci pogrešaka.

Hvala što koristite Captured!"""

SL = """Novosti v različici 4.1

• Jasen potek: dolgotrajna opravila (ponovna sinhronizacija z iCloudom, varnostna kopija, obnovitev, besedilo UI, čiščenje …) zdaj sporočijo, kdaj se začnejo in kdaj končajo, plošča na dnu zaslona pa prikazuje opravila v teku.
• Potrditev z gumbom Prekliči pred izklopom ali ustavitvijo sinhronizacije z iCloudom, z razlago, kaj se bo zgodilo.
• Zanesljivejša sinhronizacija z iCloudom: mape se ne pojavljajo in ne izginjajo več pri hitrem vklapljanju in izklapljanju sinhronizacije, sinhronizirane mape, ki manjkajo v iCloudu, pa se samodejno znova naložijo.
• Po »Izklopi sinhronizacijo z iCloudom« ta naprava ne prejema ničesar iz iClouda, dokler v njej ne sinhronizirate mape ali znova ne sinhronizirate.
• Obnovitev varnostne kopije in čiščenje datotek pri velikih knjižnicah ne zamrzneta več aplikacije.
• Izboljšave stabilnosti in odpravljene napake.

Hvala, ker uporabljate Captured!"""

EL = """Τι νέο υπάρχει στην έκδοση 4.1

• Σαφής πρόοδος: οι χρονοβόρες ενέργειες (επανασυγχρονισμός iCloud, αντίγραφο ασφαλείας, επαναφορά, κείμενο AI, εκκαθάριση…) δείχνουν πλέον πότε ξεκινούν και πότε τελειώνουν, ενώ ένα πλαίσιο στο κάτω μέρος της οθόνης εμφανίζει τις εργασίες σε εξέλιξη.
• Επιβεβαίωση με κουμπί Ακύρωση πριν από την απενεργοποίηση ή τη διακοπή του συγχρονισμού iCloud, με εξήγηση του τι θα συμβεί.
• Πιο αξιόπιστος συγχρονισμός iCloud: οι φάκελοι δεν εμφανίζονται ούτε εξαφανίζονται πλέον όταν ο συγχρονισμός ενεργοποιείται και απενεργοποιείται γρήγορα, και οι συγχρονισμένοι φάκελοι που λείπουν από το iCloud ανεβαίνουν ξανά αυτόματα.
• Μετά την «Απενεργοποίηση συγχρονισμού iCloud», αυτή η συσκευή δεν λαμβάνει τίποτα από το iCloud μέχρι να συγχρονίσετε έναν φάκελο ή να κάνετε επανασυγχρονισμό σε αυτήν.
• Η επαναφορά αντιγράφου ασφαλείας και η εκκαθάριση αρχείων δεν παγώνουν πλέον την εφαρμογή σε μεγάλες βιβλιοθήκες.
• Βελτιώσεις σταθερότητας και διορθώσεις σφαλμάτων.

Ευχαριστούμε που χρησιμοποιείτε το Captured!"""

TR = """Sürüm 4.1'teki yenilikler

• Net ilerleme bilgisi: uzun işlemler (iCloud yeniden eşitleme, yedekleme, geri yükleme, yapay zekâ metni, temizlik…) artık ne zaman başlayıp bittiklerini bildiriyor ve ekranın altındaki bir panel devam eden görevleri listeliyor.
• iCloud eşitlemesini kapatmadan veya durdurmadan önce, ne olacağını açıklayan ve Vazgeç düğmesi içeren bir onay.
• Daha güvenilir iCloud eşitlemesi: eşitleme hızla açılıp kapatıldığında klasörler artık yeniden görünmüyor veya kaybolmuyor; iCloud'da eksik olan eşitlenmiş klasörler otomatik olarak yeniden yükleniyor.
• “iCloud eşzamanlamasını kapat” işleminden sonra bu cihaz, siz bir klasörü eşitleyene veya yeniden eşitleme yapana kadar iCloud'dan hiçbir şey almaz.
• Yedeği geri yüklemek ve dosyaları temizlemek büyük arşivlerde artık uygulamayı dondurmuyor.
• Kararlılık iyileştirmeleri ve hata düzeltmeleri.

Captured'ı kullandığınız için teşekkürler!"""

RU = """Что нового в версии 4.1

• Понятный ход выполнения: длительные операции (повторная синхронизация iCloud, резервная копия, восстановление, текст ИИ, очистка…) теперь сообщают о начале и завершении, а панель внизу экрана показывает выполняемые задачи.
• Подтверждение с кнопкой «Отменить» перед отключением или остановкой синхронизации iCloud с объяснением последствий.
• Более надёжная синхронизация iCloud: папки больше не появляются и не исчезают при быстром включении и выключении синхронизации, а синхронизированные папки, отсутствующие в iCloud, автоматически загружаются заново.
• После «Отключить синхронизацию с iCloud» это устройство ничего не получает из iCloud, пока вы не синхронизируете на нём папку или не выполните повторную синхронизацию.
• Восстановление резервной копии и очистка файлов больше не замораживают приложение при больших библиотеках.
• Улучшения стабильности и исправления ошибок.

Спасибо, что используете Captured!"""

UK = """Що нового у версії 4.1

• Зрозумілий перебіг: тривалі операції (повторна синхронізація iCloud, резервна копія, відновлення, текст ШІ, очищення…) тепер повідомляють про початок і завершення, а панель унизу екрана показує поточні завдання.
• Підтвердження з кнопкою «Скасувати» перед вимкненням або зупинкою синхронізації з iCloud із поясненням наслідків.
• Надійніша синхронізація з iCloud: папки більше не з'являються і не зникають під час швидкого вмикання й вимикання синхронізації, а синхронізовані папки, яких немає в iCloud, автоматично завантажуються знову.
• Після «Вимкнути синхронізацію з iCloud» цей пристрій нічого не отримує з iCloud, доки ви не синхронізуєте на ньому папку або не повторите синхронізацію.
• Відновлення резервної копії та очищення файлів більше не зупиняють програму на великих бібліотеках.
• Покращення стабільності та виправлення помилок.

Дякуємо, що користуєтеся Captured!"""

HE = """מה חדש בגרסה 4.1

• מעקב ברור: פעולות ארוכות (סנכרון מחדש של iCloud, גיבוי, שחזור, טקסט AI, ניקוי…) מציינות כעת מתי הן מתחילות ומתי הן מסתיימות, ולוח בתחתית המסך מציג את המשימות שבביצוע.
• אישור עם כפתור ביטול לפני השבתה או הפסקה של סנכרון iCloud, עם הסבר על מה שיקרה.
• סנכרון iCloud אמין יותר: תיקיות כבר לא מופיעות או נעלמות כשהסנכרון מופעל ומכובה במהירות, ותיקיות מסונכרנות שחסרות ב‑iCloud מועלות שוב אוטומטית.
• לאחר „השבתת סנכרון iCloud”, מכשיר זה לא מקבל דבר מ‑iCloud עד שתסנכרן/י בו תיקייה או תבצע/י בו סנכרון מחדש.
• שחזור גיבוי וניקוי קבצים כבר לא מקפיאים את היישום בספריות גדולות.
• שיפורי יציבות ותיקוני באגים.

תודה שאתם משתמשים ב-Captured!"""

AR = """الجديد في الإصدار 4.1

• متابعة واضحة: العمليات الطويلة (إعادة مزامنة iCloud، النسخ الاحتياطي، الاستعادة، نص الذكاء الاصطناعي، التنظيف…) تُعلمك الآن بموعد بدئها وانتهائها، وتعرض لوحة أسفل الشاشة المهام الجارية.
• تأكيد مع زر إلغاء قبل إيقاف مزامنة iCloud أو تعطيلها، مع شرح لما سيحدث.
• مزامنة iCloud أكثر موثوقية: لم تعد المجلدات تظهر أو تختفي عند تشغيل المزامنة وإيقافها بسرعة، وتُرفع المجلدات المتزامنة المفقودة من iCloud مجددًا تلقائيًا.
• بعد «إيقاف مزامنة iCloud»، لا يتلقى هذا الجهاز أي شيء من iCloud إلى أن تقوم بمزامنة مجلد أو إعادة المزامنة عليه.
• لم تعد استعادة نسخة احتياطية وتنظيف الملفات يجمّدان التطبيق مع المكتبات الكبيرة.
• تحسينات في الاستقرار وإصلاحات للأخطاء.

شكرًا لاستخدامك Captured!"""

UR = """ورژن 4.1 میں نیا کیا ہے

• واضح پیش رفت: طویل کارروائیاں (iCloud دوبارہ سنک، بیک اپ، بحالی، AI متن، صفائی…) اب بتاتی ہیں کہ وہ کب شروع اور کب ختم ہوتی ہیں، اور اسکرین کے نیچے ایک پینل جاری کاموں کی فہرست دکھاتا ہے۔
• iCloud مطابقت پذیری بند یا روکنے سے پہلے منسوخ بٹن کے ساتھ تصدیق، اور یہ وضاحت کہ کیا ہوگا۔
• زیادہ قابل اعتماد iCloud سنک: سنک کو تیزی سے آن اور آف کرنے پر فولڈرز اب دوبارہ ظاہر یا غائب نہیں ہوتے، اور iCloud سے غائب سنک شدہ فولڈرز خودکار طور پر دوبارہ اپ لوڈ ہو جاتے ہیں۔
• ”iCloud مطابقت پذیری بند کریں“ کے بعد یہ ڈیوائس iCloud سے کچھ وصول نہیں کرتی جب تک آپ اس پر کوئی فولڈر سنک یا دوبارہ سنک نہ کریں۔
• بیک اپ کی بحالی اور فائلوں کی صفائی اب بڑی لائبریریوں پر ایپ کو منجمد نہیں کرتی۔
• استحکام میں بہتری اور خرابیوں کی اصلاح۔

Captured استعمال کرنے کا شکریہ!"""

HI = """वर्शन 4.1 में नया क्या है

• स्पष्ट प्रगति: लंबे कार्य (iCloud फिर से सिंक, बैकअप, रीस्टोर, AI टेक्स्ट, सफ़ाई…) अब बताते हैं कि वे कब शुरू और कब पूरे होते हैं, और स्क्रीन के नीचे एक पैनल चल रहे कार्य दिखाता है।
• iCloud सिंक बंद करने या रोकने से पहले रद्द करें बटन के साथ पुष्टि, और यह स्पष्टीकरण कि क्या होगा।
• ज़्यादा भरोसेमंद iCloud सिंक: सिंक को जल्दी-जल्दी चालू और बंद करने पर फ़ोल्डर अब फिर से नहीं दिखते या गायब नहीं होते, और iCloud से गायब सिंक किए गए फ़ोल्डर अपने-आप फिर से अपलोड हो जाते हैं।
• “iCloud सिंक बंद करें” के बाद यह डिवाइस iCloud से कुछ भी प्राप्त नहीं करता, जब तक आप इस पर कोई फ़ोल्डर सिंक या फिर से सिंक नहीं करते।
• बैकअप रीस्टोर करना और फ़ाइलें साफ़ करना अब बड़ी लाइब्रेरी पर ऐप को फ़्रीज़ नहीं करते।
• स्थिरता में सुधार और बग फ़िक्स।

Captured का उपयोग करने के लिए धन्यवाद!"""

BN = """সংস্করণ 4.1-এ নতুন কী

• স্পষ্ট অগ্রগতি: দীর্ঘ কাজগুলি (iCloud পুনঃসিঙ্ক, ব্যাকআপ, পুনরুদ্ধার, AI টেক্সট, পরিষ্কার…) এখন কখন শুরু ও কখন শেষ হয় তা জানায়, এবং স্ক্রিনের নিচে একটি প্যানেল চলমান কাজগুলি দেখায়।
• iCloud সিঙ্ক বন্ধ বা থামানোর আগে বাতিল বোতাম সহ নিশ্চিতকরণ, এবং কী ঘটবে তার ব্যাখ্যা।
• আরও নির্ভরযোগ্য iCloud সিঙ্ক: দ্রুত সিঙ্ক চালু ও বন্ধ করলে ফোল্ডার আর ফিরে আসে না বা হারিয়ে যায় না, এবং iCloud-এ অনুপস্থিত সিঙ্ক করা ফোল্ডারগুলি স্বয়ংক্রিয়ভাবে আবার আপলোড হয়।
• “iCloud সিঙ্ক বন্ধ করুন”-এর পরে, আপনি এই ডিভাইসে কোনো ফোল্ডার সিঙ্ক বা পুনঃসিঙ্ক না করা পর্যন্ত এটি iCloud থেকে কিছুই পায় না।
• ব্যাকআপ পুনরুদ্ধার ও ফাইল পরিষ্কার করা বড় লাইব্রেরিতে আর অ্যাপ আটকে দেয় না।
• স্থিতিশীলতার উন্নতি ও বাগ সংশোধন।

Captured ব্যবহার করার জন্য ধন্যবাদ!"""

GU = """વર્ઝન 4.1 માં નવું શું છે

• સ્પષ્ટ પ્રગતિ: લાંબી કામગીરી (iCloud ફરી સિંક, બેકઅપ, રિસ્ટોર, AI ટેક્સ્ટ, સફાઈ…) હવે ક્યારે શરૂ અને ક્યારે પૂર્ણ થાય છે તે જણાવે છે, અને સ્ક્રીનના તળિયે એક પેનલ ચાલુ કાર્યો બતાવે છે.
• iCloud સિંક બંધ કરતા કે રોકતા પહેલાં રદ કરો બટન સાથે પુષ્ટિ, અને શું થશે તેની સમજૂતી.
• વધુ ભરોસાપાત્ર iCloud સિંક: સિંક ઝડપથી ચાલુ-બંધ કરતાં ફોલ્ડર હવે ફરી દેખાતા કે અદૃશ્ય થતા નથી, અને iCloud માંથી ગુમ થયેલા સિંક કરેલા ફોલ્ડર આપમેળે ફરી અપલોડ થાય છે.
• “iCloud સિંક બંધ કરો” પછી, તમે આ ઉપકરણ પર કોઈ ફોલ્ડર સિંક કે ફરી સિંક ન કરો ત્યાં સુધી તેને iCloud માંથી કંઈ મળતું નથી.
• બેકઅપ રિસ્ટોર કરવું અને ફાઇલો સાફ કરવી હવે મોટી લાઇબ્રેરીમાં એપને અટકાવતાં નથી.
• સ્થિરતામાં સુધારા અને બગ સુધારા.

Captured વાપરવા બદલ આભાર!"""

KN = """ಆವೃತ್ತಿ 4.1 ರಲ್ಲಿ ಹೊಸತೇನು

• ಸ್ಪಷ್ಟ ಪ್ರಗತಿ: ದೀರ್ಘ ಕಾರ್ಯಾಚರಣೆಗಳು (iCloud ಮರುಸಿಂಕ್, ಬ್ಯಾಕಪ್, ಮರುಸ್ಥಾಪನೆ, AI ಪಠ್ಯ, ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆ…) ಈಗ ಯಾವಾಗ ಪ್ರಾರಂಭವಾಗಿ ಯಾವಾಗ ಮುಗಿಯುತ್ತವೆ ಎಂದು ತಿಳಿಸುತ್ತವೆ, ಮತ್ತು ಪರದೆಯ ಕೆಳಭಾಗದ ಪ್ಯಾನೆಲ್ ನಡೆಯುತ್ತಿರುವ ಕಾರ್ಯಗಳನ್ನು ತೋರಿಸುತ್ತದೆ.
• iCloud ಸಿಂಕ್ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸುವ ಅಥವಾ ನಿಲ್ಲಿಸುವ ಮೊದಲು ರದ್ದುಮಾಡಿ ಬಟನ್‌ನೊಂದಿಗೆ ದೃಢೀಕರಣ, ಏನಾಗುತ್ತದೆ ಎಂಬ ವಿವರಣೆಯೊಂದಿಗೆ.
• ಹೆಚ್ಚು ವಿಶ್ವಾಸಾರ್ಹ iCloud ಸಿಂಕ್: ಸಿಂಕ್ ಅನ್ನು ವೇಗವಾಗಿ ಆನ್ ಮತ್ತು ಆಫ್ ಮಾಡಿದಾಗ ಫೋಲ್ಡರ್‌ಗಳು ಇನ್ನು ಮರುಕಾಣಿಸುವುದಿಲ್ಲ ಅಥವಾ ಕಾಣೆಯಾಗುವುದಿಲ್ಲ, ಮತ್ತು iCloud ನಲ್ಲಿ ಇಲ್ಲದ ಸಿಂಕ್ ಮಾಡಿದ ಫೋಲ್ಡರ್‌ಗಳು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಮತ್ತೆ ಅಪ್‌ಲೋಡ್ ಆಗುತ್ತವೆ.
• “iCloud ಸಿಂಕ್ ನಿಷ್ಕ್ರಿಯಗೊಳಿಸಿ” ನಂತರ, ನೀವು ಈ ಸಾಧನದಲ್ಲಿ ಫೋಲ್ಡರ್ ಸಿಂಕ್ ಅಥವಾ ಮರುಸಿಂಕ್ ಮಾಡುವವರೆಗೆ ಇದು iCloud ನಿಂದ ಏನನ್ನೂ ಸ್ವೀಕರಿಸುವುದಿಲ್ಲ.
• ಬ್ಯಾಕಪ್ ಮರುಸ್ಥಾಪನೆ ಮತ್ತು ಫೈಲ್ ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆ ದೊಡ್ಡ ಲೈಬ್ರರಿಗಳಲ್ಲಿ ಇನ್ನು ಆ್ಯಪ್ ಅನ್ನು ಸ್ಥಗಿತಗೊಳಿಸುವುದಿಲ್ಲ.
• ಸ್ಥಿರತೆ ಸುಧಾರಣೆಗಳು ಮತ್ತು ದೋಷ ಪರಿಹಾರಗಳು.

Captured ಬಳಸಿದ್ದಕ್ಕೆ ಧನ್ಯವಾದಗಳು!"""

ML = """പതിപ്പ് 4.1-ലെ പുതിയത്

• വ്യക്തമായ പുരോഗതി: ദൈർഘ്യമേറിയ പ്രവർത്തനങ്ങൾ (iCloud വീണ്ടും സിങ്ക്, ബാക്കപ്പ്, പുനഃസ്ഥാപനം, AI ടെക്സ്റ്റ്, വൃത്തിയാക്കൽ…) ഇപ്പോൾ എപ്പോൾ ആരംഭിക്കുന്നു, എപ്പോൾ അവസാനിക്കുന്നു എന്ന് അറിയിക്കുന്നു, സ്ക്രീനിന്റെ താഴെയുള്ള ഒരു പാനൽ നടന്നുകൊണ്ടിരിക്കുന്ന ജോലികൾ കാണിക്കുന്നു.
• iCloud സിങ്ക് പ്രവർത്തനരഹിതമാക്കുന്നതിനോ നിർത്തുന്നതിനോ മുമ്പ് റദ്ദാക്കുക ബട്ടണോടെ സ്ഥിരീകരണം, എന്ത് സംഭവിക്കുമെന്ന വിശദീകരണത്തോടെ.
• കൂടുതൽ വിശ്വസനീയമായ iCloud സിങ്ക്: സിങ്ക് വേഗത്തിൽ ഓണും ഓഫും ആക്കുമ്പോൾ ഫോൾഡറുകൾ ഇനി വീണ്ടും പ്രത്യക്ഷപ്പെടുകയോ അപ്രത്യക്ഷമാകുകയോ ഇല്ല, iCloud-ൽ ഇല്ലാത്ത സിങ്ക് ചെയ്ത ഫോൾഡറുകൾ സ്വയമേവ വീണ്ടും അപ്‌ലോഡ് ചെയ്യപ്പെടും.
• “iCloud സിങ്ക് പ്രവർത്തനരഹിതമാക്കുക” കഴിഞ്ഞാൽ, ഈ ഉപകരണത്തിൽ ഒരു ഫോൾഡർ സിങ്ക് ചെയ്യുകയോ വീണ്ടും സിങ്ക് ചെയ്യുകയോ ചെയ്യുന്നതുവരെ ഇതിന് iCloud-ൽ നിന്ന് ഒന്നും ലഭിക്കില്ല.
• ബാക്കപ്പ് പുനഃസ്ഥാപിക്കലും ഫയൽ വൃത്തിയാക്കലും വലിയ ലൈബ്രറികളിൽ ഇനി ആപ്പിനെ മരവിപ്പിക്കില്ല.
• സ്ഥിരത മെച്ചപ്പെടുത്തലുകളും ബഗ് പരിഹാരങ്ങളും.

Captured ഉപയോഗിച്ചതിന് നന്ദി!"""

MR = """आवृत्ती 4.1 मध्ये नवीन काय आहे

• स्पष्ट प्रगती: दीर्घ कामे (iCloud पुन्हा सिंक, बॅकअप, पुनर्संचयन, AI मजकूर, साफसफाई…) आता कधी सुरू होतात आणि कधी संपतात ते सांगतात, आणि स्क्रीनच्या तळाशी एक पॅनेल सुरू असलेली कामे दाखवते.
• iCloud सिंक बंद किंवा थांबवण्यापूर्वी रद्द करा बटणासह पुष्टी, आणि काय होईल याचे स्पष्टीकरण.
• अधिक विश्वासार्ह iCloud सिंक: सिंक पटापट चालू-बंद केल्यावर फोल्डर आता पुन्हा दिसत नाहीत किंवा गायब होत नाहीत, आणि iCloud मधून गहाळ झालेले सिंक केलेले फोल्डर आपोआप पुन्हा अपलोड होतात.
• “iCloud सिंक बंद करा” नंतर, तुम्ही या डिव्हाइसवर फोल्डर सिंक किंवा पुन्हा सिंक करेपर्यंत त्याला iCloud वरून काहीही मिळत नाही.
• बॅकअप पुनर्संचयित करणे आणि फाइल्स साफ करणे आता मोठ्या लायब्ररीमध्ये अ‍ॅप गोठवत नाही.
• स्थिरता सुधारणा आणि बग निराकरणे.

Captured वापरल्याबद्दल धन्यवाद!"""

OR = """ସଂସ୍କରଣ 4.1 ରେ ନୂଆ କଣ

• ସ୍ପଷ୍ଟ ପ୍ରଗତି: ଦୀର୍ଘ କାର୍ଯ୍ୟ (iCloud ପୁଣି ସିଙ୍କ, ବ୍ୟାକଅପ, ପୁନରୁଦ୍ଧାର, AI ଟେକ୍ସଟ, ସଫା…) ଏବେ କେବେ ଆରମ୍ଭ ଓ କେବେ ଶେଷ ହୁଏ ଜଣାଏ, ଏବଂ ସ୍କ୍ରିନର ତଳେ ଏକ ପ୍ୟାନେଲ ଚାଲୁଥିବା କାର୍ଯ୍ୟ ଦେଖାଏ।
• iCloud ସିଙ୍କ ବନ୍ଦ କିମ୍ବା ରୋକିବା ପୂର୍ବରୁ ବାତିଲ ବଟନ ସହ ନିଶ୍ଚିତକରଣ, କଣ ହେବ ତାହାର ବ୍ୟାଖ୍ୟା ସହ।
• ଅଧିକ ନିର୍ଭରଯୋଗ୍ୟ iCloud ସିଙ୍କ: ସିଙ୍କ ଶୀଘ୍ର ଚାଲୁ-ବନ୍ଦ କଲେ ଫୋଲ୍ଡର ଆଉ ପୁଣି ଦେଖାଯାଏ ନାହିଁ କି ହଜିଯାଏ ନାହିଁ, ଏବଂ iCloud ରେ ନଥିବା ସିଙ୍କ ହୋଇଥିବା ଫୋଲ୍ଡର ସ୍ୱୟଂଚାଳିତ ଭାବେ ପୁଣି ଅପଲୋଡ୍ ହୁଏ।
• “iCloud ସିଙ୍କ ବନ୍ଦ କରନ୍ତୁ” ପରେ, ଆପଣ ଏହି ଡିଭାଇସରେ ଫୋଲ୍ଡର ସିଙ୍କ କିମ୍ବା ପୁଣି ସିଙ୍କ ନକରିବା ପର୍ଯ୍ୟନ୍ତ ଏହା iCloud ରୁ କିଛି ପାଏ ନାହିଁ।
• ବ୍ୟାକଅପ ପୁନରୁଦ୍ଧାର ଓ ଫାଇଲ ସଫା ବଡ଼ ଲାଇବ୍ରେରୀରେ ଆଉ ଆପକୁ ଅଟକାଏ ନାହିଁ।
• ସ୍ଥିରତା ଉନ୍ନତି ଓ ବଗ୍ ସଂଶୋଧନ।

Captured ବ୍ୟବହାର କରିଥିବାରୁ ଧନ୍ୟବାଦ!"""

PA = """ਵਰਜਨ 4.1 ਵਿੱਚ ਨਵਾਂ ਕੀ ਹੈ

• ਸਪਸ਼ਟ ਪ੍ਰਗਤੀ: ਲੰਬੇ ਕਾਰਜ (iCloud ਮੁੜ ਸਿੰਕ, ਬੈਕਅੱਪ, ਬਹਾਲੀ, AI ਟੈਕਸਟ, ਸਫ਼ਾਈ…) ਹੁਣ ਦੱਸਦੇ ਹਨ ਕਿ ਉਹ ਕਦੋਂ ਸ਼ੁਰੂ ਅਤੇ ਕਦੋਂ ਖ਼ਤਮ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਸਕ੍ਰੀਨ ਦੇ ਹੇਠਾਂ ਇੱਕ ਪੈਨਲ ਚੱਲ ਰਹੇ ਕੰਮ ਦਿਖਾਉਂਦਾ ਹੈ।
• iCloud ਸਿੰਕ ਬੰਦ ਕਰਨ ਜਾਂ ਰੋਕਣ ਤੋਂ ਪਹਿਲਾਂ ਰੱਦ ਕਰੋ ਬਟਨ ਨਾਲ ਪੁਸ਼ਟੀ, ਅਤੇ ਇਹ ਵਿਆਖਿਆ ਕਿ ਕੀ ਹੋਵੇਗਾ।
• ਵਧੇਰੇ ਭਰੋਸੇਯੋਗ iCloud ਸਿੰਕ: ਸਿੰਕ ਨੂੰ ਤੇਜ਼ੀ ਨਾਲ ਚਾਲੂ-ਬੰਦ ਕਰਨ 'ਤੇ ਫੋਲਡਰ ਹੁਣ ਮੁੜ ਨਹੀਂ ਦਿਸਦੇ ਜਾਂ ਗ਼ਾਇਬ ਨਹੀਂ ਹੁੰਦੇ, ਅਤੇ iCloud ਤੋਂ ਗ਼ਾਇਬ ਸਿੰਕ ਕੀਤੇ ਫੋਲਡਰ ਆਪਣੇ-ਆਪ ਮੁੜ ਅੱਪਲੋਡ ਹੋ ਜਾਂਦੇ ਹਨ।
• “iCloud ਸਿੰਕ ਬੰਦ ਕਰੋ” ਤੋਂ ਬਾਅਦ, ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਇਸ ਡਿਵਾਈਸ 'ਤੇ ਕੋਈ ਫੋਲਡਰ ਸਿੰਕ ਜਾਂ ਮੁੜ ਸਿੰਕ ਨਹੀਂ ਕਰਦੇ, ਇਸ ਨੂੰ iCloud ਤੋਂ ਕੁਝ ਨਹੀਂ ਮਿਲਦਾ।
• ਬੈਕਅੱਪ ਬਹਾਲ ਕਰਨਾ ਅਤੇ ਫ਼ਾਈਲਾਂ ਸਾਫ਼ ਕਰਨਾ ਹੁਣ ਵੱਡੀਆਂ ਲਾਇਬ੍ਰੇਰੀਆਂ ਵਿੱਚ ਐਪ ਨੂੰ ਨਹੀਂ ਰੋਕਦੇ।
• ਸਥਿਰਤਾ ਸੁਧਾਰ ਅਤੇ ਬੱਗ ਠੀਕ।

Captured ਵਰਤਣ ਲਈ ਧੰਨਵਾਦ!"""

TA = """பதிப்பு 4.1 இல் புதியது

• தெளிவான முன்னேற்றம்: நீண்ட செயல்பாடுகள் (iCloud மீண்டும் ஒத்திசைவு, காப்புப்பிரதி, மீட்டமைப்பு, AI உரை, சுத்தம்…) இப்போது எப்போது தொடங்கி எப்போது முடிகின்றன என்பதைத் தெரிவிக்கின்றன, திரையின் அடியில் உள்ள ஒரு பேனல் நடப்பிலுள்ள பணிகளைக் காட்டுகிறது.
• iCloud ஒத்திசைவை முடக்கும் அல்லது நிறுத்தும் முன் ரத்துசெய் பொத்தானுடன் உறுதிப்படுத்தல், என்ன நடக்கும் என்ற விளக்கத்துடன்.
• நம்பகமான iCloud ஒத்திசைவு: ஒத்திசைவை விரைவாக இயக்கி அணைக்கும்போது கோப்புறைகள் இனி மீண்டும் தோன்றுவதோ மறைவதோ இல்லை, iCloud இல் இல்லாத ஒத்திசைக்கப்பட்ட கோப்புறைகள் தானாக மீண்டும் பதிவேற்றப்படுகின்றன.
• “iCloud ஒத்திசைவை முடக்கு” என்பதற்குப் பிறகு, இந்தச் சாதனத்தில் ஒரு கோப்புறையை ஒத்திசைக்கும் வரை அல்லது மீண்டும் ஒத்திசைக்கும் வரை இது iCloud இலிருந்து எதையும் பெறாது.
• காப்புப்பிரதியை மீட்டமைத்தலும் கோப்புகளைச் சுத்தம் செய்தலும் பெரிய நூலகங்களில் இனி ஆப்ஸை முடக்குவதில்லை.
• நிலைத்தன்மை மேம்பாடுகள் மற்றும் பிழைத் திருத்தங்கள்.

Captured ஐப் பயன்படுத்தியதற்கு நன்றி!"""

TE = """వెర్షన్ 4.1 లో కొత్తది

• స్పష్టమైన పురోగతి: సుదీర్ఘ కార్యకలాపాలు (iCloud మళ్లీ సింక్, బ్యాకప్, పునరుద్ధరణ, AI టెక్స్ట్, శుభ్రపరచడం…) ఇప్పుడు ఎప్పుడు మొదలై ఎప్పుడు ముగుస్తాయో తెలియజేస్తాయి, స్క్రీన్ దిగువన ఉన్న ప్యానెల్ జరుగుతున్న పనులను చూపిస్తుంది.
• iCloud సింక్‌ను నిలిపివేసే లేదా ఆపే ముందు రద్దు చేయి బటన్‌తో నిర్ధారణ, ఏమి జరుగుతుందో వివరణతో.
• మరింత విశ్వసనీయమైన iCloud సింక్: సింక్‌ను త్వరగా ఆన్ మరియు ఆఫ్ చేసినప్పుడు ఫోల్డర్‌లు ఇకపై మళ్లీ కనిపించవు లేదా అదృశ్యం కావు, iCloudలో లేని సింక్ చేసిన ఫోల్డర్‌లు స్వయంచాలకంగా మళ్లీ అప్‌లోడ్ అవుతాయి.
• “iCloud సింక్‌ను నిలిపివేయండి” తర్వాత, మీరు ఈ పరికరంలో ఫోల్డర్‌ను సింక్ చేసే వరకు లేదా మళ్లీ సింక్ చేసే వరకు ఇది iCloud నుండి ఏమీ స్వీకరించదు.
• బ్యాకప్ పునరుద్ధరణ మరియు ఫైల్ శుభ్రపరచడం పెద్ద లైబ్రరీలలో ఇకపై యాప్‌ను నిలిపివేయవు.
• స్థిరత్వ మెరుగుదలలు మరియు బగ్ పరిష్కారాలు.

Captured ఉపయోగించినందుకు ధన్యవాదాలు!"""

TH = """มีอะไรใหม่ในเวอร์ชัน 4.1

• แสดงความคืบหน้าชัดเจน: การทำงานที่ใช้เวลานาน (ซิงค์ iCloud ใหม่ สำรองข้อมูล กู้คืน ข้อความ AI ล้างไฟล์…) จะแจ้งเมื่อเริ่มและเมื่อเสร็จ และมีแผงที่ด้านล่างของหน้าจอแสดงงานที่กำลังดำเนินการ
• ยืนยันพร้อมปุ่มยกเลิกก่อนปิดหรือหยุดการซิงค์ iCloud พร้อมคำอธิบายว่าจะเกิดอะไรขึ้น
• ซิงค์ iCloud เชื่อถือได้มากขึ้น: โฟลเดอร์จะไม่ปรากฏขึ้นใหม่หรือหายไปอีกเมื่อเปิดและปิดการซิงค์อย่างรวดเร็ว และโฟลเดอร์ที่ซิงค์แล้วแต่ไม่มีใน iCloud จะถูกอัปโหลดใหม่โดยอัตโนมัติ
• หลังจาก “ปิดการซิงค์ iCloud” อุปกรณ์นี้จะไม่ได้รับสิ่งใดจาก iCloud จนกว่าคุณจะซิงค์โฟลเดอร์หรือซิงค์ใหม่บนอุปกรณ์นี้
• การกู้คืนข้อมูลสำรองและการล้างไฟล์จะไม่ทำให้แอปค้างอีกเมื่อคลังมีขนาดใหญ่
• ปรับปรุงความเสถียรและแก้ไขข้อบกพร่อง

ขอบคุณที่ใช้ Captured!"""

VI = """Có gì mới trong phiên bản 4.1

• Theo dõi rõ ràng: các thao tác dài (đồng bộ lại iCloud, sao lưu, khôi phục, văn bản AI, dọn dẹp…) giờ cho biết khi nào bắt đầu và khi nào kết thúc, và một bảng ở cuối màn hình liệt kê các tác vụ đang chạy.
• Xác nhận kèm nút Hủy trước khi tắt hoặc dừng đồng bộ iCloud, với giải thích về những gì sẽ xảy ra.
• Đồng bộ iCloud đáng tin cậy hơn: thư mục không còn xuất hiện lại hay biến mất khi bật tắt đồng bộ nhanh, và các thư mục đã đồng bộ nhưng thiếu trên iCloud được tự động tải lên lại.
• Sau khi “Tắt đồng bộ iCloud”, thiết bị này không nhận gì từ iCloud cho đến khi bạn đồng bộ một thư mục hoặc đồng bộ lại trên thiết bị.
• Khôi phục bản sao lưu và dọn dẹp tệp không còn làm treo ứng dụng với thư viện lớn.
• Cải thiện độ ổn định và sửa lỗi.

Cảm ơn bạn đã sử dụng Captured!"""

ID = """Yang baru di versi 4.1

• Kemajuan yang jelas: operasi panjang (sinkronisasi ulang iCloud, cadangan, pemulihan, teks AI, pembersihan…) kini memberi tahu kapan dimulai dan kapan selesai, dan panel di bagian bawah layar menampilkan tugas yang sedang berjalan.
• Konfirmasi dengan tombol Batalkan sebelum menonaktifkan atau menghentikan sinkronisasi iCloud, beserta penjelasan tentang apa yang akan terjadi.
• Sinkronisasi iCloud lebih andal: folder tidak lagi muncul kembali atau menghilang saat sinkronisasi dinyalakan dan dimatikan dengan cepat, dan folder tersinkron yang hilang dari iCloud diunggah ulang secara otomatis.
• Setelah “Nonaktifkan sinkronisasi iCloud”, perangkat ini tidak menerima apa pun dari iCloud hingga Anda menyinkronkan folder atau menyinkronkan ulang di perangkat ini.
• Memulihkan cadangan dan membersihkan file tidak lagi membuat app macet pada perpustakaan besar.
• Peningkatan stabilitas dan perbaikan bug.

Terima kasih telah menggunakan Captured!"""

MS = """Apa yang baharu dalam versi 4.1

• Kemajuan yang jelas: operasi panjang (penyelarasan semula iCloud, sandaran, pemulihan, teks AI, pembersihan…) kini memberitahu bila ia bermula dan berakhir, dan panel di bahagian bawah skrin menyenaraikan tugasan yang sedang berjalan.
• Pengesahan dengan butang Batal sebelum menyahdayakan atau menghentikan penyelarasan iCloud, dengan penjelasan tentang apa yang akan berlaku.
• Penyelarasan iCloud lebih dipercayai: folder tidak lagi muncul semula atau hilang apabila penyelarasan dihidupkan dan dimatikan dengan cepat, dan folder diselaraskan yang tiada dalam iCloud dimuat naik semula secara automatik.
• Selepas “Nyahdayakan penyegerakan iCloud”, peranti ini tidak menerima apa-apa daripada iCloud sehingga anda menyelaraskan folder atau menyelaraskan semula padanya.
• Memulihkan sandaran dan membersihkan fail tidak lagi membekukan apl pada pustaka besar.
• Penambahbaikan kestabilan dan pembetulan pepijat.

Terima kasih kerana menggunakan Captured!"""

CA = """Novetats de la versió 4.1

• Seguiment clar: les operacions llargues (resincronització amb l'iCloud, còpia de seguretat, restauració, text d'IA, neteja…) ara indiquen quan comencen i quan acaben, i un tauler a la part inferior de la pantalla mostra les tasques en curs.
• Confirmació amb un botó Cancel·la abans de desactivar o aturar la sincronització amb l'iCloud, amb una explicació del que passarà.
• Sincronització amb l'iCloud més fiable: les carpetes ja no reapareixen ni desapareixen quan s'activa i es desactiva la sincronització ràpidament, i les carpetes sincronitzades que falten a l'iCloud s'hi tornen a pujar automàticament.
• Després de «Desactiva la sincronització amb l'iCloud», aquest dispositiu no rep res de l'iCloud fins que no hi sincronitzis una carpeta o hi tornis a sincronitzar.
• Restaurar una còpia de seguretat i netejar fitxers ja no bloqueja l'app amb biblioteques grans.
• Millores d'estabilitat i correccions d'errors.

Gràcies per fer servir Captured!"""

JA = """バージョン4.1の新機能

• 進行状況がわかりやすく：時間のかかる操作（iCloudの再同期、バックアップ、復元、AIテキスト、クリーンアップなど）の開始と完了が通知され、画面下部のパネルに実行中のタスクが表示されるようになりました。
• iCloud同期をオフにしたり停止したりする前に、何が起きるかの説明とキャンセルボタン付きの確認を表示します。
• iCloud同期の信頼性が向上：同期をすばやくオン・オフしてもフォルダが再表示されたり消えたりしなくなり、iCloudにない同期済みフォルダは自動的に再アップロードされます。
• 「iCloud同期をオフにする」の後は、このデバイスでフォルダを同期するか再同期するまで、iCloudから何も受信しません。
• 大きなライブラリでも、バックアップの復元やファイルのクリーンアップでAppが固まらなくなりました。
• 安定性の向上とバグ修正。

Capturedをご利用いただきありがとうございます！"""

KO = """버전 4.1의 새로운 기능

• 명확한 진행 상황: 오래 걸리는 작업(iCloud 재동기화, 백업, 복원, AI 텍스트, 정리 등)이 이제 시작과 완료를 알려 주며, 화면 하단 패널에 진행 중인 작업이 표시됩니다.
• iCloud 동기화를 끄거나 중지하기 전에 어떤 일이 일어나는지 설명과 함께 취소 버튼이 있는 확인 창을 표시합니다.
• 더 안정적인 iCloud 동기화: 동기화를 빠르게 켜고 꺼도 폴더가 다시 나타나거나 사라지지 않으며, iCloud에 없는 동기화된 폴더는 자동으로 다시 업로드됩니다.
• ‘iCloud 동기화 끄기’ 이후에는 이 기기에서 폴더를 동기화하거나 다시 동기화할 때까지 iCloud에서 아무것도 받지 않습니다.
• 대용량 보관함에서도 백업 복원과 파일 정리로 앱이 멈추지 않습니다.
• 안정성 개선 및 버그 수정.

Captured를 이용해 주셔서 감사합니다!"""

ZH_HANS = """4.1 版本新功能

• 进度一目了然：耗时操作（iCloud 重新同步、备份、恢复、AI 文本、清理等）现在会提示开始和完成，屏幕底部的面板会列出正在进行的任务。
• 停用或停止 iCloud 同步前会显示确认窗口，说明将发生的情况并提供取消按钮。
• iCloud 同步更可靠：快速开关同步时文件夹不再重新出现或消失，iCloud 中缺失的已同步文件夹会自动重新上传。
• 执行“停用 iCloud 同步”后，在此设备上同步文件夹或重新同步之前，它不会从 iCloud 接收任何内容。
• 资料库较大时，恢复备份和清理文件不再导致 App 卡住。
• 稳定性改进和错误修复。

感谢你使用 Captured！"""

ZH_HANT = """4.1 版本新功能

• 進度一目瞭然：耗時操作（iCloud 重新同步、備份、回復、AI 文字、清理等）現在會提示開始與完成，螢幕底部的面板會列出進行中的工作。
• 停用或停止 iCloud 同步前會顯示確認視窗，說明將發生的情況並提供取消按鈕。
• iCloud 同步更可靠：快速開關同步時資料夾不再重新出現或消失，iCloud 中缺少的已同步資料夾會自動重新上傳。
• 執行「停用 iCloud 同步」後，在此裝置上同步資料夾或重新同步之前，它不會從 iCloud 接收任何內容。
• 資料庫較大時，回復備份與清理檔案不再導致 App 卡住。
• 穩定性改進與錯誤修正。

感謝你使用 Captured！"""

# Map each App Store Connect locale code → its release-notes text.
WHATS_NEW = {
    "ar-SA": AR, "bn-BD": BN, "ca": CA, "cs": CS, "da": DA, "de-DE": DE,
    "el": EL, "en-AU": EN, "en-CA": EN, "en-GB": EN, "en-US": EN,
    "es-ES": ES, "es-MX": ES, "fi": FI, "fr-CA": FR, "fr-FR": FR,
    "gu-IN": GU, "he": HE, "hi": HI, "hr": HR, "hu": HU, "id": ID,
    "it": IT, "ja": JA, "kn-IN": KN, "ko": KO, "ml-IN": ML, "mr-IN": MR,
    "ms": MS, "nl-NL": NL, "no": NO, "or-IN": OR, "pa-IN": PA, "pl": PL,
    "pt-BR": PT_BR, "pt-PT": PT_PT, "ro": RO, "ru": RU, "sk": SK,
    "sl-SI": SL, "sv": SV, "ta-IN": TA, "te-IN": TE, "th": TH, "tr": TR,
    "uk": UK, "ur-PK": UR, "vi": VI, "zh-Hans": ZH_HANS, "zh-Hant": ZH_HANT,
}

doc = {
    "appId": "6763560506",
    "versionString": "4.1",
    "platform": "IOS",
    "localizations": {
        code: {"promotionalText": None, "description": None,
               "keywords": None, "whatsNew": text}
        for code, text in WHATS_NEW.items()
    },
}

# Length sanity check (Apple limit: 4000).
over = [(c, len(t)) for c, t in WHATS_NEW.items() if len(t) > 4000]
assert not over, f"Over 4000 chars: {over}"
print(f"{len(WHATS_NEW)} locales, max len = {max(len(t) for t in WHATS_NEW.values())} chars")

with open("appstore-4.1-whatsnew.json", "w", encoding="utf-8") as fh:
    json.dump(doc, fh, ensure_ascii=False, indent=2)
    fh.write("\n")
print("Wrote appstore-4.1-whatsnew.json")
