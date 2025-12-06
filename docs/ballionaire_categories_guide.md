# BALLIONAIRE - KOMPLETNY PRZEWODNIK PO KATEGORIACH TRIGGERÓW

## 1. TRIGGERY PORUSZAJĄCE - MOVERS

### Czym są i co robią?
Triggery kategorii **Movers** (Poruszające) odpowiadają za zmianę kierunku i trajektorii piłki na tablicy pachinkimi. Nie generują one bezpośrednio pieniędzy, ale pozycjonują piłkę w taki sposób, aby trafiła w bardziej wartościowe triggery zarabiające.

### Jak działają?
- **Odbijają piłkę** w różnych kierunkach
- **Kontrolują przepływ** piłki na tablicy
- **Zapobiegają upadkowi** piłek z tablicy
- **Kierują piłki** do strategicznych pozycji
- **Tworzą łańcuchy zdarzeń** gdy piłka trafia w wiele moverów po kolei

### Mechanika Odbijaczy (Bumpers)
Każdy mover ma różną siłę i kierunek odbicia:
- **Jump Rope** - Słaby odbój, wysyła piłkę do góry (używany pod triggerami zarabiającymi)
- **Mushroom** - Mocny odbój do góry, ma cooldown (wraca do normy po kilku sekundach)
- **Teleporter** - Nie odbija, ale transportuje piłkę do innego teleportera (KLUCZOWY dla strategii)
- **Pinball Bumper** - Losowy kierunek odbicia
- **Parachute** - Specjalne odbicie gdy piłka zbliża się do dna tablicy

### Interakcje z innymi kategoriami

#### Movers + Earners (Zarabiające)
```
PRZYKŁAD:
Mushroom
    ↓
  Tree (zarabia $200+)
    ↓
 Jump Rope
    ↓
  Anchor (zarabia $800)
```
Piłka odbija się od Mushroom, trafia w Tree (zarabia pieniądze), odbija się od Jump Rope, trafia w Anchor (zarabia WIĘCEJ). Każde odbicie = dodatkowe zarobki.

#### Movers + Holders (Przechowujące)
Movers kierują piłkę do Holderów, aby była złapana:
```
PRZYKŁAD:
Teleporter → (wysyła piłkę wyżej) → Mouth (Hungry Mouth) z jedzeniem
```

#### Movers + Spawners (Generujące)
Movers mogą wysyłać nowe piłki w różne strony:
```
PRZYKŁAD:
Firecracker (spawner ognia) → Mushroom → rozprzestrzenia Fireballe po tablicy
```

### Ograniczenia Moverów
- **Nie można stawiać dwóch Obstacles (przeszkód) obok siebie** - Jump Rope i Mushroom to są obstacles
- **Teleportery nie pracują bez drugiego teleportera**
- **Cooldowny** - Mushroom potrzebuje czasu aby się zresetować
- **Placement restrictions** - Niektóre triggery mają ograniczone pozycje

### Synergenie i Bonusów z Moverami
- **Whenever you roll all agers gain one age** - Moverów można łączyć z Agerami dla dodatkowego zarobku
- **All spawners invert gravity** - Movers działają inaczej gdy grawitacja się zmienia
- **Extra ball drop** - Bonusy mogą dać dodatkowe piłki, które będą odbijać się od Moverów

### Strategia Umieszczania
1. **Górne rzędy** - Teleportery (wysyłają piłkę wysoko)
2. **Środek tablicy** - Jump Rope i Mushroom (odbijają do góry)
3. **Dolne rzędy** - Teleportery (wysyłają piłkę na górę)
4. **Krawędzie** - Dodatkowe Teleportery (zapobiegają upadkowi)

---

## 2. TRIGGERY ZARABIAJĄCE - EARNERS

### Czym są i co robią?
Triggery **Earners** (Zarabiające) to główne źródło pieniędzy w grze. Gdy piłka je trafi, zarabiają określoną ilość złota. Cel każdej rundy to zmaksymalizować obroty piłek przez te triggery.

### Rodzaje Zarabiających

#### A) Stałe Zarabiające (Fixed Earners)
Zarabiają zawsze tyle samo (bez mnożników):
- **Pinball** - $200
- **Brick** - $200
- **Bubble** - Zmienne
- **Anchor** - $800 (NAJWYŻSZA STAŁA WARTOŚĆ)

#### B) Zarabiające z Wiekiem (Age-based Earners)
Zarabiają więcej im są STARSZE:
- **Tree** - Zarabia $200, ale +$50 za każdy wiek
  - Wiek 1: $200
  - Wiek 2: $250
  - Wiek 3: $300
  - Wiek 10: $700
- **Cheese** - $200 + $20 za każdy wiek
- **Golden Clock** - Zarabia na podstawie wieku

#### C) Zarabiające Pasywnie (Passive Earners)
Zarabiają w tle bez bezpośredniego trafiania:
- **Stopwatch** - $100 za sekundę (ALE musi być trafiona aby zebrać pieniądze)
- **Investment Bonk** - Zarabia pasywnie po trafieniu
- **Windmill** - $400 za każde kolejne uderzenie

