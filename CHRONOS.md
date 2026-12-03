# Chronos (univerzalno zakazivanje): šta treba znati za landing stranice

Ovo je sažetak za agente i članove tima koji prave sajt ili landing za klijenta, a zakazivanje ide u naš Chronos.
Sve ispod je provereno u kodu i u bazi 3.12.2026. Pre izmene proverite da li se kod u međuvremenu promenio.

## Gde je šta

| Stvar | Vrednost |
|---|---|
| Kod aplikacije (Flutter web) | `C:\PROGRAMIRANJE\chronos`, repo `github.com/vmcreate/chronos` |
| Firebase projekat | `univerzalno-zakazivanje` (Firestore `eur3`) |
| Web config | `chronos/lib/main.dart` (apiKey `AIzaSyB4ucRNsnyyyH7mTbTcmZH-G1_EQWcRQUg`, appId `1:465729216678:web:e3447e186d1c4ab4345467`). Web ključ je javan po dizajnu, zaštita su Firestore pravila. |
| Pravila | `chronos/firestore.rules` |
| Arhitektura i istorija | `chronos/ai_brain.md` (deo o SMS-u pominje `sms_tasks`, ali kod koristi `sms_messages`) |
| Javni link Chronosa | `https://<hosting>/?tenantId=<ID>` otvara `PublicBookingView` |
| SMS gateway | `C:\PROGRAMIRANJE\sms_gateway\sms_gateway.py` čita `sms_messages` gde je `status == 'pending'` i šalje preko Android telefona (adb) |

**Pažnja:** `C:\PROGRAMIRANJE\zakazivanje` je drugi projekat (`medica-netter`, jedan klijent, bez tenanata). Ne mešati ga sa Chronosom.

## Model: jedna baza, više radnji (tenant)

Svaki dokument nosi polje `tenantId`, a svi upiti filtriraju po njemu. Kolekcije su na vrhu baze, ne ispod tenanta.

### `tenants/{tenantId}`
- `name`, `icon` (emoji), `type` (`opste`, `poliklinika`, `veterina`…)
- `workingDays`: lista ISO dana (1 = pon … 7 = ned). Ako polje ne postoji, Chronos podrazumeva `[1..6]`.
- `bookingType`: `'open'` znači da je javno zakazivanje dozvoljeno. Sve ostalo (i kad polje ne postoji) znači zatvoreno. Podešava se u Chronos admin panelu, tab Radnja, prekidač za javno zakazivanje.
- `smsEnabled` (bool), `notifyPhone`: na ovaj broj vlasnik dobija SMS kad se klijent sam zakaže.

### `rooms/{id}`: "Radilišta" (ordinacija, stolica, sto…)
`name`, `order` (int), `workStart`/`workEnd` (`"HH:MM"`), `slotSizeMin` (15/30/60), `isPaused` + `breakStart`/`breakEnd` (pauza važi **samo ako je `isPaused == true`**, ime polja zbunjuje), `bookingLimitDate` (`"YYYY-MM-DD"`), `bookingLimitDays` (int, koliko dana unapred), `smsEnabled`, `allDayNotes`, `tenantId`.
Radno vreme je isto za svaki dan; ne postoji podešavanje po danu (npr. kraća subota).

### `appointments/{auto-id}`
```
tenantId, room_id, doctor_id ('' ako nema), date 'YYYY-MM-DD', time_slot 'HH:MM',
duration int (min), patient_name, patient_phone, notes, service_type,
created_by ('public_client' za javne), color '0xFF3B82F6',
participants [], no_show false, arrived false, is_group false
```
Pravila pri upisu traže: `time_slot` između 07:00 i 23:59, ispravan format `date`, `duration` kao **int** i neprazan `room_id`. Polja moraju da postoje i da budu stringovi: `patient_name`, `patient_phone`, `doctor_id`, `service_type`.

### Ostalo
- `service_types` (`name`, `price`, `duration`, `color`, `tenantId`)
- `doctors`, `doctor_shifts`, `room_assignments`
- `patients/{id}/history`: upisuje se samo kad zakazuje prijavljeni zaposleni
- `users/{uid}`: polje `tenantId` vezuje zaposlenog za radnju
- `sms_messages`: `{tenantId, phone, text, status:'pending', createdAt}`

## Pravila: šta sme neko ko nije prijavljen
- Čitanje: `tenants`, `rooms`, `service_types`, `doctors`, `appointments` su **javno čitljivi**.
- `appointments`: `create` je javan, uz validaciju polja; `update` samo zaposleni; **`delete` je javan**. Tako javni prikaz otkazuje termin uz proveru telefona, ali ta provera postoji samo u klijentu.
- `sms_messages`: `create` je javan.

Rizik za klijente (postoji od ranije, landing ga ne uvodi): svako ko zna `tenantId` može da pročita imena i telefone iz `appointments` i da obriše bilo koji termin. Ispravka je da se javni upis i otkazivanje prebace u Cloud Function, ili da se javno čitanje ograniči na polja bez ličnih podataka (posebna kolekcija zauzetosti).

