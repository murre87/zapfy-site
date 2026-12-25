# Zapfy – integritetspolicy / Privacy policy

Senast uppdaterad / Last updated: 2026-12-25

Gäller appen Zapfy på telefon och surfplatta och TV-appen Zapfy TV. / Covers the Zapfy app on phones and tablets and the TV app Zapfy TV.

## Svenska

**Kort sagt: Zapfy har inga egna konton och ingen reklam. Felsökningsloggar är helt frivilliga (se Diagnostik). För att förhindra att den 30-dagars gratis provperioden nollställs vid ominstallation skickar appen en anonym, enkelriktad kryptografisk hash (SHA-256) av ett installationsbundet enhets-id till vår server — utan namn, konto eller IP-lagring. Loggar du in med Google sparas din visningshistorik i din egen Google Drive, inte hos oss.**

### Personuppgiftsansvarig
Take Mountain Invest AB (utvecklarnamn ProfitAlgos), org.nr 559491-8251, Sjöhultsvägen 13, 562 41 Taberg, Sverige. E-post info@profitalgos.com, webbplats https://profitalgos.com/.

### Vad som sparas på din telefon
Allt nedan ligger bara i appens privata lagring på din enhet och lämnar den inte utan att du ber om det:
- adress, användarnamn och lösenord till de tjänster (spellistor/portaler) du själv lägger till,
- kanal-, film- och serielistor och programguide som hämtas från dina tjänster,
- favoriter, dolda kanaler, var du slutade titta, nedladdade filmer och avsnitt,
- dina inställningar.

Du kan själv göra en säkerhetskopia till en fil du väljer. Om du slår på "Automatisk säkerhetskopia (Google)"
sparar Android en kopia i ditt Google-konto, krypterad med skärmlåset, som bara kan återställas till din egen enhet.

### Synka med Google (valfritt)
Om du loggar in med Google (första gången appen startar eller under Inställningar → Synka med Google)
sparar Zapfy filer i en dold appmapp i **din egen Google Drive**. En fil innehåller var du slutade titta,
favoriter, dolda kanaler och kategorier, profilnamn, startdatum för provperioden och, om du vill, dina inställningar (utseende, språk,
spelar- och nedladdningsval och din egen TMDB-nyckel). Filmer och kanaler lagras där som koder (hashvärden).
Om "Synka även leverantörer" är på (förvalt) sparas också dina tjänster med inloggning, tv-guider och
inställningar i en andra fil, krypterad med AES-256-GCM, så att en ny enhet där du loggar in blir klar direkt.
Stänger du av valet tas filen bort. Zapfy får bara behörighet till sin egen
dolda mapp, inte till dina övriga filer, och visar din e-postadress och ditt namn från Google i appen.
Utvecklaren tar aldrig emot eller ser den här datan. Google lagrar den enligt Googles integritetspolicy. Du
loggar ut och raderar filen i appen ("Radera synkad data hos Google"), eller tar bort Zapfys åtkomst under
myaccount.google.com → Säkerhet → Appar från tredje part.

### Vart appen skickar trafik
- **Dina egna tjänster** som du lagt till: för att hämta listor, guide och video. Inloggningen skickas till
  tjänsten på det sätt tjänsten kräver.
- **The Movie Database (TMDB)**: titel och år på filmer/serier för att visa topplistor, bilder och
  beskrivningar, med den TMDB-nyckel du själv lagt in. Inga personuppgifter skickas. TMDB:s egen integritetspolicy gäller där.
- **Chromecast/enheter i ditt hemnätverk**: bara när du själv castar. Castar du till Zapfy TV skickar telefonen
  videons adress (som kan innehålla din inloggning hos tjänsten), titel, bild och dina språkval till TV:n.
- **Programguider (XMLTV) du väljer att slå på**: själva nedladdningen av guiden.
- **Fria kanaler (iptv-org)**: bara om du slår på Fria kanaler. Appen hämtar då den öppna kanallistan från
  `iptv-org.github.io` (GitHub) och videon direkt från respektive kanal. Inga personuppgifter skickas.