### Jak Zarabiające Współpracują z Moverami?

#### Scenariusz 1: Chains (Łańcuchy)
```
Piłka spada
    ↓
Trafia w Tree #1 - zarabia $200
    ↓
Odbija się (Mushroom)
    ↓
Trafia w Tree #2 - zarabia $200
    ↓
Odbija się (Jump Rope)
    ↓
Trafia w Tree #3 - zarabia $200
RAZEM: $600 z jedną piłką
```

#### Scenariusz 2: Age Scaling
```
Runda 1: Tree ma wiek 0 - zarabia $200
Runda 2: Tree ma wiek 1 - zarabia $250
Runda 3: Tree ma wiek 2 - zarabia $300
...
Runda 10: Tree ma wiek 9 - zarabia $650
```

### Bonusy Mnożnikowe dla Earnerów

#### Candle (Limited Trigger) - KLUCZOWY!
```
Candle (zapalone) obok Anchor
= Anchor zarabia $800 × 2 = $1600 za jedno trafienie
```

#### Rainbow
```
Piłka z Rainbow Trail
= Piłka zarabia 2x
Jeśli Tree zarabia $250, z Rainbow zarabia $500
```

#### Glue Ball / Coin Ball Effects
```
Sąsiadujące Earners +1.1x mnożnik dla każdego Glue Ball
```

### Interakcje z Limitowanymi Triggerami
- **Limited Triggers** (Candle, Campfire) mają ładunki
- Gdy ładunek zostanie zużyty, trigger "wyłącza się" i przestaje działać
- **Boon: "When limited trigger consumes charge spawn ghost ball"** - Tworzy ducha piłki

### Ograniczenia Earnerów
1. **Anchor** - Można umieścić TYLKO w dolnym rzędzie
2. **Cheese** - Piłka musi trafić aby zebrać pieniądze (nie pasywnie)
3. **Stopwatch** - Zarabia tylko gdy zostaje trafiona (musi się aktywować)
4. **Trees** - Muszą być trafione by zarobić (ale stają się starsze każdą rundę)

### Strategia Optymalizacji Zarabiania
1. **Umieść wiele Trees w górze tablicy** - Będą stare i wartościowe
2. **Umieść Anchors w dolnym rzędzie** - Bezpieczne i zawsze osiągalne
3. **Otocz ich Moverami** - Maksymalizuj ilość trafień
4. **Użyj Candle obok nich** - Podwój zarobki
5. **Umieść Rainbow** - Dalsze podwojenie

---

## 3. TRIGGERY PRZECHOWUJĄCE - HOLDERS

### Czym są i co robią?
Triggery **Holders** (Przechowujące) **łapią piłki** i przechowują je razem z towarem. Gdy się zapełnią, zarabiają pieniądze. To bardziej ZAAWANSOWANA mechanika wymagająca planowania.

### Typy Holderów

#### 1. Hungry Mouth (Głodne Usta)
**Co robi?**
- Przechowuje jedzenie które piłka nosi
- Zarabia **$1600 za każde jedzenie**
- Konsumuje jedzenie (zjada je)

**Jak używać?**
```
STRATEGY - FOOD BUILD:
1. Piłka pociera Bread (jedzenie) od Breadmaker lub na drodze
2. Piłka nosi Bread i wpada do Hungry Mouth
3. Zarabia $1600
4. Powtarza się dla każdego jedzenia

OPTIMAL PLACEMENT:
   Bread Spawner
         ↓
    Jump Rope (kieruje do Mouth)
         ↓
    Hungry Mouth ← zarabia $1600
```

#### 2. Egg Carton (Karton Jajek)
**Co robi?**
- Przechowuje jajka (do 12)
- Gdy jest PEŁNE, sąsiednie triggery zarabiają **8x mnożnik**
- Jest to MASSIVNY buff

**Jak zdobyć jajka?**
- Chicken spawner (tworzy jajka)
- Egg Ball (specjalna piłka)

**Strategia:**
```
Chicken (spawner) → tworzy jajka
         ↓
Egg Carton (przechowuje 12 jajek)
         ↓ (gdy pełne)
Anchor + Candle = $800 × 2 × 8 = $12,800 za jedno trafienie!!!
```

#### 3. Whale (Wieloryb)
**Co robi?**
- Przechowuje piłkę
- Gdy się zapełni, **wyrzuca wszystkie piłki**
- Zarabia **$800 za każdą wyrzuconą piłkę**
- Tworzy CHAOS na tablicy

**Użyteczność:**
```
CHAOS BUILD:
Whale (pełne) → wyrzuca 10 piłek
            ↓
Każda piłka trafia w różne Earners
            ↓
Ogromne zarobki z jednego Whale
```

#### 4. Piggy Bonk (Skarbonka)
**Co robi?**
- Zbiera **Coin Balls** (specjalne piłki monet)
- Zarabia **pieniądze za każdą monetę**
- Umacnia się wraz ze zdobytymi monetami