## Kako Chronos zakazuje (`firestore_service.dart` → `addAppointment`)
1. Pročita termine iste radnje, istog radilišta i istog dana.
2. Odbije ako bi u nekom 15-min koraku bilo 4 ili više paralelnih termina. Za javni prikaz praktično važi jedan termin po slotu.
3. Ako je `doctor_id` popunjen, proverava sukob lekara u drugom radilištu.
4. U transakciji upisuje termin, a uz `smsEnabled` (radnja i radilište) i SMS pacijentu:
   `Poštovani, Vaš termin[ za <usluga>] je zakazan za <ponedeljak 07.12.> u HH:MMh. Vidimo se!\n<ime radnje>` (deo „za usluga" se izostavlja za `Terapija`).
5. Ako niko nije prijavljen (javni link), šalje SMS vlasniku na `notifyPhone`:
   `Novo online zakazivanje: <ime>, <tel>, <datum> u HH:MMh.`

Provera i upis nisu atomski (upit je van transakcije), pa dva istovremena klijenta teoretski mogu da uzmu isti slot.

## Landing koji piše u Chronos (primer: `landing/` u ovom repou)
Čist HTML i JS, bez build koraka. Firebase JS SDK se učitava sa CDN-a (`firebasejs/11.0.2`).
- `landing/slots.js`: računa slobodne termine po istim pravilima kao Chronos (radno vreme, pauza, `slotSizeMin`, `bookingLimit*`, bez prošlog vremena). Slot je slobodan kada se ni sa jednim terminom u tom radilištu ne preklapa (strože od Chronosovog limita od 4). Za isto vreme dobija ga radilište sa manjim `order`; klijent radilište ne bira.
- `landing/slots.test.mjs`: pokreće se sa `node landing/slots.test.mjs`.
- `landing/index.html`: `TENANT` se uzima iz `?tenantId=`, a podrazumevana vrednost je FizioSpinal. Isti fajl radi za bilo koju radnju, samo se promeni tekst i slike.
  - Termini dana se prate uživo (`onSnapshot`). Pre upisa se ponovo čita zauzetost tog radilišta, a upis ide u `writeBatch` (termin + SMS isto kao u Chronosu).
  - `duration` = `slotSizeMin` radilišta (kao javni dijalog u Chronosu); `service_type` = izabrana usluga.
  - Lista usluga se uzima iz `service_types` radnje, a ako ih nema, iz `DEFAULT_SERVICES`.
  - Ako `bookingType !== 'open'`, umesto forme se prikazuje poziv na telefon.
  - Zakazivanje je bočni panel (`<dialog id="drawer" class="sheet">`, na telefonu panel odozdo): usluga, traka narednih 24 radna dana sa brojem slobodnih termina, vremena po delu dana, sažetak i dugme „Nastavi“ dole, pa forma. Za svih 24 dana se jednom slušaju termini (`date in [dani]`, najviše 30). Panel otvaraju dugmad sa `data-open` (nav, hero, traka). Traka na stranici prikazuje „Prvi slobodan termin“ (`showNextSlot`: čita dan po dan dok ne nađe slobodno).
  - **Trenutno je mockup podrazumevan:** bez parametra stranica prikazuje izmišljene termine i ništa ne čita ni ne upisuje. Pravo zakazivanje u Chronos radi samo sa `?live` u URL-u. Pre objave na pravom domenu promeniti `DEMO` u `index.html` tako da live bude podrazumevan.
  - `DAY_END_CAP` skraćuje subotu na 13:00, jer Chronos nema radno vreme po danu.

### Nova radnja, nov landing: kratka lista
1. U Chronosu napraviti radnju i radilišta. `tenantId` se čita iz `tenants` (javno čitljivo; REST: `GET https://firestore.googleapis.com/v1/projects/univerzalno-zakazivanje/databases/(default)/documents/tenants?key=<apiKey>`).
2. U adminu uključiti javno zakazivanje (`bookingType: 'open'`) i proveriti `workingDays`.
3. Kopirati `landing/`, zameniti podrazumevani `TENANT`, tekstove, slike, `PHONE` i `DAY_END_CAP`.
4. Lokalni test: `python -m http.server` u folderu (moduli ne rade preko `file://`). Bez `?tenantId=` stranica gađa pravu radnju, pa probni termin posle testa obrisati u Chronosu.

## FizioSpinal (stanje 3.12.2026)
- `tenantId`: `A8iYfDQST6UW59QbSpBR`, `type: poliklinika`
- **`bookingType` nije podešen, pa je javno zakazivanje zatvoreno dok se ne uključi u adminu.**
- `workingDays` nije podešen (podrazumevano pon–sub).
- Radilišta: `Ordinacija 1` (order 0, 08–20, slot 15 min), `Ordinacija 2` (order 1, 08–20, slot 30 min), SMS isključen na oba.
- `service_types`: nema ih, pa landing koristi svoju listu.
- Radno vreme sa Google-a: pon–pet 08–20, sub 08–13. Telefon 066 222 899, adresa Oslobođenja 10, Kikinda.