- **Sport (spelscheman)**: bara om du följer lag under Sport. Appen hämtar då öppna spelscheman från ESPN
  (`site.web.api.espn.com`), shl.se och openfootball (`raw.githubusercontent.com`, GitHub). Vilka lag du följer
  sparas bara i telefonen och skickas inte; kanalen letas upp i din egen guide på telefonen. Inga personuppgifter skickas.
- **Provperiodskontroll (`energywizzard.profitalgos.com`)**: en anonym, saltad SHA-256-hash av Androids app-specifika enhets-id samt tidpunkten då den 30-dagars provperioden startade, enbart för att förhindra upprepade provperioder vid ominstallation. Ingen IP-adress, e-postadress, enhetsmodell eller användardata lagras för detta.
- **Premium på högst 5 enheter (`energywizzard.profitalgos.com`)**: bara om du köpt Premium, eller lånar det av en telefon som har köpt det. Appen skickar köpets kvittokod från Google Play, samma anonyma enhetshash som i provperiodskontrollen och enhetens modellnamn (till exempel "Pixel 9"), så att ett köp gäller på högst fem enheter och du kan ta bort en enhet ur listan. Servern kontrollerar kvittokoden mot Google Play och sparar bara en enkelriktad hash av den, enhetshashen, modellnamnet och när enheten senast användes. En enhet som inte använts på 60 dagar raderas. Inget namn, ingen e-post och inga betaluppgifter skickas eller sparas.
- **Google Play**: köp i appen hanteras helt av Google Play. Zapfy ser aldrig dina betaluppgifter.
- **Google Drive** (`googleapis.com`): bara om du loggat in med Google, se Synka med Google.

### Zapfy TV
Zapfy TV på Google TV/Android TV samlar inte in några uppgifter och skickar ingenting till oss. Appen sparar
inget och har ingen inloggning. Den tar bara emot det telefonen castar och hämtar videon direkt från din tjänst.
Medan du castar skickar Zapfy TV en kort teknisk logg (t.ex. vilken film som startade, bildformat och fel) till
telefonen i ditt hemnätverk. Telefonen lägger den i sin egen felsökningslogg, med samma maskning, och den skickas
till oss bara om du har slagit på Diagnostik i telefonappen.

### AI-guiden och kraschrapportering (Google Firebase)

AI-guiden (Google Firebase AI): bara om du själv ställer en fråga och först godkänt förklaringen i appen. Med varje fråga skickas din fråga, datum och klockslag och sammanhang ur din Zapfy (matchande titlar, kommande sportmatcher, tv-program med kanalnamn och tider; vid "visa fler" även tidigare förslag). Leverantörsinloggning och strömadresser skickas aldrig. Samtycket kan återkallas i Inställningar.

Kraschrapportering (Google Firebase Crashlytics): om appen kraschar skickas stackspår, appversion, enhetsmodell, Android-version och en installationsidentifierare till Google så felet kan rättas. Leverantörsinloggning och strömadresser bifogas aldrig.

Röst-sök använder systemets taligenkännare; Zapfy spelar inte in eller sparar ljud.

### Diagnostik (av som standard, du väljer själv att slå på)
Om du slår på "Skicka statistik för utvärdering" skickar Zapfy appens felsökningslogg till utvecklarens server (`energywizzard.profitalgos.com`):
loggrader, appversion, telefonmodell, Android-version och ett slumpat enhets-id på 8 tecken. Id:t är
pseudonymt: det innehåller inget namn eller hårdvaru-id, men det knyter ihop loggar från samma installation.
Servern ser också din IP-adress när loggen tas emot. Lösenord, nycklar, användarnamn i adresser och
MAC-adresser tas bort innan något skrivs. Syftet är att utvärdera appen och hitta och rätta fel; den rättsliga grunden är
ditt samtycke, som du när som helst kan dra tillbaka genom att stänga av funktionen.
Loggar sparas i 14 dagar på utvecklarens egen server inom EU och delas inte med någon. Du slår på eller av det under
Inställningar → Om → Diagnostik, och knappen "Radera mina uppladdade loggar" tar bort det som redan skickats.