**Synergii:**
```
Cash Register (spawner) → tworzy Coin Balls
             ↓
Piggy Bonk (zbiera monety)
             ↓
Money multiplied
```

#### 5. Chef's Pan (Patelnia Szefa)
**Co robi?**
- Przechowuje **Ingredients** (składniki)
- Można łączyć różne jedzenia w przepisy
- Tworzy **Meal Triggers** (specialne triggery jedzeniowe)

**Przykład:**
```
Carry: Bread + Tomato → Chef's Pan
            ↓
Tworzy: Pizza Trigger (zarabia więcej niż osobno)
```

### Interakcje Holderów z innymi Kategoriami

#### Holders + Earners
```
Hungry Mouth (pełne) zarabia $1600
VERSUS
Tree zarabia $200-$700
= Mouth zarabia WIĘCEJ
```

#### Holders + Spawners
```
Chicken (spawner) → tworzy jajka
         ↓
Egg Carton (zbiera) → buff sąsiadów 8x
         ↓
Anchor obok (zarabia $800 × 8 = $6400!)
```

#### Holders + Mnożniki
```
Egg Carton (pełne) - buff 8x
+ Candle (obok) - buff 2x
+ Rainbow (piłka) - buff 2x
= Anchor zarabia $800 × 2 × 8 × 2 = $25,600!!!
```

### Ograniczenia Holderów
1. **Capacity (Pojemność)** - Każdy holder ma limit
2. **Specificity** - Egg Carton przyjmuje TYLKO jajka
3. **Consumption** - Jedzenie w Mouth jest konsumowane (znika)
4. **Placement** - Muszą być łatwo osiągalne dla piłek

### Boons Związane z Holderami
- **"Each holder makes five deposits"** - Holder depozytuje pieniądze 5x zamiast 1x
- **"When you remove holder deposit it"** - Otrzymasz pieniądze gdy usuniesz holder
- **"After destroying attackable gain charges"** - Ładunki dla holderów

### Strategia Maksymalizacji Holderów
1. **Umieść 2-3 Hungry Mouths** - Różne źródła jedzenia
2. **Otocz je Moverami** - Kieruj do nich piłki z jedzeniem
3. **Użyj spawnerów jedzenia** - Bread, Cheese, Tomato spawners
4. **Aktywuj Boons zwiększające depozyt** - "Five deposits per holder"
5. **Kombinuj z Egg Carton** - Dla massywnych bufów

---

## 4. TRIGGERY GENERUJĄCE - SPAWNERS

### Czym są i co robią?
Triggery **Spawners** (Generujące) **tworzą nowe piłki** lub efekty zamiast odbijać istniejące. Gdy piłka je uderzy, zamiast odbicia tworzy się NOWA piłka z nowymi właściwościami.

### Typy Spawnerów

#### 1. Firecracker (Petarda)
**Co robi?**
- Zarabia pieniądze gdy zostaje trafiona
- Tworzy **Fireballs** (ogniste piłki)
- Fireballs opadają w dół i trafiają w inne triggery

**Synergii:**
```
Firecracker → tworzy Fireballs
     ↓
Fireballs trafiają w Candle (zapala się)
     ↓
Candle zwiększa buff sąsiadów 2x
```

#### 2. Chicken (Kurczak)
**Co robi?**
- Tworzy **Egg Balls** (piłki jajek)
- Jajka trafiają w Egg Carton
- Gdy Carton pełne = buff 8x dla sąsiadów

#### 3. Brick (od dołu)
**Co robi?**
- Gdy zostaje trafiona od SPODU, tworzy **Coin Ball**
- Coin Ball trafia w Piggy Bonk
- Zarabia pieniądze za każdą monetę

**Placement:**
```
Mover (Jump Rope - odbija do góry)
         ↓
Brick (trafia od spodu)
         ↓
Tworzy Coin Ball
```

#### 4. Stormy Weather (Burzliwa Pogoda)
**Co robi?**
- Tworzy **Water Balls** (piłki wodne) od GÓRY
- Water Balls spadają w dół
- Trafiają w inne triggery, tworząc chaos

#### 5. Bomb Goblin (Goblin Bomby)
**Co robi?**
- MA **15 ZDROWIA**
- Gdy zostanie zniszczone (zaatakowane), wyrzuca **4 Fireballe lub Rock Balle**
- To jest ATTACKABLE trigger (można go niszczyć)

**Synergii:**
```
Sword (atakuje) → Bomb Goblin (zniszczy się)
         ↓
Wyrzuca 4 Fireballe
         ↓
Fireballe trafiają wszędzie = ogromne zarobki
```

### Interakcje Spawnerów z innymi Kategoriami

#### Spawners + Movers
```
Firecracker (spawner Fireballe)
     ↓
Mushroom (odbija Fireball)
     ↓
Fireball trafia w inny trigger (np. Candle)
```

