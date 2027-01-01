#!/usr/bin/env python3
# Zapfy website generator. Copyright (c) 2026 ProfitAlgos. All rights reserved.
# Writes index.html (Swedish) and en/index.html (English) from one template.
# Run from the repository root: python3 tools/build.py
import html, json, os

SITE = "https://murre87.github.io/zapfy-site/"
PLAY = "https://play.google.com/store/apps/details?id=app.zapfy"
APK = "https://github.com/murre87/zapfy-site/releases/latest/download/zapfy.apk"
MAIL = "info@profitalgos.com"
DISCORD = "https://discord.gg/rMNmxD6GUQ"

T = {
"sv": dict(
  lang="sv", other="en", other_label="English", other_href="../", root="../",
  title="Zapfy: IPTV Player – för TV och mobil",
  desc="Zapfy gör IPTV-tjänsten du redan har till en snygg app: tv-guide, filmer och serier, Chromecast och offline. För telefon, surfplatta och Android TV.",
  nav=["Funktioner", "Premium", "Frågor", "Ladda ner"],
  dl_btn="Ladda ner APK", dl_meta="Gratis · Android 7.0+ · v0.255.330",
  soon_small="Kommer snart till", soon_big="Google Play",
  dl_kicker="Ladda ner", dl_h="Installera Zapfy i dag.",
  dl_p="Zapfy: IPTV Player finns på Google Play för Android TV, telefon och surfplatta. Samsung TV (Tizen) finns, butiksversion på väg. Gratisversionen räcker långt, Premium låser upp allt.",
  dl_steps=[("Ladda ner APK-filen", "Tryck på knappen på din Android-telefon, surfplatta eller tv."),
            ("Tillåt installation", "Android frågar en gång om webbläsaren får installera appar. Svara Tillåt."),
            ("Öppna och lägg till din tjänst", "Lägg in din Xtream-inloggning, M3U-länk eller Stalker-portal.")],
  dl_update="Uppdateringar sköts i appen: när det finns en ny version får du en fråga och kan uppdatera direkt, utan att gå hit igen.",
  fb_h="Har du en idé?",
  fb_p="Berätta vad som skulle göra Zapfy bättre. Skicka det från appens inställningar eller direkt här.",
  fb_btn="Skicka ett förslag", fb_subject="Zapfy förslag",
  fbp_title="Föreslå en förbättring – Zapfy", fbp_h="Föreslå en förbättring",
  fbp_p="Vad saknar du, vad stör dig, vad skulle göra Zapfy bättre? Vi läser allt.",
  fbp_kind="Vad gäller det?", fbp_kinds=["Idé eller önskemål", "Något fungerar inte", "Övrigt"],
  fbp_msg="Ditt förslag", fbp_msg_ph="Till exempel: jag vill kunna sortera kanaler efter nummer.",
  fbp_ver="Appversion (om du vet)", fbp_send="Öppna mejl och skicka",
  fbp_note="Knappen öppnar ditt mejlprogram med texten ifylld, så ser du exakt vad som skickas innan du trycker Skicka. Det går också bra att mejla direkt till",
  fbp_empty="Skriv några ord först.", fbp_back="Till startsidan",
  get="Ladda ner",
  h1="Din IPTV,<br>snyggt samlad.",
  lead="Live-tv med en riktig tv-guide, filmer och serier med stora bilder, Chromecast och nedladdning för offline. Allt från tjänsten du redan betalar för.",
  play_small="Ladda ned på", play_big="Google Play",
  more="Se vad den kan",
  hero_note="Finns på Google Play · Android TV, telefon och surfplatta · Samsung TV (Tizen) finns",
  works="Fungerar med",
  formats=["Xtream API", "M3U-länk eller fil", "Stalker-portaler", "XMLTV-guider", "Chromecast", "Google TV"],
  f=[
    ("Allt på ett ställe", "Hem samlar det du faktiskt tittar på.",
     "Fortsätt titta, senaste kanaler, favoriter och nya filmer och serier på en enda skärm. Sökningen letar i alla kanaler, filmer och serier samtidigt, i alla dina tjänster.",
     ["Veckans topp 10 från TMDB, matchad mot det din tjänst faktiskt har", "Sök i alla tjänster på en gång", "Fortsätt där du slutade, även på en annan enhet"],
     "01b_home_top10"),
    ("Tv-guide", "En tv-guide som går att förstå.",
     "Se vad som går nu och sedan på varje kanal, bläddra framåt i tiden och zappa med ett tryck. En kanalbanner visar vad du hamnat på.",
     ["Nu och sedan på alla kanaler", "Favoriter, egna grupper, dolda och omdöpta kanaler", "Byter själv till en annan kopia när en ström hackar"],
     "08_live_guide"),
    ("Filmer och serier", "Filmer och serier som ser ut som de ska.",
     "Stora bilder, betyg, skådespelare och handling på ditt språk. Serier visar säsonger och avsnitt, och knappen Fortsätt vet exakt vilket avsnitt du är på och hur mycket som är kvar.",
     ["Handling översatt till ditt språk", "Nästa avsnitt startar automatiskt", "Välj ljudspråk och undertexter före start"],
     "05_series_detail"),
  ],
  off_kicker="Offline",
  off_h="Ladda ner en hel säsong. Titta var som helst.",
  off_p="Välj kvalitet innan du laddar ner. Mindre filer betyder att hela säsongen får plats i mobilen inför flyget, stugan eller tåget.",
  q=[("Original", "Som leverantören har filen"), ("1080p", "Full HD"), ("720p", "Ungefär hälften så stor"), ("360p", "Minst, för små skärmar")],
  off_list=["Fortsätter själv efter avbrott och omstart", "Kan vänta på wifi innan den laddar ner", "Undertexter följer med", "Nedladdat blir huvudvyn när du är utan nät"],
  cast_h="Casta till tv:n med ett tryck.",
  cast_p="Skicka live-tv, filmer och serier till Chromecast och Google TV. Undertexterna följer med, och telefonen blir fjärrkontroll.",
  cast_tv="Har du Google TV eller Android TV? Installera appen Zapfy TV på tv:n. Då spelar tv:n själv det du castar från telefonen: jämnare uppspelning, undertexter direkt ur filmen och telefonen blir ledig.",
  big_h="Lika hemma på den stora skärmen.",
  big_p="På surfplatta och Android TV får tv-guiden en förhandsvisning och plats för fler kanaler på en gång.",
  priv_kicker="Integritet",
  priv_h="Dina inloggningar stannar i telefonen.",
  priv=[
    ("Konto om du vill", "Zapfy-konto med e-postkod, Google, Apple, Microsoft eller Samsung synkar tjänster, grupper, favoriter och sport mellan TV och mobil. Premium följer kontot."),
    ("Ingen reklam", "Inga annonser och ingen spårning för reklam. Besök på webbplatsen mäts med Google Analytics (annonsanpassning av)."),
    ("Krypterad synk", "Din setup sparas krypterat. Tjänsteuppgifter och lösenord hamnar aldrig i kraschdata."),
    ("Kraschinsamling med avstängning", "Kraschrapporter hjälper oss fixa fel och är på som standard. Stäng av i inställningar när du vill."),
  ],
  tiz_kicker="Samsung TV",
  tiz_h="Zapfy finns för Samsung TV (Tizen).",
  tiz_p="Samma Zapfy, samma konto och synk som på Android: tjänster, grupper, favoriter och sport följer med till tv:n. Appen finns, men den ligger inte i Samsung-butiken än. Tills vidare installeras den med Developer Mode och sdb från en dator, så det är för dig som är bekväm med det.",
  tiz_steps=[("Slå på Developer Mode", "På tv:n: Appar, tryck 12345 på fjärrkontrollen, slå på Developer Mode och ange datorns IP-adress. Tv:n startar om."),
            ("Installera med sdb", "På datorn: sdb connect till tv:ns IP-adress och installera Zapfy-paketet (.wgt) med sdb. Inget Samsung-konto eller butiksköp behövs."),
            ("Logga in med Zapfy-kontot", "Öppna Zapfy på tv:n och logga in med samma konto som på mobilen. Tjänster och inställningar synkas krypterat.")],
  tiz_prem="Premium köps på webben eller i Android-appen och låses upp på tv:n via ditt Zapfy-konto. Ingen betalning i Samsung-appen.",
  tiz_dl="Ladda ner ZapfyTizen.wgt (2.0.136, 1,6 MB)",
  tiz_note="* Samsung-butiken är på väg. Developer Mode-installation är på egen risk och kan behöva göras om efter tv-uppdateringar.",
  prem_kicker="Gratis och Premium",
  prem_h="Börja gratis. Lås upp allt när du vill.",
  prem_p="Premium kostar 69 kr per år eller 249 kr för alltid, köps på webben eller i Google Play och gäller på upp till 5 enheter. Gratis: live-tv, tablå, filmer och serier, sök och favoriter, en tjänst. Premium: catchup, dölja grupper och kanaler, sortering, egna grupper, flera tjänster, Chromecast och nedladdning.",
  free="Gratis", prem="Premium",
  buy_year='Köp Premium – 69 kr/år', buy_life='Köp Lifetime – 249 kr', buy_note='Köpet kopplas till ditt Zapfy-konto och låser upp Premium på upp till 5 enheter. Logga in på köpsidan först.',
  rows=[("Live-tv, tv-guide, filmer och serier", 1, 1), ("Sök, favoriter och topplistor", 1, 1), ("En tjänst, bild-i-bild och minispelare", 1, 1),
        ("Catchup – se program i efterhand", 0, 1), ("Dölja grupper och kanaler, sortering, egna grupper", 0, 1), ("Flera tjänster samtidigt", 0, 1), ("Casta till Chromecast och Google TV", 0, 1), ("Ladda ner och titta offline", 0, 1)],
  yes="Ingår", no="Ingår inte",
  faq_h="Vanliga frågor",
  faq=[
    ("Ingår det kanaler eller filmer?", "Nej. Zapfy är en spelare. Du behöver ett eget konto hos en leverantör du har rätt att använda, och lägger till det i appen med Xtream-inloggning, M3U-länk eller fil, eller Stalker-portal."),
    ("Vilka enheter fungerar den på?", "Android TV, telefoner och surfplattor med Android 7.0 eller senare. Samsung TV med Tizen finns, installeras tills vidare med Developer Mode, samma konto och synk."),
    ("Varför ska jag lägga in en TMDB-nyckel?", "Topplistor, bilder och handling på ditt språk kommer från TMDB. Nyckeln är gratis och tar ett par minuter att skaffa, appen visar hur. Utan den fungerar allt annat som vanligt."),
    ("Vad händer med mina inloggningar?", "De sparas bara i appen på din enhet. Om du slår på synk med Google och väljer att synka leverantörer sparas de krypterade i din egen Google Drive, aldrig hos oss."),
    ("Hur uppdateras appen?", "Appen kollar själv efter nya versioner. När en finns får du en fråga i appen och kan uppdatera med ett tryck."),
    ("Kan jag byta till Google Play-versionen sen?", "Ja. Avinstallera den här versionen och installera från Google Play. Loggar du in med Google följer tjänster, favoriter och Fortsätt titta med."),
    ("Fungerar nedladdning med alla tjänster?", "Det fungerar med filmer och serier som tjänsten låter dig spela. Live-tv kan inte laddas ner. Vissa leverantörer begränsar farten eller antalet anslutningar."),
  ],
  cta_h="Gör din IPTV snygg i kväll.",
  cta_p="Gratis på Google Play. Premium 69 kr/år eller 249 kr för alltid.",
  foot_privacy="Integritetspolicy", foot_contact="Kontakt", foot_discord="Gå med i vår Discord",
 foot_note="Google Play och Chromecast är varumärken som tillhör Google LLC.",
 legal="* Exempelbilder. Zapfy är bara en spelare och stödjer inte olaglig IPTV. Du behöver en egen laglig tjänst.", shot_alt={"01b_home_top10": "Zapfys startsida med topp 10 och fortsätt titta", "08_live_guide": "Tv-guiden i Zapfy", "05_series_detail": "Seriesida med säsonger och fortsätt-knapp",
            "06_quality_picker": "Val av nedladdningskvalitet", "09_saved": "Nedladdat med lagringsmätare", "03_film_detail": "Filmsida", "07_live_list": "Kanallista", "02_films": "Filmer"},
),
"en": dict(
  lang="en", other="sv", other_label="Svenska", other_href="sv/", root="",
  title="Zapfy: IPTV Player – for TV and phone",
  desc="Zapfy turns the IPTV service you already have into a beautiful app: TV guide, films and series, Chromecast and offline. For phone, tablet and Android TV.",
  nav=["Features", "Premium", "FAQ", "Download"],
  dl_btn="Download APK", dl_meta="Free · Android 7.0+ · v0.255.330",
  soon_small="Coming soon to", soon_big="Google Play",
  dl_kicker="Download", dl_h="Install Zapfy today.",
  dl_p="Zapfy: IPTV Player is on Google Play for Android TV, phone and tablet. Samsung TV (Tizen) app exists, store version on its way. The free version goes a long way, Premium unlocks everything.",
  dl_steps=[("Download the APK file", "Tap the button on your Android phone, tablet or TV."),
            ("Allow the install", "Android asks once whether your browser may install apps. Choose Allow."),
            ("Open it and add your service", "Enter your Xtream login, M3U link or Stalker portal.")],
  dl_update="Updates happen in the app: when there's a new version you're asked and can update right away, without coming back here.",
  fb_h="Got an idea?",
  fb_p="Tell us what would make Zapfy better. Send it from the app's settings or right here.",
  fb_btn="Send a suggestion", fb_subject="Zapfy suggestion",
  fbp_title="Suggest an improvement – Zapfy", fbp_h="Suggest an improvement",
  fbp_p="What's missing, what bugs you, what would make Zapfy better? We read everything.",
  fbp_kind="What is it about?", fbp_kinds=["Idea or wish", "Something doesn't work", "Other"],
  fbp_msg="Your suggestion", fbp_msg_ph="For example: I'd like to sort channels by number.",
  fbp_ver="App version (if you know it)", fbp_send="Open email and send",
  fbp_note="The button opens your email app with the text filled in, so you see exactly what is sent before you press Send. You can also email us directly at",
  fbp_empty="Write a few words first.", fbp_back="Back to the home page",
  get="Download",
  h1="Your IPTV,<br>beautifully organised.",
  lead="Live TV with a real programme guide, films and series with big artwork, Chromecast and downloads for offline. All from the service you already pay for.",
  play_small="Get it on", play_big="Google Play",
  more="See what it does",
  hero_note="On Google Play · Android TV, phone and tablet · Samsung TV (Tizen) here",
  works="Works with",
  formats=["Xtream API", "M3U link or file", "Stalker portals", "XMLTV guides", "Chromecast", "Google TV"],
  f=[
    ("Everything in one place", "Home gathers what you actually watch.",
     "Continue watching, recent channels, favourites and new films and series on one screen. Search looks through every channel, film and series at once, across all your services.",
     ["Weekly Top 10 from TMDB, matched to what your service actually has", "Search every service at once", "Pick up where you left off, even on another device"],
     "01b_home_top10"),
    ("TV guide", "A TV guide that makes sense.",
     "See what's on now and next on every channel, browse ahead and zap with one tap. A channel banner tells you where you landed.",
     ["Now and next on every channel", "Favourites, your own groups, hidden and renamed channels", "Switches to another copy by itself when a stream stalls"],
     "08_live_guide"),
    ("Films and series", "Films and series that look the part.",
     "Big artwork, ratings, cast and synopses in your language. Series show seasons and episodes, and Resume knows exactly which episode you're on and how much is left.",
     ["Synopses translated to your language", "Next episode starts automatically", "Choose audio language and subtitles before you press play"],
     "05_series_detail"),
  ],
  off_kicker="Offline",
  off_h="Download a whole season. Watch anywhere.",
  off_p="Pick the quality before you download. Smaller files mean the whole season fits on your phone for the plane, the cabin or the train.",
  q=[("Original", "The file as your provider has it"), ("1080p", "Full HD"), ("720p", "About half the size"), ("360p", "Smallest, for small screens")],
  off_list=["Resumes by itself after drop-outs and restarts", "Can wait for Wi-Fi before downloading", "Subtitles come along", "Downloads become the main view when you're offline"],
  cast_h="Cast to your TV in one tap.",
  cast_p="Send live TV, films and series to Chromecast and Google TV. Subtitles come along, and your phone becomes the remote.",
  cast_tv="Got a Google TV or Android TV? Install the Zapfy TV app on the TV. The TV then plays what you cast from your phone itself: smoother playback, subtitles straight from the film, and your phone is free.",
  big_h="Just as at home on the big screen.",
  big_p="On tablets and Android TV the guide gets a live preview and room for more channels at once.",
  priv_kicker="Privacy",
  priv_h="Your logins stay on your phone.",
  priv=[
    ("Account if you want", "A Zapfy account with email code, Google, Apple, Microsoft or Samsung syncs services, groups, favourites and sport across TV and phone. Premium follows the account."),
    ("No ads", "No adverts and no ad tracking. Website visits are measured with Google Analytics (ad personalisation off)."),
    ("Encrypted sync", "Your setup is stored encrypted. Service details and passwords never end up in crash data."),
    ("Crash reports with an off switch", "Crash reports help us fix faults and are on by default. Turn them off in settings any time."),
  ],
  tiz_kicker="Samsung TV",
  tiz_h="Zapfy is here for Samsung TV (Tizen).",
  tiz_p="The same Zapfy, same account and sync as on Android: services, groups, favourites and sport follow you to the TV. The app exists, but it is not in the Samsung store yet. For now it is installed with Developer Mode and sdb from a computer, so it is for you if you are comfortable with that.",
  tiz_steps=[("Turn on Developer Mode", "On the TV: Apps, press 12345 on the remote, turn on Developer Mode and enter your computer's IP address. The TV restarts."),
            ("Install with sdb", "On the computer: sdb connect to the TV's IP address and install the Zapfy package (.wgt) with sdb. No Samsung account or store purchase needed."),
            ("Sign in with your Zapfy account", "Open Zapfy on the TV and sign in with the same account as on your phone. Services and settings sync encrypted.")],
  tiz_prem="Premium is bought on the web or in the Android app and unlocked on the TV through your Zapfy account. No payment in the Samsung app.",
  tiz_dl="Download ZapfyTizen.wgt (2.0.136, 1.6 MB)",
  tiz_note="* The Samsung store version is on its way. Developer Mode installation is at your own risk and may need redoing after TV updates.",
  prem_kicker="Free and Premium",
  prem_h="Start free. Unlock everything when you like.",
  prem_p="Premium is 69 SEK per year or 249 SEK forever, bought on the web or in Google Play and valid on up to 5 devices. Free: live TV, guide, films and series, search and favourites, one service. Premium: catch-up, hiding groups and channels, sorting, custom groups, multiple services, Chromecast and downloads.",
  free="Free", prem="Premium",
  buy_year='Buy Premium – 69 SEK/year', buy_life='Buy Lifetime – 249 SEK', buy_note='The purchase is linked to your Zapfy account and unlocks Premium on up to 5 devices. Sign in on the buy page first.',
  rows=[("Live TV, TV guide, films and series", 1, 1), ("Search, favourites and top lists", 1, 1), ("One service, picture-in-picture and mini player", 1, 1),
        ("Catch-up – watch programmes afterwards", 0, 1), ("Hide groups and channels, sorting, custom groups", 0, 1), ("Several services at once", 0, 1), ("Cast to Chromecast and Google TV", 0, 1), ("Download and watch offline", 0, 1)],
  yes="Included", no="Not included",
  faq_h="Questions",
  faq=[
    ("Does it include channels or films?", "No. Zapfy is a player. You need your own account with a provider you're entitled to use, and add it in the app with an Xtream login, an M3U link or file, or a Stalker portal."),
    ("Which devices does it run on?", "Android TV, phones and tablets with Android 7.0 or later. Samsung TV with Tizen exists, installed for now with Developer Mode, same account and sync."),
    ("Why add a TMDB key?", "Top lists, artwork and synopses in your language come from TMDB. The key is free and takes a couple of minutes to get, and the app shows you how. Without it everything else works as usual."),
    ("What happens to my logins?", "They're stored only in the app on your device. If you turn on Google sync and choose to sync providers, they're stored encrypted in your own Google Drive, never with us."),
    ("How does the app update?", "The app checks for new versions itself. When there is one, it asks you and you can update in one tap."),
    ("Can I switch to the Google Play version later?", "Yes. Uninstall this version and install from Google Play. If you sign in with Google, your services, favourites and Continue watching come along."),
    ("Do downloads work with every service?", "They work with films and series your service lets you play. Live TV can't be downloaded. Some providers limit speed or the number of connections."),
  ],
  cta_h="Make your IPTV look good tonight.",
  cta_p="Free on Google Play. Premium 69 SEK/year or 249 SEK forever.",
  foot_privacy="Privacy policy", foot_contact="Contact", foot_discord="Join our Discord",
 foot_note="Google Play and Chromecast are trademarks of Google LLC.",
 legal="* Example images only. Zapfy is a player only and does not support illegal IPTV. You need your own lawful service.", shot_alt={"01b_home_top10": "Zapfy home screen with Top 10 and continue watching", "08_live_guide": "The Zapfy TV guide", "05_series_detail": "Series page with seasons and resume button",
            "06_quality_picker": "Choosing download quality", "09_saved": "Downloads with storage meter", "03_film_detail": "Film page", "07_live_list": "Channel list", "02_films": "Films"},
),
}

