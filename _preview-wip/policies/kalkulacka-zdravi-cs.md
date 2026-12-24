# Zásady ochrany osobních údajů: Kalkulačka zdraví (Health Calculator)

Poslední aktualizace: 2026-12-23

## 1. Kdo jsme

Aplikaci Kalkulačka zdraví (Health Calculator) vydává:

Mazlušek s.r.o., IČO 07656980
Vršovců 2120/1a, 709 00 Ostrava, Česká republika
E-mail: podpora-kalkulacka-zdravi@mazlusek.com

"My" znamená Mazlušek s.r.o. Jsme správcem u zpracování popsaného v bodech 3 a 4, které určujeme my. Google a Apple jsou u svého zpracování samostatnými správci (bod 5).

## 2. Stručně

- Pro aplikaci neprovozujeme žádný server. Nejsou zde účty, registrace, synchronizace ani zálohování do cloudu provozované námi.
- Hodnoty, které zadáte do kalkulaček, i výsledky se zpracovávají ve vašem zařízení. Aplikace je neposílá nám ani nikomu jinému.
- Aplikace zobrazuje reklamy (Google AdMob). K jejich zobrazení komunikuje reklamní software Googlu ve vašem zařízení s Googlem. V EHP a ve Spojeném království tak činí až po vašem souhlasu.
- Nákup odebrání reklam zajišťuje celý Google Play nebo Apple App Store.
- Desktopové verze (Windows, macOS, Linux) neobsahují reklamy, reklamní software ani nákup. Aplikace v nich sama nic neposílá přes internet; tlačítko se zásadami ochrany osobních údajů otevře tuto stránku ve vašem prohlížeči.

## 3. Data, která zůstávají ve vašem zařízení

Aplikace ukládá ve vašem zařízení (v telefonu do soukromého úložiště aplikace, na počítači do vašeho uživatelského účtu, viz „Desktopové verze“ níže):

- informaci, že jste při prvním spuštění potvrdili zdravotní upozornění;
- volbu jazyka, výchozí soustavu jednotek a zda je zapnutá historie;
- pokud to nevypnete: naposledy zadané hodnoty (výška, hmotnost, věk, obvod pasu, boků a krku, pohlaví a úroveň aktivity), aby je kalkulačky předvyplnily a nemuseli byste je zadávat znovu;
- pouze pokud historii zapnete: nejvýše 50 uložených výsledků (která kalkulačka, datum a čas, číselný výsledek a jeho kategorie). Zadané míry součástí uložené historie nejsou.
- pouze pokud je přidáte na obrazovce Měření: historii měření (datum, váhu a případně procento tělesného tuku každého záznamu).
- pouze pokud to v Nastavení zapnete („Číst váhu z Apple Health“ v iPhonu, „Číst váhu z Health Connect“ v Androidu): váhu a, pokud je k dispozici, procento tělesného tuku, které aplikace přečte z Apple Health nebo Health Connect, a čas posledního načtení. Přidají se do historie měření ve vašem zařízení.

Čtení z Apple Health a Health Connect je ve výchozím stavu vypnuté a probíhá až poté, co ho v Nastavení zapnete a povolíte přístup v systémovém dialogu. Aplikace čte pouze váhu a procento tělesného tuku; do Apple Health ani Health Connect nikdy nezapisuje. Přečtené hodnoty se používají jen uvnitř aplikace, zůstávají ve vašem zařízení, neposílají se nám, Googlu, Applu ani nikomu jinému a nepředávají se reklamnímu softwaru. Načítání můžete v Nastavení vypnout a přístup kdykoli odvolat v nastavení systému (iPhone: Nastavení > Zdraví > Přístup k datům a zařízení > Kalkulačka zdraví; Android: Nastavení > Health Connect > Oprávnění aplikací > Kalkulačka zdraví). Již načtené záznamy zůstanou v historii měření, dokud je nesmažete. Desktopové verze žádná zdravotní data nečtou.

Tato data nepřijímáme, nevidíme je ani je nekopírujeme, takže je jako správce nezpracováváme; jsou ve vašem zařízení pod vaší kontrolou. Zdravotní hodnoty, které zadáte, jsou orientační a zůstávají ve vašem zařízení; aplikace je nepřenáší. Historie je ve výchozím stavu vypnutá. Zapamatované hodnoty smažete kdykoli v Nastavení (vypnutím „Pamatovat zadané hodnoty“ nebo tlačítkem „Smazat uložené hodnoty“). Historii můžete smazat kdykoli vypnutím historie nebo tlačítkem "Smazat vše" na obrazovce Historie, historii měření smažete v Nastavení tlačítkem „Smazat historii měření“ (jednotlivé záznamy smažete na obrazovce Měření) a v telefonu všechna data aplikace odstraníte odinstalací aplikace (pro počítač viz „Desktopové verze“ níže).

