# Zapfy – integritetspolicy / Privacy policy

Senast uppdaterad / Last updated: 2026-11-30

## Svenska

**Kort sagt: Zapfy har inga egna konton och ingen reklam. Det enda som skickas till utvecklaren är
felsökningsloggen (se Diagnostik), och du kan stänga av den. Loggar du in med Google sparas din
visningshistorik i din egen Google Drive, inte hos oss.**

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
favoriter, dolda kanaler och kategorier, profilnamn och, om du vill, dina inställningar (utseende, språk,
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
- **Chromecast/enheter i ditt hemnätverk**: bara när du själv castar.
- **Programguider (XMLTV) du väljer att slå på**: själva nedladdningen av guiden.
- **Fria kanaler (iptv-org)**: bara om du slår på Fria kanaler. Appen hämtar då den öppna kanallistan från
  `iptv-org.github.io` (GitHub) och videon direkt från respektive kanal. Inga personuppgifter skickas.
- **Google Play**: köp i appen hanteras helt av Google Play. Zapfy ser aldrig dina betaluppgifter.
- **Google Drive** (`googleapis.com`): bara om du loggat in med Google, se Synka med Google.

### Diagnostik (av som standard, du väljer själv att slå på)
Om du slår på "Skicka statistik för utvärdering" skickar Zapfy appens felsökningslogg till utvecklarens server (`energywizzard.profitalgos.com`):
loggrader, appversion, telefonmodell, Android-version och ett slumpat enhets-id på 8 tecken. Id:t är
pseudonymt: det innehåller inget namn eller hårdvaru-id, men det knyter ihop loggar från samma installation.
Servern ser också din IP-adress när loggen tas emot. Lösenord, nycklar, användarnamn i adresser och
MAC-adresser tas bort innan något skrivs. Syftet är att utvärdera appen och hitta och rätta fel; den rättsliga grunden är
ditt samtycke, som du när som helst kan dra tillbaka genom att stänga av funktionen.
Loggar sparas i 14 dagar på utvecklarens egen server inom EU och delas inte med någon. Du slår på eller av det under
Inställningar → Om → Diagnostik, och knappen "Radera mina uppladdade loggar" tar bort det som redan skickats.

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

**In short: Zapfy has no accounts of its own and no ads. The only thing sent to the developer is the
troubleshooting log (see Diagnostics), and you can turn it off. If you sign in with Google, your watch
history is kept in your own Google Drive, not with us.**

**Controller:** Take Mountain Invest AB (developer name ProfitAlgos), reg. no. 559491-8251, Sjöhultsvägen 13, 562 41 Taberg, Sweden. Email info@profitalgos.com, website https://profitalgos.com/.

**Stored on your device only:** the addresses, usernames and passwords of the services you add yourself;
the channel, movie, series and guide data fetched from them; favourites, hidden channels, resume positions,
downloads and settings. If you turn on "Automatic backup (Google)", Android keeps a copy in your Google account,
encrypted with your screen lock, that can only be restored to your own device.

**Sync with Google (optional):** if you sign in with Google (Settings → Sync with Google, or the last first-run
step), Zapfy keeps files in a hidden app folder in **your own Google Drive**: resume positions, favourites,
hidden channels and categories, profile names and, if you want, your settings (appearance, languages, player
and download choices and your own TMDB key). Films and channels are stored there as codes (hashes). With "Sync
services too" on (the default), your services with their logins, TV guides and settings are kept in a second
file, encrypted with AES-256-GCM, so a new device you sign in on is set up straight away. Turning it off removes
that file. Zapfy can only access its own hidden folder, not your other files,
and shows your Google email and name in the app. The developer never receives or sees this data; Google stores
it under Google's privacy policy. Sign out and delete the file in the app ("Delete synced data from Google"), or
remove Zapfy's access at myaccount.google.com → Security → Third-party apps.

**Where the app connects:** your own services (to fetch lists, guide and video, sending your login as the
service requires); The Movie Database (TMDB) with a title and year for charts, artwork and synopses, using
the TMDB key you added yourself, no personal data; Chromecast and devices on your home network only when you cast; guide (XMLTV) feeds you turn
on; the open iptv-org channel list (`iptv-org.github.io`, GitHub) and the channels' own streams, only if you turn on Free channels, no personal data; Google Play for in-app purchases, handled entirely by Google; Google Drive (`googleapis.com`) only if you
signed in with Google.

**Diagnostics (off by default, you choose to turn it on):** If you turn on "Send statistics for evaluation purposes", Zapfy sends its troubleshooting log to the
developer's server (`energywizzard.profitalgos.com`): log lines, app version, phone model, Android version and
a random 8-character device id. The id is pseudonymous: it holds no name or hardware id, but it links logs
from the same installation. The server also sees your IP address when it receives a log. Passwords, keys,
usernames in URLs and MAC addresses are removed before anything is written. Purpose: evaluating the app and finding and fixing bugs;
legal basis: your consent, which you can withdraw at any time by turning it off.
Logs are kept for 14 days on the developer's own server in the EU and are not shared with anyone.
Turn it on or off in Settings → About → Diagnostics; "Delete my uploaded logs" removes what was already sent.

**Children:** Zapfy is not directed at children and collects no data from anyone.

**Deleting your data:** uninstall the app or clear its storage. Synced data in Google Drive is removed with
"Delete synced data from Google" in the app. Diagnostics already sent can be deleted with
"Delete my uploaded logs" (Settings → About → Diagnostics) or by emailing support with your device id;
otherwise they are deleted automatically after 14 days.

**Your rights:** you can ask what is stored, have it corrected or deleted, and complain to your data
protection authority. Email info@profitalgos.com with your device id (shown under About → Diagnostics).

**Contact:** info@profitalgos.com