POSTERS=[f"poster-{i+1:02d}.jpg" for i in range(12)]
LANGS=[("en","English"),("sv","Svenska"),("fr","Français"),("it","Italiano"),("he","עברית"),("ja","日本語"),("ro","Română"),("zh-Hant","繁體中文"),("is","Íslenska"),("id","Bahasa Indonesia"),("ar","العربية"),("vi","Tiếng Việt"),("de","Deutsch"),("pt","Português"),("cs","Čeština")]
def lang_url(code): return SITE if code=="en" else SITE+code+"/"

ICON = {
 "down": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11m0 0-4.5-4.5M12 15l4.5-4.5M5 19.5h14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "idea": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18h6M10 21h4M12 3a6 6 0 00-3.6 10.8c.7.5 1.1 1.3 1.1 2.2h5c0-.9.4-1.7 1.1-2.2A6 6 0 0012 3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "dash": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 12h10" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
 "play": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.6 2.3c-.4.4-.6 1-.6 1.7v16c0 .7.2 1.3.6 1.7l9.3-9.7z" fill="#00d3ff"/><path d="M17 15.2l-3.1-3.2 3.1-3.2 3.7 2.1c1.1.6 1.1 1.6 0 2.2z" fill="#ffce00"/><path d="M17 15.2 13.9 12 4.6 21.7c.4.4 1 .4 1.7 0z" fill="#ff3a44"/><path d="M17 8.8 6.3 2.3c-.7-.4-1.3-.4-1.7 0L13.9 12z" fill="#00f076"/></svg>',
 "cast": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 18.5a2.5 2.5 0 012.5 2.5M3 14.5a6.5 6.5 0 016.5 6.5M3 10.5A10.5 10.5 0 0113.5 21M3 7V5.5A1.5 1.5 0 014.5 4h15A1.5 1.5 0 0121 5.5v13a1.5 1.5 0 01-1.5 1.5H17" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
 "lock": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="10" rx="2.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8.5 10.5V8a3.5 3.5 0 017 0v2.5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>',
 "noad": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M6 18 18 6" stroke="currentColor" stroke-width="1.8"/></svg>',
 "sync": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 8.5A7.5 7.5 0 005.3 9M5 15.5A7.5 7.5 0 0018.7 15M19 4v4.5h-4.5M5 20v-4.5h4.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "bug": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h10M4 17h7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M15.5 16.5l2 2 3.5-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
LOGO = '<svg class="mark" viewBox="0 0 168 168" aria-hidden="true"><rect width="168" height="168" rx="38" fill="#0D2233"/><path d="M56 40c0-6 6-9 11-6l66 44c5 3 5 9 0 12l-66 44c-5 3-11 0-11-6z" fill="#4DC9E8"/><path d="M92 52 70 88h16l-8 28 24-38H86z" fill="#16171A"/></svg>'


def e(s):
    return html.escape(s, quote=True)


SHOTMAP={"01b_home_top10":"home","08_live_guide":"guide","05_series_detail":"series","03_film_detail":"series","07_live_list":"guide","06_quality_picker":"offline","09_saved":"saved","02_films":"films"}
def phone(root, lang, shot, alt, cls=""):
    shot=SHOTMAP.get(shot,shot)
    return (f'<figure class="phone {cls}"><img src="{root}assets/shots/{lang}/{shot}.webp" alt="{e(alt)} *" '
            f'width="590" height="1278"></figure>')


def play_btn(t, cls=""):
    """Primary button: official Google Play listing."""
    return (f'<a class="btn dl {cls}" href="{PLAY}" rel="noopener">{ICON["play"]}'
            f'<span><small>{e(t["play_small"])}</small><b>{e(t["play_big"])}</b></span></a>')


def soon_badge(t):
    return (f'<a class="gp" href="{APK}" rel="noopener">{ICON["down"]}'
            f'<span><b>{e(t["dl_btn"])}</b><small>{e(t["dl_meta"])}</small></span></a>')


def page(t):
    r, L = t["root"], t["lang"]
    wall = "".join(f'<img src="{r}assets/art/example/{p}" alt="*" width="300" height="450" loading="lazy">' for p in POSTERS * 2)
    feats = []
    for i, (k, h, p, li, shot) in enumerate(t["f"]):
        items = "".join(f"<li>{ICON['check']}<span>{e(x)}</span></li>" for x in li)
        feats.append(f'''<section class="feat{' flip' if i % 2 else ''}" {'id="funktioner"' if i == 0 else ''}>
  <div class="feat-text"><p class="kicker">{e(k)}</p><h2>{e(h)}</h2><p>{e(p)}</p><ul class="ticks">{items}</ul></div>
  <div class="feat-pic">{phone(r, L, shot, t["shot_alt"][shot])}</div>
</section>''')
    quality = "".join(f'<li class="{"on" if j == 2 else ""}"><b>{e(a)}</b><span>{e(b)}</span></li>' for j, (a, b) in enumerate(t["q"]))
    offl = "".join(f"<li>{ICON['check']}<span>{e(x)}</span></li>" for x in t["off_list"])
    priv = "".join(f'<div class="pv">{ICON[ic]}<h3>{e(a)}</h3><p>{e(b)}</p></div>'
                   for ic, (a, b) in zip(["lock", "noad", "sync", "bug"], t["priv"]))
    rows = "".join(
        f'<tr><th scope="row">{e(a)}</th>'
        f'<td class="{"y" if f else "n"}" aria-label="{e(t["yes"] if f else t["no"])}">{ICON["check"] if f else ICON["dash"]}</td>'
        f'<td class="y p" aria-label="{e(t["yes"])}">{ICON["check"]}</td></tr>' for a, f, p in t["rows"])
    tiz_steps = "".join(f"<li><strong>{e(s)}</strong><span>{e(d)}</span></li>" for s, d in t["tiz_steps"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])
    formats = "".join(f"<li>{e(x)}</li>" for x in t["formats"])
    nav_ids = ["funktioner", "premium", "fragor", "ladda-ner"]
    steps = "".join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in t["dl_steps"])
    import urllib.parse
    fb_href = "mailto:" + MAIL + "?subject=" + urllib.parse.quote(t["fb_subject"])
    nav = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in zip(nav_ids, t["nav"]))
    canonical = lang_url(L)
    return f'''<!doctype html>
<html lang="{L}" dir="{"rtl" if L in ("he","ar") else "ltr"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{canonical}">
{chr(10).join(f'<link rel="alternate" hreflang="{c}" href="{lang_url(c)}">' for c,_ in LANGS)}
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="{SITE}assets/og.jpg">
<meta property="og:type" content="website">
<meta name="theme-color" content="#16171A">
<link rel="icon" href="{r}favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{r}assets/icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/site.css"> <script async src="https://www.googletagmanager.com/gtag/js?id=G-B5945HBST7"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'}});gtag('js',new Date());gtag('config','G-B5945HBST7');</script>
</head>
<body>
<header class="top"><div class="top-in">
  <a class="brand" href="./">{LOGO}<span>Zapfy</span></a>
  <nav class="links">{nav}</nav>
  <select class="langsel" aria-label="Language" onchange="location.href=this.value">{''.join(f'<option value="{lang_url(c)}"{" selected" if c==L else ""}>{n}</option>' for c,n in LANGS)}</select>
  <a class="btn small" href="#ladda-ner">{e(t["get"])}</a>
</div></header>

<main>
<section class="hero">
  <div class="wall" aria-hidden="true"><div class="wall-in">{wall}</div></div>
  <div class="hero-in">
    <div class="hero-text">
      <h1>{t["h1"]}</h1>
      <p class="lead">{e(t["lead"])}</p>
      <div class="ctas">{play_btn(t)}{soon_badge(t)}</div>
      <p class="note">{e(t["hero_note"])}</p><p class="note legal-note">{e(t["legal"])}</p>
    </div>
    <div class="hero-pic">
      {phone(r, L, "03_film_detail", t["shot_alt"]["03_film_detail"], "back l")}
      {phone(r, L, "07_live_list", t["shot_alt"]["07_live_list"], "back r")}
      {phone(r, L, "01b_home_top10", t["shot_alt"]["01b_home_top10"], "front")}
    </div>
  </div>
</section>

<section class="works"><div class="works-in"><p>{e(t["works"])}</p><ul>{formats}</ul></div></section>

{"".join(feats)}

<section class="offline" id="offline"><div class="off-in">
  <div class="off-pics">
    {phone(r, L, "06_quality_picker", t["shot_alt"]["06_quality_picker"], "a")}
    {phone(r, L, "09_saved", t["shot_alt"]["09_saved"], "b")}
  </div>
  <div class="off-text">
    <p class="kicker">{e(t["off_kicker"])} <span class="tag">Premium</span></p>
    <h2>{e(t["off_h"])}</h2>
    <p>{e(t["off_p"])}</p>
    <ul class="quality">{quality}</ul>
    <ul class="ticks">{offl}</ul>
  </div>
</div></section>

<section class="cast"><div class="cast-in">
  <div class="cast-icon">{ICON["cast"]}</div>
  <div><h2>{e(t["cast_h"])} <span class="tag">Premium</span></h2><p>{e(t["cast_p"])}</p><p>{e(t["cast_tv"])}</p></div>
</div></section>

<section class="big"><div class="big-in">
  <div class="big-text"><h2>{e(t["big_h"])}</h2><p>{e(t["big_p"])}</p></div>
  <figure class="tablet"><img src="{r}assets/shots/{L}/tablet_guide.webp" alt="{e(t["shot_alt"]["08_live_guide"])}" width="1600" height="1000"></figure>
</div></section>

<section class="tizen" id="samsung-tv"><div class="tiz-in">
  <p class="kicker">{e(t["tiz_kicker"])}</p><h2>{e(t["tiz_h"])}</h2><p class="lead2">{e(t["tiz_p"])}</p>
  <ol class="tiz-steps">{tiz_steps}</ol>
  <p><a class="btn" href="{r}downloads/2.0.136/ZapfyTizen.wgt" download>{e(t["tiz_dl"])}</a></p>
  <p>{e(t["tiz_prem"])}</p><p class="small">{e(t["tiz_note"])}</p>
</div></section>

<section class="privacy"><div class="priv-in">
  <p class="kicker">{e(t["priv_kicker"])}</p>
  <h2>{e(t["priv_h"])}</h2>
  <div class="pv-grid">{priv}</div>
</div></section>

<section class="premium" id="premium"><div class="prem-in">
  <div class="prem-text"><p class="kicker">{e(t["prem_kicker"])}</p><h2>{e(t["prem_h"])}</h2><p>{e(t["prem_p"])}</p><div class="ctas"><a class="btn" href="https://energywizzard.profitalgos.com/zapfy/account/buy">{e(t["buy_year"])}</a><a class="btn" href="https://energywizzard.profitalgos.com/zapfy/account/buy">{e(t["buy_life"])}</a></div><p class="small">{e(t["buy_note"])}</p></div>
  <div class="table-wrap"><table class="cmp">
    <thead><tr><th></th><th scope="col">{e(t["free"])}</th><th scope="col" class="p">{e(t["prem"])}</th></tr></thead>
    <tbody>{rows}</tbody>
  </table></div>
</div></section>

<section class="faq" id="fragor"><div class="faq-in">
  <h2>{e(t["faq_h"])}</h2>
  <div class="faq-list">{faq}</div>
</div></section>

<section class="cta" id="ladda-ner"><div class="cta-in">
  <div class="dl-head">{LOGO}<p class="kicker">{e(t["dl_kicker"])}</p><h2>{e(t["dl_h"])}</h2><p>{e(t["dl_p"])}</p>
  <div class="ctas">{play_btn(t)}{soon_badge(t)}</div></div>
  <ol class="steps">{steps}</ol>
  <p class="upd">{ICON["sync"]}<span>{e(t["dl_update"])}</span></p>
</div></section>

<section class="feedback"><div class="fb-in">
  <div class="fb-icon">{ICON["idea"]}</div>
  <div class="fb-text"><h2>{e(t["fb_h"])}</h2><p>{e(t["fb_p"])}</p></div>
  <a class="btn ghost" href="{r}{'sv/' if L == 'sv' else ''}feedback/">{e(t["fb_btn"])}</a>
</div></section>
</main>

<footer class="foot"><div class="foot-in">
  <div class="foot-row">
    <a class="brand" href="./">{LOGO}<span>Zapfy</span></a>
    <nav><a href="{r}{'privacy/#svenska' if L == 'sv' else 'privacy/'}">{e(t["foot_privacy"])}</a>
    <a href="mailto:info@profitalgos.com">{e(t["foot_contact"])}: info@profitalgos.com</a>
    <a href="{DISCORD}" rel="noopener">{e(t["foot_discord"])}</a>
    <a href="{t["other_href"]}" lang="{t["other"]}">{e(t["other_label"])}</a></nav>
  </div>
  <p class="small">{e(t["legal"])}</p><p class="small">{e(t["foot_note"])}</p>
  <p class="small">© 2026 ProfitAlgos (Take Mountain Invest AB). All rights reserved.</p>
</div></footer>
</body>
</html>
'''