#### Spawners + Holders
```
Chicken (spawner jajek) → Egg Carton (holder)
         ↓
Egg Carton pełny = buff 8x
```

#### Spawners + Earners
```
Firecracker → tworzy Fireballa
     ↓
Fireball trafia w Campfire (zapala się)
     ↓
Campfire obok Tree = Double buff
```

#### Spawners + Multipliers
```
Firecracker (spawner)
     ↓
Rainbow Trail (piłka zarabia 2x)
     ↓
Piłka trafia wszędzie = podwojone zarobki
```

### Boons Związane ze Spawnerami
- **"All spawners invert gravity"** - Fireballe i inne spadają w górę zamiast w dół (CHAOS!)
- **"Whenever a ball spawns during drop earn $800"** - Zarabiasz za każdy spawn
- **"Receipt - whenever ball spawns earn $800"** - Bezpłatne pieniądze za spawny

### Ograniczenia Spawnerów
1. **Placement restrictions** - Niektóre można stawiać tylko w pewnych miejscach
2. **Cooldowns** - Spawner potrzebuje czasu aby stworzyć następną piłkę
3. **Gravity inversion** - Gdy boon zmienia grawitację, fireballe spadają inaczej

### Strategia Maksymalizacji Spawnerów
1. **Umieść Firecrackers w centrum** - Fireballe rozchodzą się wszędzie
2. **Umieść Chickens obok Egg Carton** - Jajka wpadają do kartonu
3. **Użyj Boon "Receipt"** - Zarabiasz $800 za każdy spawn
4. **Kombinuj z Moverami** - Spawny trafiają w więcej triggerów
5. **Użyj Boon "Invert Gravity"** - Tworz chaos!

---

## 5. TRIGGERY OGRANICZONE - LIMITED TRIGGERS

### Czym są i co robią?
Triggery **Limited** (Ograniczone) mają **ładunki (charges)** które się zużywają. Gdy ładunek się skończy, trigger **przestaje działać** aż do zresetowania.

### Typ 1: Candle (Świeca) - NAJWAŻNIEJSZY!

**Co robi?**
- Gdy zostaje **zapalone**, sąsiednie triggery zarabiają **2x mnożnik**
- Ma **1 ładunek** na rundę
- **Musi być zapalone** aby działać

**Jak zapala się Candle?**
- Piłka nosi **Torch** (pochodnię)
- Piłka nosi **Fireball** (jest już w ogniu)
- Piłka trafia w **Campfire** (zapalającą pochodnię)

**Strategia:**
```
Campfire (tworzy Fireball)
     ↓ (piłka ma ogień)
Candle (zapala się)
     ↓
Sąsiednie triggery (np. Anchor) zarabiają 2x
```

**Placement:**
```
    Tree (zarabia $200) - zarabia $400 z Candle!
         ↓
    CANDLE (zapalone)
         ↓
    Anchor (zarabia $800) - zarabia $1600 z Candle!
```

#### Typ 2: Campfire (Ognisko)

**Co robi?**
- Tworzy **Fireball** gdy zostaje trafiona
- Współpracuje z Candle
- Może zapalać sąsiednie triggery "palne"

**Użyteczność:**
```
Campfire zapalony → Fireball
         ↓
Fireball trafia w Candle
         ↓
Candle zapala się = 2x buff dla sąsiadów
```

#### Typ 3: Limited Trigger + Charges System

**Co to jest "charge"?**
- Limited trigger ma X ładunków
- Za każdym razem gdy jest trafiony, zużywa 1 ładunek
- Gdy ładunki się skończą, trigger "odłącza się"

**Boon: "Whenever you roll all limited triggers gain one age"**
- Wszystkie Limited triggery się "starzeją"
- Mogą zarabiać więcej lub mieć inne efekty

**Boon: "Whenever limited trigger consumes charge spawn ghost ball"**
- Za każdy zużyty ładunek tworzy się GHOST BALL
- Ghost Ball pływa do góry automatycznie

### Interakcje Limited Triggers z innymi Kategoriami

#### Limited + Earners
```
Candle (zapalone) obok Tree
= Tree zarabia $200 × 2 = $400 za trafienie
```

#### Limited + Holders
```
Candle (zapalone) obok Egg Carton (pełne)
= Buff 2x + Buff 8x = 16x mnożnik!!
```

#### Limited + Spawners
```
Candle (zapalone) obok Firecracker
= Firecracker tworzy więcej Fireballów?
```

### Ograniczenia Limited Triggers
1. **Ładunki się zużywają** - Po X trafień, trigger wyłącza się
2. **Muszą być "aktywowane"** - Candle musi być zapalone
3. **Cooldowny** - Między ładunkami jest czas oczekiwania
4. **Placement zależny** - Muszą być obok targetów

### Strategia Maksymalizacji Limited Triggers
1. **Umieść Candle centralne** - Otocz ją najlepszymi Earnerami
2. **Zapewnij stały dostęp ognia** - Campfire + Torch
3. **Ładuj ładunkami** - Boon "all limited triggers gain charge when placed"
4. **Monitoruj ładunki** - Wiesz kiedy się skończą
5. **Kombinuj z Ghost Balls** - Za każdy ładunek nowa piłka