Poznámka k zabezpečení: aplikace ukládá tato data pouze ve vašem zařízení a každou uloženou hodnotu šifruje algoritmem AES-256-GCM. Šifrovací klíč vzniká ve vašem zařízení a nikdy ho neopouští: v Androidu je vygenerován v Android Keystore, v iPhonu je uložen v Keychain a není součástí záloh zařízení, na počítači je uložen v úložišti klíčů operačního systému (macOS Keychain, Správce pověření Windows, Secret Service v Linuxu); pokud takové úložiště není k dispozici, použije se soubor s klíčem ve složce vašeho uživatelského profilu, který by mohly přečíst jiné programy běžící pod vaším uživatelským účtem. Platí i ochrana vašeho zařízení (zámek obrazovky, šifrování zařízení). V Androidu aplikace vypíná cloudovou zálohu Androidu i přenos dat mezi zařízeními. U iPhonu může záloha do iCloudu nebo do počítače obsahovat uložené hodnoty aplikace, ale jen v zašifrované podobě a bez klíče. Pokud se uložená data už nepodaří dešifrovat (například po obnově do jiného zařízení), aplikace vás na to upozorní a nabídne jejich smazání.

### Desktopové verze

Na počítači jsou hodnoty uložené ve vašem uživatelském účtu, ne v úložišti vyhrazeném aplikaci, takže soubor nebo záznamy v registru mohou číst i jiné programy běžící pod vaším účtem (hodnoty v nich jsou zašifrované):

- Windows: registr vašeho uživatelského účtu, `HKEY_CURRENT_USER\Software\JavaSoft\Prefs\com\mazlusek` (verze z Microsoft Store je může mít v úložišti svého balíčku).
- macOS: `~/Library/Preferences/com.mazlusek.kalkulackazdravi.plist`.
- Linux: `~/.java/.userPrefs/com/mazlusek/kalkulackazdravi`.

Po odinstalování desktopové verze mohou uložené hodnoty i šifrovací klíč na počítači zůstat. Chcete-li odstranit vše, smažte také uvedené umístění, záznam s názvem `KalkulackaZdravi` ve Správci pověření Windows, v Klíčence macOS nebo v linuxové klíčence a, pokud existuje, složku `KalkulackaZdravi` se souborem s klíčem (`%APPDATA%` ve Windows, `~/Library/Application Support` v macOS, `~/.config` v Linuxu).

Soubor se zálohou: v Nastavení můžete exportovat nastavení, historii a měření do šifrovaného souboru a znovu je importovat. Soubor je šifrován klíčem odvozeným z hesla, které si zvolíte (alespoň 12 znaků, AES-256-GCM, PBKDF2-HMAC-SHA256). Ukládá se jen tam, kam sami určíte, a my ho nezískáváme. Ztracené heslo nedokážeme obnovit. Pokud soubor uložíte do cloudové služby podle vlastního výběru, platí podmínky této služby.

## 4. Reklamy, souhlas a nákup

### Reklamy

Bezplatná verze pro Android a iPhone zobrazuje bannerovou reklamu na domovské obrazovce a v nastavení. Na obrazovkách kalkulaček, výsledků, historie a měření se nezobrazuje nikdy. Reklamy poskytuje Google AdMob pomocí Google Mobile Ads SDK. Při vyžádání reklamy může software Googlu ve vašem zařízení podle vlastního popisu Googlu pro tento SDK zpracovávat pro účely reklamy, analýzy a prevence podvodů: IP adresu (z níž lze odhadnout přibližnou polohu), interakce s reklamou a aplikací (například spuštění aplikace, klepnutí, zhlédnutí videa), diagnostické informace (například záznamy o pádech a výkon) a identifikátory zařízení, například reklamní ID. Data odesílaná SDK jsou při přenosu šifrována (TLS). Aplikace neposkytuje reklamnímu SDK žádná klíčová slova, zdravotní hodnoty ani jiné informace, které máme. Požadavky na reklamy jsou nastaveny na nejvyšší obsahové hodnocení "G" a nikoli jako zaměřené na děti.

### Souhlas

Aplikace používá Google User Messaging Platform (UMP). V EHP a ve Spojeném království (a všude, kde to vyžaduje právo) se aplikace zeptá na váš souhlas dřív, než je vyžádána jakákoli reklama a než se reklamní software spustí. Pokud nesouhlasíte, žádné reklamy se nevyžadují. Volbu můžete kdykoli změnit v Nastavení v části "Soukromí a reklamy" > "Upravit nastavení souhlasu" (zobrazí se, když to souhlasová platforma vyžaduje). Na iOS aplikace nepoužívá dotaz App Tracking Transparency. Personalizaci reklam můžete omezit také v nastavení zařízení (například obnovením nebo smazáním reklamního ID).