### Rapportera fel och förslag (bara när du själv skickar)
Under Inställningar → Rapportera fel eller föreslå kan du skicka ett meddelande till utvecklaren. Det som skickas
är det du skriver (rubrik och beskrivning), de skärmdumpar du väljer, appens felsökningslogg
om du kryssar i det, samt appversion, telefonmodell, Android-version och det slumpade enhets-id:t. Bilderna görs om
till JPEG i telefonen, vilket tar bort platsuppgifter. Allt tas emot av utvecklarens server (`energywizzard.profitalgos.com`), där bilder och logg
sparas. Rubrik, beskrivning, appversion, telefonmodell och enhets-id läggs in som ett ärende i utvecklarens privata ärendelista hos GitHub (Microsoft),
som bara utvecklaren kan se; bilder och logg länkas dit men ligger kvar på utvecklarens server. Syftet är att rätta fel
och planera förbättringar; den rättsliga grunden är ditt samtycke genom att du själv skickar. Meddelanden sparas så länge
ärendet behövs och raderas på begäran (mejla info@profitalgos.com med ditt enhets-id eller referensen du fick).

### Barn
Zapfy riktar sig inte till barn och samlar inte in uppgifter om någon.

### Radera dina uppgifter
Avinstallera appen eller rensa appens data i Android-inställningarna. Synkad data i Google Drive raderar du
med "Radera synkad data hos Google" i appen. Det som skickats som diagnostik
raderar du med knappen "Radera mina uppladdade loggar" (Inställningar → Om → Diagnostik) eller genom att
mejla supporten med ditt enhets-id; annars raderas det automatiskt efter 14 dagar.

### Dina rättigheter
Du har rätt att få veta vad som finns sparat, få det rättat eller raderat och att klaga hos
Integritetsskyddsmyndigheten (imy.se). Mejla info@profitalgos.com med ditt enhets-id (visas under
Om → Diagnostik).

### Kontakt
info@profitalgos.com

## English

**In short: Zapfy has no accounts of its own and no ads. Troubleshooting logs are completely optional (see Diagnostics). To prevent the 30-day free trial from resetting on reinstall, the app sends an anonymous, one-way cryptographic hash (SHA-256) of an app-scoped device identifier to our server — with no name, account or IP stored. If you sign in with Google, your watch history is kept in your own Google Drive, not with us.**

**Controller:** Take Mountain Invest AB (developer name ProfitAlgos), reg. no. 559491-8251, Sjöhultsvägen 13, 562 41 Taberg, Sweden. Email info@profitalgos.com, website https://profitalgos.com/.

**Stored on your device only:** the addresses, usernames and passwords of the services you add yourself;
the channel, movie, series and guide data fetched from them; favourites, hidden channels, resume positions,
downloads and settings. If you turn on "Automatic backup (Google)", Android keeps a copy in your Google account,
encrypted with your screen lock, that can only be restored to your own device.

**Sync with Google (optional):** if you sign in with Google (Settings → Sync with Google, or the last first-run
step), Zapfy keeps files in a hidden app folder in **your own Google Drive**: resume positions, favourites,
hidden channels and categories, profile names, the start date of your free trial and, if you want, your settings (appearance, languages, player
and download choices and your own TMDB key). Films and channels are stored there as codes (hashes). With "Sync
services too" on (the default), your services with their logins, TV guides and settings are kept in a second
file, encrypted with AES-256-GCM, so a new device you sign in on is set up straight away. Turning it off removes
that file. Zapfy can only access its own hidden folder, not your other files,
and shows your Google email and name in the app. The developer never receives or sees this data; Google stores
it under Google's privacy policy. Sign out and delete the file in the app ("Delete synced data from Google"), or
remove Zapfy's access at myaccount.google.com → Security → Third-party apps.