---

## 6. PRZEDMIOTY DO NOSZENIA - CARRIABLES

### Czym są i co robią?
Triggery **Carriables** (Noszalne) to przedmioty które **piłka może nosić**. Mogą zmienić właściwości piłki lub tworzyć specjalne efekty.

### Typy Carriables

#### Jedzenie (Food)
- **Bread** - Nada piłce "jedzenie"
- **Cheese** - Zarabia $200 + $20 za wiek
- **Tomato** - Nada piłce "warzywo"
- **Eggplant** - Nada piłce "bakłażan"

**Gdzie trafiają?**
```
Piłka nosi Bread
     ↓
Trafia w Hungry Mouth
     ↓
Zarabia $1600 za jedzenie
```

#### Specjalne Przedmioty
- **Torch** (Pochodnia) - Piłka jest traktowana jak FIREBALL
- **Map** (Mapa) - Szansa na zdobycie tajemnicy
- **Hat** (Kapelusz) - Gdy tworzy Coin Ball, tworzy drugi
- **Jungle Hat** - Zarabia $800 gdy byłaby zniszczona
- **Sword** - Zadaje $3 dodatkowego damage atakowanym

#### Przepisy (Recipes)
- **Chef's Pan** - Łączy Bread + Cheese = nowy efekt

### Interakcje Carriables z innymi Kategoriami

#### Carriables + Holders
```
Piłka nosi Bread → Trafia w Hungry Mouth
Zarabia $1600
VERSUS
Piłka bez Bread → Trafia w Hungry Mouth
Zarabia $0 (Mouth potrzebuje jedzenia!)
```

#### Carriables + Spawners
```
Piłka nosi Torch (pochodnia)
     ↓
Trafia w Firecracker (spawner)
     ↓
Tworzy Fireballa (bo piłka już ma ogień)
```

#### Carriables + Boons
- **"Whenever ball exits top spawn fish ball for each carriable"** - Za każdy noszony przedmiot tworzy się Fish Ball

### Ograniczenia Carriables
1. **Piłka może nosić tylko 1-2 przedmioty** - Limit pojemności
2. **Znikają po trafieniu** - Gdy trafia w trigger, przedmiot się zużywa
3. **Placement specificity** - Tylko niektóre triggery akceptują pewne przedmioty

### Strategia Maksymalizacji Carriables
1. **Zbieraj Bread od spawnerów** - Dla Hungry Mouths
2. **Nosi Torch** - Aby aktywować Candle
3. **Kombinuj z Food**  - Do przygotowywania przepisów
4. **Zbieraj specialne przedmioty** - Map, Hat, Sword

---

## 7. SYNERGICZNE MNOŻNIKI - SYNERGY & MULTIPLIERS

### Czym są mnożniki?
Mnożniki to efekty które **PODMNAŻAJĄ zarobki** triggerów. Zamiast zarabiać $200, zarabiasz $400, $800, itd.

### Typ 1: Candle (Świeca) - 2x
**Sąsiednie triggery zarabiają 2x gdy Candle jest zapalone**

```
Bez Candle:        Z Candle:
Anchor: $800       Anchor: $1600
Tree: $250         Tree: $500
```

### Typ 2: Rainbow (Tęcza) - 2x
**Piłka z Rainbow Trail zarabia 2x wszędzie**

```
Piłka bez Rainbow:  Piłka z Rainbow:
Tree: $200         Tree: $400
Anchor: $800       Anchor: $1600
Stopwatch: $100/s  Stopwatch: $200/s
```

### Typ 3: Glue Ball - +1.1x
**Sąsiadujące triggery zarabiają +1.1x na każdy Glue Ball**

```
1 Glue Ball: Anchor $800 × 1.1 = $880
2 Glue Balls: Anchor $800 × 1.2 = $960
3 Glue Balls: Anchor $800 × 1.3 = $1040
```

### Typ 4: Egg Carton (Pełne) - 8x
**Sąsiednie triggery zarabiają 8x gdy Carton pełny (12 jajek)**

```
Anchor obok Egg Carton:
$800 × 8 = $6400 za jedno trafienie!!!
```

### Kombinowanie Mnożników
```
Anchor $800
× Candle (obok) = 2x = $1600
× Egg Carton (pełne, obok) = 8x = $12,800
× Rainbow (piłka) = 2x = $25,600 PER HIT!!!
```

**To jest GAME-BREAKING synergii!**

### Jak Stworzyć Optymalne Mnożniki
1. **Umieść Candle w centrum**
2. **Otocz ją Anchors** - Dla maksymalnych zarobków
3. **Zbierz Egg Carton obok** - Dla 8x buffu
4. **Spróbuj zdobyć Rainbow** - Dla dodatkowych 2x
5. **Zarabiaj $25,600+ per piłka!**

---