def md(src):
    """Tiny Markdown subset: headings, paragraphs, lists, **bold**, `code`, [links](url), bare URLs."""
    import re
    def inline(t):
        t = e(t)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
        t = re.sub(r'(?<!href=")(?<!">)(https?://[^\s<,)]+[^\s<,).])', r'<a href="\1">\1</a>', t)
        return t
    out, para, lst = [], [], []
    def flush():
        if para: out.append("<p>" + inline(" ".join(para)) + "</p>"); para.clear()
        if lst: out.append("<ul>" + "".join("<li>" + inline(x) + "</li>" for x in lst) + "</ul>"); lst.clear()
    for line in src.splitlines():
        s = line.rstrip()
        m = re.match(r"^(#{1,3}) (.*)", s)
        if m:
            flush(); n = len(m.group(1)); title = m.group(2)
            ident = ' id="english"' if title.strip().lower() == "english" else (' id="svenska"' if title.strip().lower() == "svenska" else "")
            out.append(f"<h{n}{ident}>{inline(title)}</h{n}>")
        elif s.startswith("- "):
            if para: flush()
            lst.append(s[2:])
        elif s.startswith("  ") and lst:
            lst[-1] += " " + s.strip()
        elif not s:
            flush()
        else:
            if lst: flush()
            para.append(s)
    flush()
    return "\n".join(out)