### Nákup "Odebrat reklamy"

Jednorázový nákup zpracovává Google Play (Android) nebo Apple App Store (iOS). Nedostáváme vaše platební údaje ani jméno. Aplikace se obchodu pouze ptá, zda je nákup vlastněn, aby mohla skrýt reklamy, a na novém zařízení můžete v Nastavení použít "Obnovit nákup". Desktopové verze aplikace neobsahují reklamy ani nákup.

## 5. Právní základ

- Reklamy a použití identifikátorů a podobných technologií v zařízení reklamním softwarem: váš souhlas (čl. 6 odst. 1 písm. a) GDPR a související vnitrostátní pravidla o přístupu k informacím uloženým v zařízení), vyžádaný souhlasovým dialogem. Souhlas můžete kdykoli odvolat v nastavení aplikace; odvolání nemá vliv na zpracování před ním.
- Zpracování Googlem pro vlastní účely (například doručování reklam, měření, prevence podvodů) a Google Play či Apple při nákupu: jednají jako samostatní správci na vlastních právních základech (u nákupu plnění smlouvy s obchodem, čl. 6 odst. 1 písm. b)). Platí jejich oznámení.
- Kontakt e-mailem: náš oprávněný zájem odpovědět vám, popřípadě nutnost vyřídit vaši žádost (čl. 6 odst. 1 písm. f) a b) GDPR). Takové e-maily uchováváme jen po dobu nutnou k vyřízení a doložení žádosti.

## 6. Příjemci a předávání

- Google (reklamní software, souhlasová platforma, Google Play): Google Ireland Limited pro uživatele v EHP a Švýcarsku, jinde Google LLC a přidružené společnosti. Viz zásady ochrany soukromí Googlu a popisy Google Mobile Ads SDK.
- Apple (App Store, StoreKit) pro uživatele iOS. Viz zásady ochrany soukromí Applu.
- Vaše data neprodáváme a žádným dalším příjemcům je nepředáváme, protože data aplikace nepřijímáme.
- Protože Google a Apple působí globálně, mohou jako samostatní správci data předávat i mimo EHP, a to za zárukami popsanými v jejich oznámeních (například certifikace EU-US Data Privacy Framework nebo standardní smluvní doložky). My sami žádná data aplikace nepředáváme.

## 7. Doba uchování

- Data uložená aplikací zůstávají ve vašem zařízení, dokud je nesmažete (zapamatované hodnoty: dokud je nesmažete nebo nevypnete pamatování; historie: dokud ji nevymažete nebo nevypnete historii; historie měření: dokud záznamy nebo celou historii měření nesmažete v Nastavení; vše: v telefonu dokud aplikaci neodinstalujete, na počítači dokud data nesmažete podle bodu 3).
- Dobu uchování dat zpracovávaných Googlem a Applem určují jejich oznámení. My je neuchováváme.
- E-maily na podpora-kalkulacka-zdravi@mazlusek.com uchováváme jen po dobu nutnou k vyřízení vaší žádosti.

## 8. Vaše práva

Podle GDPR máte právo na přístup, opravu, výmaz, omezení zpracování, přenositelnost a vznést námitku, právo kdykoli odvolat souhlas a právo podat stížnost u dozorového úřadu (v České republice Úřad pro ochranu osobních údajů, uoou.gov.cz).

Jak je uplatnit: protože o uživatelích aplikace nedržíme žádné osobní údaje, většinu práv uplatníte přímo ve svém zařízení (smazání historie, odinstalace, změna souhlasu v nastavení aplikace) nebo u Googlu a Applu (nastavení účtu a reklam a jejich nástroje pro žádosti o soukromí). Můžete také napsat na podpora-kalkulacka-zdravi@mazlusek.com; odpovíme a nasměrujeme vás správným směrem.

## 9. Děti

Aplikace je určena dospělým. Kalkulačky přijímají pouze věk od 18 let a aplikace není zaměřena na osoby mladší 18 let. Vědomě nezpracováváme osobní údaje dětí.

## 10. Zdravotní upozornění

Aplikace poskytuje pouze orientační informace. Není zdravotnickým prostředkem, nestanovuje diagnózu a nenahrazuje radu lékaře. Zadané hodnoty a výsledky zůstávají ve vašem zařízení a aplikace je nepřenáší.

## 11. Změny

Tyto zásady můžeme aktualizovat, například při změně aplikace. Aktuální verze je dostupná na adrese uvedené v nabídce v obchodě a nahoře uvádí datum poslední aktualizace. Podstatné změny uvedeme v poznámkách k aktualizaci aplikace.

## 12. Kontakt

Mazlušek s.r.o., Vršovců 2120/1a, 709 00 Ostrava, Česká republika, podpora-kalkulacka-zdravi@mazlusek.com