## 8. MODYFIKATORY GLOBALNE (TRIBULATIONS) - JAK ODBLOKOWYWAĆ I UŻYWAĆ

### Czym są Tribulations?
**Tribulations** to WYZWANIA GLOBALNE które **zmieniają zasady gry na całej tablicy**. Są OBOWIĄZKOWE - musisz je pokonać aby postępować.

### Jak Odblokowywać Tribulations?
1. **Przejdź runę zwykle** - Pokonaj 3 Elders
2. **Odblokuj nowe Tribulations** - Za każdym razem pojawia się nowe wyzwanie
3. **Nie można ich uniknąć** - Pojawią się automatycznie w następnych rundach

### Gdzie są dostępne?
```
BOARD PROGRESSION:
Pyramid (Initiate) → Fishing → Pinball → Danger Wheel → Slot Machine

DIFFICULTY PROGRESSION:
Normal → Ballionaire+ → Ballionaire++
```

### Kiedy się włączają?
**Po każdym pokonaniu Eldora (każda runda niższego poziomu):**
1. Pokonujesz Tribute #1 = Tribulation #1 pojawia się
2. Pokonujesz Tribute #2 = Tribulation #2 pojawia się
3. Pokonujesz Tribute #3 = Tribulation #3 pojawia się
4. **Wszystkie trzy są aktywne jednocześnie!**

### Lista Tribulations i Jak Działają

#### 1. Burden of Avarice (Ciężar Chciwości)
**Co robi?**
- Musisz zarobić określoną ilość pieniędzy
- Jeśli nie zarobisz wystarczająco, **tracisz WSZYSTKIE pieniądze**
- Po tej rundy niestety zaczynasz od nowa

**Przykład:**
```
Burden of Avarice: Must earn $10,000 by drop 7
Jeśli zarobisz $9,999 = TRACISZ WSZYSTKO
Jeśli zarobisz $10,000+ = OK, przechodzisz
```

**Strategia:**
- Buduj mocne synergii zarabiające pieniądze
- Maksymalizuj triggery zarabiające
- Używaj Candle + Rainbow dla multiplierów

#### 2. Burden of Predation (Ciężar Drapieżności)
**Co robi?**
- Pojawia się BOSS - Attackable Trigger (np. Bomb Goblin, Wyvern)
- Musisz go **zniszczyć (zaatakować)** do ostatniej rundy
- Jeśli go nie zniszczysz = tracisz WSZYSTKIE pieniądze

**Przykład:**
```
Burden of Predation: Bomb Goblin (15 HP) - destroy by drop 7
- Dodaj Sword triggery (atakują)
- Trafiaj Bomba Goblina Swordami
- 15 HP ÷ 1 damage per Sword = 15 trafień potrzeba
```

**Strategia:**
- Dodaj Sword triggery
- Dodaj atakujące triggery (Axe, itp.)
- Kieruj piłki w Attackable trigger
- Niszcz go co rundę

#### 3. Cool Downs 200% Longer (Cooldowny 200% Dłuższe)
**Co robi?**
- LIMITED TRIGGERS działają 3x dłużej
- Candle będzie zapala się rzadko
- Spawners będą tworzyć piłki wolniej

**Przykład:**
```
Bez Tribulation:
- Candle zapala się co 2 sekundy
- Firecracker tworzy Fireball co 1 sekundy

Z Tribulation (200% longer):
- Candle zapala się co 6 sekund (3x dłużej)
- Firecracker tworzy Fireball co 3 sekundy (3x dłużej)
```

**Strategia:**
- Zamiast Limited Triggers, użyj Fixed Earners (Trees, Anchors)
- Zbierz wiele piłek - one same będą trafiać
- Maksymalizuj Holders zamiast Limited Triggers

#### 4. Smoke Covers Board (Dym Pokrywa Tablicę)
**Co robi?**
- LOSOWE triggery są ukryte DYMEM
- Nie możesz ich zobaczyć
- Ale piłka może je jeszcze trafiać (niewidoczna)

**Strategia:**
- Nie zaplanuj dokładnie
- Polegaj na szczęściu
- Umieść dużo triggery aby trafić w coś

#### 5. Limited Triggers Gain One Cool Down Per Load (Cooldowny Ograniczone)
**Co robi?**
- Limited Triggers zyskują dodatkowy cooldown
- Są jeszcze mniej dostępne

### Jak Odblokować Nowe Tribulations?

**Automatycznie:**
- Po każdym pokonaniu Eldora pojawia się nowy Tribulation
- Nie musisz nic robić - pojawia się sam

**Poziomy trudności:**
1. **Normal** - Standardowe Tribulations
2. **Ballionaire+** - TRUDNIEJSZE Tribulations
3. **Ballionaire++** - BARDZO TRUDNE Tribulations
   - Wymagania zarobków są **2x wyższe**
   - Tribute 1: $500 → $1000
   - Tribute 2: $2500 → $5000
   - Tribute 3: $10,000+ → $20,000+

### Jak Się Włączają na Tablicy?