def head(title, desc, canonical, root, lang_alt=""):
    return f'''<!doctype html>
<html lang="{{LANG}}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">{lang_alt}
<meta name="theme-color" content="#16171A">
<link rel="icon" href="{root}favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/site.css">
</head>'''


def feedback(t):
    """Suggestion form. No server: it composes an e-mail the user sends from their own mail app.
    The app's "Suggest an improvement" button opens /feedback/?v=<version>&src=app."""
    L = t["lang"]
    r = "../" if L == "en" else "../../"
    home = r if L == "en" else r + "sv/"
    other = (r + "sv/feedback/") if L == "en" else (r + "feedback/")
    kinds = "".join(f'<label class="chip"><input type="radio" name="kind" value="{e(k)}"{" checked" if i == 0 else ""}><span>{e(k)}</span></label>' for i, k in enumerate(t["fbp_kinds"]))
    canonical = SITE + ("feedback/" if L == "en" else "sv/feedback/")
    alt = f'\n<link rel="alternate" hreflang="en" href="{SITE}feedback/">\n<link rel="alternate" hreflang="sv" href="{SITE}sv/feedback/">'
    auto = ""
    if L == "en":
        # Swedish phones get the Swedish form unless the visitor picked English (?lang=en).
        auto = """<script>{try{var q=new URLSearchParams(location.search);if(!q.has('lang')&&/^sv\\b/i.test(navigator.language||'')){location.replace('../sv/feedback/'+location.search)}}catch(e){}}</script>"""
    return head(t["fbp_title"], t["fbp_p"], canonical, r, alt).replace("{LANG}", L) + f'''
<body>
{auto}
<header class="top"><div class="top-in">
  <a class="brand" href="{home}">{LOGO}<span>Zapfy</span></a>
  <a class="lang" href="{other}{'?lang=en' if L == 'sv' else ''}" lang="{t["other"]}">{e(t["other_label"])}</a>
</div></header>
<main class="legal fb-page">
  <h1>{e(t["fbp_h"])}</h1>
  <p class="lead">{e(t["fbp_p"])}</p>
  <form id="fb" novalidate>
    <fieldset><legend>{e(t["fbp_kind"])}</legend><div class="chips">{kinds}</div></fieldset>
    <label for="msg">{e(t["fbp_msg"])}</label>
    <textarea id="msg" rows="7" placeholder="{e(t["fbp_msg_ph"])}"></textarea>
    <p class="err" id="err" hidden>{e(t["fbp_empty"])}</p>
    <label for="ver">{e(t["fbp_ver"])}</label>
    <input id="ver" type="text" inputmode="decimal" autocomplete="off">
    <button class="btn" type="submit">{ICON["idea"]}{e(t["fbp_send"])}</button>
  </form>
  <p class="small fb-note">{e(t["fbp_note"])} <a href="mailto:{MAIL}">{MAIL}</a>.</p>
  <p><a href="{home}">{e(t["fbp_back"])}</a></p>
</main>
<footer class="foot"><div class="foot-in"><p class="small">© 2026 ProfitAlgos (Take Mountain Invest AB). All rights reserved.</p></div></footer>
<script>{{
var q=new URLSearchParams(location.search),f=document.getElementById('fb'),m=document.getElementById('msg'),v=document.getElementById('ver'),er=document.getElementById('err');
var src=q.get('src')||'web';v.value=(q.get('v')||'').slice(0,40);
f.addEventListener('submit',function(ev){{ev.preventDefault();var txt=m.value.trim();if(!txt){{er.hidden=false;m.focus();return}}er.hidden=true;
var kind=(f.querySelector('input[name=kind]:checked')||{{value:''}}).value;
var subject={json.dumps(t["fb_subject"])}+': '+kind;
var body=txt+'\\n\\n--\\n'+(v.value?'Zapfy '+v.value+'\\n':'')+'Source: '+src;
location.href='mailto:{MAIL}?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(body);}});
}}</script>
</body>
</html>
'''