**Where the app connects:** your own services (to fetch lists, guide and video, sending your login as the
service requires); The Movie Database (TMDB) with a title and year for charts, artwork and synopses, using
the TMDB key you added yourself, no personal data; Chromecast and devices on your home network only when you cast (casting to Zapfy TV sends the video address, which can contain your login with the service, plus title, artwork and your language choices to the TV); guide (XMLTV) feeds you turn
on; the open iptv-org channel list (`iptv-org.github.io`, GitHub) and the channels' own streams, only if you turn on Free channels, no personal data; open sports schedules from ESPN (`site.web.api.espn.com`), shl.se and openfootball (`raw.githubusercontent.com`, GitHub), only if you follow teams under Sport (the teams you follow stay on the phone and the channel is found in your own guide on the phone), no personal data; trial check (`energywizzard.profitalgos.com`) with an anonymous salted SHA-256 hash of Android's app-scoped device id and the start timestamp of the 30-day free trial solely to prevent repeated trials on reinstall (no IP address, email, device model or user data is stored); Premium on up to 5 devices (`energywizzard.profitalgos.com`), only if you bought Premium or borrow it from a phone that did: the app sends the purchase's receipt code from Google Play, the same anonymous device hash as the trial check and the device's model name (for example "Pixel 9"), so that one purchase covers at most five devices and you can remove a device from the list. The server checks the receipt code with Google Play and stores only a one-way hash of it, the device hash, the model name and when the device was last used. A device unused for 60 days is deleted. No name, email or payment details are sent or stored; Google Play for in-app purchases, handled entirely by Google; Google Drive (`googleapis.com`) only if you
signed in with Google.

**Zapfy TV:** Zapfy TV on Google TV/Android TV collects no data and sends nothing to us. It stores nothing and has no sign-in; it only receives what the phone casts and fetches the video straight from your service. While you cast, Zapfy TV sends a short technical log (such as which video started, the picture format and errors) to the phone on your home network. The phone adds it to its own troubleshooting log, masked the same way, and it only reaches us if you turned on Diagnostics in the phone app.

**AI guide and crash reporting (Google Firebase):** AI guide (Google Firebase AI): only if you ask the AI guide a question and first accepted the in-app explanation. Your question, the date and time, and context from your Zapfy (matching library titles, upcoming sport fixtures and TV programmes with channel names and times; on "show more" also your previous suggestions) are sent with every question. Provider logins and stream addresses are never sent. Consent can be withdrawn in Settings. Crash reporting (Google Firebase Crashlytics): if the app crashes, a crash report with stack trace, app version, device model, Android version and an installation identifier is sent to Google so the fault can be found and fixed. Provider logins and stream addresses are never attached. Voice search uses the system speech recogniser; Zapfy does not record or store audio.

**Diagnostics (off by default, you choose to turn it on):** If you turn on "Send statistics for evaluation purposes", Zapfy sends its troubleshooting log to the
developer's server (`energywizzard.profitalgos.com`): log lines, app version, phone model, Android version and
a random 8-character device id. The id is pseudonymous: it holds no name or hardware id, but it links logs
from the same installation. The server also sees your IP address when it receives a log. Passwords, keys,
usernames in URLs and MAC addresses are removed before anything is written. Purpose: evaluating the app and finding and fixing bugs;
legal basis: your consent, which you can withdraw at any time by turning it off.
Logs are kept for 14 days on the developer's own server in the EU and are not shared with anyone.
Turn it on or off in Settings → About → Diagnostics; "Delete my uploaded logs" removes what was already sent.

**Reporting problems and suggestions (only when you send one):** In Settings → Report a problem or suggest you can send
a message to the developer. It contains what you write (title and description), the
screenshots you pick, the troubleshooting log if you tick that box, plus app version, phone model, Android version and
the random device id. Pictures are re-encoded as JPEG on the phone, which removes location data. Everything is received by the
developer's server (`energywizzard.profitalgos.com`), where pictures and log are stored. Title, description, app version, phone model and device id become an issue in the
developer's private issue list on GitHub (Microsoft), visible only to the developer; pictures and log are linked from
there but stay on the developer's server. Purpose: fixing bugs and planning improvements; legal basis: your consent by sending
it. Messages are kept as long as the issue needs them and deleted on request (email info@profitalgos.com with your device id or the
reference you got).

**Children:** Zapfy is not directed at children and collects no data from anyone.

**Deleting your data:** uninstall the app or clear its storage. Synced data in Google Drive is removed with
"Delete synced data from Google" in the app. Diagnostics already sent can be deleted with
"Delete my uploaded logs" (Settings → About → Diagnostics) or by emailing support with your device id;
otherwise they are deleted automatically after 14 days.

**Your rights:** you can ask what is stored, have it corrected or deleted, and complain to your data
protection authority. Email info@profitalgos.com with your device id (shown under About → Diagnostics).

**Contact:** info@profitalgos.com