```
TIMELINE RUNDY:

Tribute 1 (earn $500) + Tribulation #1 (Burden of Avarice: $5000)
         ↓ (pokonaj oba)
Tribute 2 (earn $2500) + Tribulation #1 + Tribulation #2 (Burden of Predation)
         ↓ (pokonaj wszystkie)
Tribute 3 (earn $10000) + Tribulations #1 + #2 + #3 (Cool Downs 200% Longer)
         ↓ (pokonaj wszystkie)
WYGRANA!
```

### Strategia Pokonywania Tribulations

#### Dla Burden of Avarice
1. **Buduj early** - Zacznij zbierać pieniądze od rundy 1
2. **Maksymalizuj synergie** - Candle + Earners
3. **Zbierz multipliers** - Rainbow, Egg Carton
4. **Podwajaj zarobki** - Każde little counts

#### Dla Burden of Predation
1. **Dodaj Sword triggery** - Ataki!
2. **Umieść je strategicznie** - Przy Attackable Trigger
3. **Kieruj piłki do niego** - Za każdą runę
4. **Lichej jak możesz HP** - 1 damage per run

#### Dla Cool Downs 200% Longer
1. **Nie polegaj na Limited Triggers**
2. **Zbierz dużo Fixed Earners** - Trees, Anchors
3. **Spawnuj wiele piłek** - Spawners
4. **Polegaj na liczbie, nie na synergiach**

### Jak Się Włączają w Różnych Trybach Difficults?

```
NORMAL MODE:
- 1 łatwe Tribulation na runę
- Wymagania standardowe
- Możliwość wygrania zwykłą strategią

BALLIONAIRE+ MODE:
- 2 średnie Tribulations na runę
- Wymagania 1.5x wyższe
- Wymaga lepszej strategii

BALLIONAIRE++ MODE:
- 3 trudne Tribulations na runę
- Wymagania 2x wyższe
- Wymaga zaawansowanej strategii
- Tribulations są HARD difficulty również
```

---

## 9. BONUSY PERMANENTNE NA RUNĘ (BOONS) - SYSTEM WYBORU

### Czym są Boons?
**Boons** to permanentne modyfikatory które **obowiązują CAŁĄ RUNDĘ**. Wybierasz je po każdym pokonaniu Eldora (Tributto).

### Gdzie Pojawia Się Wybór?
```
TIMELINE:
1. Pokonujesz Tribute #1
2. Pojawia się SCREEN WYBORU BOONÓW
3. Musisz wybrać 1 z 3 opcji
4. Ten Boon jest aktywny AŻ DO KOŃCA RUNDY
5. Gdy się kończy runda = Boon znika
6. Następna runda = Nowy Boon do wyboru
```

### Jak Działają Boons?

#### 1. Whenever You Roll All Limited Triggers Gain One Age
**Co robi?**
- Limited Triggers (Candle, Campfire) się STARZEJĄ
- Mogą zarabiać więcej lub mieć inne efekty

**Efekt:**
```
Candle bez age = buff 2x
Candle + age 1 = buff 2.5x
Candle + age 5 = buff 5x?
(nie wiemy dokładnego skalowania, ale efekt jest POZYTYWNY)
```

#### 2. Whenever You Remove a Trigger Gain an Extra Choice
**Co robi?**
- Gdy usuniesz trigger, zamiast 3 opcji draft dostaniesz 4 opcje
- DODATKOWY WYBÓR!

**Efekt:**
```
Normalnie: 3 triggery do wyboru
Z Boonem: 4 triggery do wyboru
= Lepsze szanse na zdobycie potrzebnego triggera
```

#### 3. Whenever a Limited Trigger Consumes Charge Spawn Ghost Ball
**Co robi?**
- Limited Trigger używa ładunek = tworzy się GHOST BALL
- Ghost Ball pływa do góry automatycznie

**Efekt:**
```
Candle (użyła ładunek) → Tworzy Ghost Ball
Ghost Ball lata do góry → Trafia w inne triggery
= Dodatkowe zarobki GRATIS
```

#### 4. Immediately Gain Five Removals
**Co robi?**
- Dostaniesz 5 dodatkowych usunięć
- Możesz usunąć 5 złych triggerów

**Efekt:**
```
Normalnie: 0 usunięć
Z Boonem: 5 usunięć
= Możesz wyczyścić słabą tablicę
```

#### 5. Immediately Gain Five Rolls
**Co robi?**
- Dostaniesz 5 dodatkowych rollów
- Możesz przerolować 5 razy drafty

**Efekt:**
```
Normalnie: 0 rollów
Z Boonem: 5 rollów
= Lepsze szanse na dobry trigger
```

#### 6. Receipt - Whenever a Ball Spawns During Drop Earn $800
**Co robi?**
- Za KAŻDY spawn piłki zarabiasz $800
- Spawn = Firecracker, Chicken, itp.

**Efekt:**
```
5 spawnów w rundzie = $800 × 5 = $4000 GRATIS
```

**To jest MASSIVELY OP z Spawner builda!**