def privacy():
    body = md(open("privacy/policy.md").read())
    return f'''<!doctype html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Zapfy – integritetspolicy / privacy policy</title>
<meta name="description" content="Integritetspolicy för Zapfy. Privacy policy for Zapfy.">
<link rel="canonical" href="{SITE}privacy/">
<meta name="theme-color" content="#16171A">
<link rel="icon" href="../favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../assets/site.css">
</head>
<body>
<header class="top"><div class="top-in">
  <a class="brand" href="../">{LOGO}<span>Zapfy</span></a>
  <nav class="links"><a href="#svenska">Svenska</a><a href="#english">English</a></nav>
  <a class="btn small" href="{PLAY}" rel="noopener">Google Play</a>
</div></header>
<main class="legal">
{body}
</main>
<footer class="foot"><div class="foot-in"><p class="small">© 2026 ProfitAlgos (Take Mountain Invest AB). All rights reserved.</p></div></footer>
</body>
</html>
'''


def localized(code):
    import copy
    x=json.load(open("tools/i18n.json"))[code]; t=copy.deepcopy(T["en"])
    for k in ("title","desc","nav","h1","lead","play_small","more","hero_note","works","get","dl_btn","dl_meta","cast_h","cast_p","big_h","big_p","priv_h","prem_h","prem_p","buy_year","buy_life","buy_note","faq_h","cta_h","legal","tiz_kicker","tiz_h","tiz_p","tiz_prem","tiz_note","tiz_dl","foot_discord"):
        if k in x: t[k]=x[k]
    t["lang"]=code; t["root"]="../"; t["other"]="en"; t["other_label"]="English"; t["other_href"]="../"
    t["f"]=[(x["feat_k"][i],x["feat_h"][i],x["feat_p"][i],x["feat_li"][i],shot) for i,shot in enumerate(["01b_home_top10","08_live_guide","05_series_detail"])]
    t["off_h"]=x["off_h"]; t["off_p"]=x["off_p"]
    if "tiz_steps" in x: t["tiz_steps"]=[tuple(s) for s in x["tiz_steps"]]
    if "faq_q" in x: t["faq"]=list(zip(x["faq_q"],x["faq_a"]))
    t["dl_h"]=x["cta_h"]; t["dl_p"]=x["prem_p"]; t["cta_p"]=x["prem_p"]
    t["foot_note"]=x["legal"]
    return t

if __name__ == "__main__":
    os.makedirs("sv", exist_ok=True)
    os.makedirs("en", exist_ok=True)
    open("index.html", "w").write(page(T["en"]))
    open("sv/index.html", "w").write(page(T["sv"]))
    for code,_ in LANGS:
        if code in ("en","sv"): continue
        os.makedirs(code,exist_ok=True)
        open(code+"/index.html","w").write(page(localized(code)))
    # The English page used to live at /en/; keep old links working.
    open("en/index.html", "w").write(f'<!doctype html><meta charset="utf-8"><title>Zapfy</title><link rel="canonical" href="{SITE}"><meta http-equiv="refresh" content="0; url=../"><a href="../">Zapfy</a>\n')
    open("privacy/index.html", "w").write(privacy())
    os.makedirs("feedback", exist_ok=True)
    os.makedirs("sv/feedback", exist_ok=True)
    open("feedback/index.html", "w").write(feedback(T["en"]))
    open("sv/feedback/index.html", "w").write(feedback(T["sv"]))
    print("ok")