#### 7. After Each Tribute Gain Animal Trigger Draft
**Co robi?**
- Po każdym pokonaniu Eldora dostaniesz ANIMAL TRIGGER
- Chicken, Frog, Rabbit, itp.

**Efekt:**
```
Automatycznie dostajesz zwierzę
= Bez konieczności czekania na draft
= Możesz budować wokół zwierząt
```

#### 8. Whenever You Remove a Trigger Each Adjacent Trigger Gains 1.1x MT
**Co robi?**
- Gdy usuniesz trigger, sąsiednie triggery zarabiają 1.1x

**Efekt:**
```
Usuniesz trigger obok Anchor
= Anchor zyskuje +1.1x mnożnik
= Zarabia $880 zamiast $800
```

#### 9. Agers Age Twice as Fast
**Co robi?**
- Trees i inne Agers się starzeją 2x szybciej

**Efekt:**
```
Runda 1: Tree age 1 (zarabia $250)
Runda 2: Tree age 3 (zarabia $350)
Runda 3: Tree age 5 (zarabia $450)
= Szybciej rosną zarobki
```

#### 10. Whenever You Reroll All Agers Gain One Age
**Co robi?**
- Za każdy reroll, Agers się starzeją

**Efekt:**
```
Normalne aging + Extra aging z rerollów
= Superbly stare Trees = MASSIVE zarobki
```

### Strategia Wyboru Boons

#### Early Game (Rundy 1-2)
- Weź **"Gain 5 Rolls"** - Potrzebujesz dobrych triggerów
- Weź **"Gain 5 Removals"** - Czysz złą tablicę
- Weź **"Receipt"** - Zarabiaj za spawny

#### Mid Game (Rundy 3-4)
- Weź **"Remove Trigger Gain Extra Choice"** - Lepsze drafty
- Weź **"Agers Age 2x Fast"** - Trees zarabiają więcej
- Weź **"Ghost Ball Spawn"** - Dodatkowe piłki

#### Late Game (Rundy 5+)
- Weź **"Receipt"** - Ogromne zarobki ze spawnerów
- Weź **"Remove Trigger 1.1x MT"** - Multiplier stackowanie
- Weź **"Animal Trigger Draft"** - Dodatkowe zwierzęta

### Podsumowanie Systemu Boons
1. **Boon pojawia się po każdym Tribute**
2. **Musisz wybrać 1 z 3 opcji**
3. **Boon jest aktywny AŻ DO KOŃCA RUNDY**
4. **Następna runda = nowy Boon**
5. **Boonów nie można przenosić między rundami**

---

## PODSUMOWANIE - PEŁNY SYSTEM GRY

```
KAMPANIA RUNDY:

1. START RUNDY
   ├─ Tribulacja #1 (Burden of Avarice)
   ├─ Musisz zarobić $500 w 7 dropach
   └─ Wybierz 1 z 3 Boons na tę rundę

2. KAŻDY DROP (7 razy)
   ├─ Upuść piłkę
   ├─ Trafia w triggery na tablicy
   ├─ Zarabiasz pieniądze
   └─ Wybierz 1 trigger do dodania

3. PO RUNDY #1
   ├─ Pokonałeś Eldora!
   ├─ Zarabiłeś $500+
   └─ Tribulacja #2 się pojawia

4. RUNDY #2
   ├─ 2 Tribulacje są aktywne!
   ├─ Musisz zarobić $2500
   ├─ Tribute 2 Tribulations
   └─ Wybierz NOWY Boon

5. PO RUNDY #2
   ├─ Tribulacja #3 pojawia się
   └─ Wszystkie 3 są aktywne!

6. RUNDY #3
   ├─ 3 Tribulacje naraz!!
   ├─ Musisz zarobić $10,000+
   ├─ Wybierz znów NOWY Boon
   └─ To jest FINAL BOSS runda

7. PO RUNDY #3
   ├─ Jeśli wygrałeś wszystkie 3
   ├─ JESTEŚ BALLIONAIRE!
   └─ Gra się kończy (możesz grać dalej na +difficulty)
```

### Interakcje Między Systemami
```
TRIGGERY + MNOŻNIKI + TRIBULACJE + BOONS = GAME

Przykład Winning Strategy:
- Użyj Early Game Boons do budowy tablic
- Zazbieraj Trees, Anchors (Earners)
- Otocz Candle (Limited) dla 2x buffu
- Zbierz Rainbow (2x) dla 2x buffu
- Pokonaj Tribulations w odpowiedni sposób:
  * Avarice: Zarabiaj dużo
  * Predation: Atakuj bossa
  * Cool Downs: Ignoruj Limited, używaj Fixed
- Wybieraj Boons które wspierają twoją strategię
- PO 3 rundach = WYGRANA!
```

---

## KONIEC PRZEWODNIKA

Ten przewodnik opisuje **WSZYSTKIE** kategorie i systemy. Każda kategoria działa razem, tworząc kompleksowy system gry w Ballionaire.
