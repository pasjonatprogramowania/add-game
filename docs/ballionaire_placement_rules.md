# BALLIONAIRE - KOMPLETNY PRZEWODNIK PLACEMENT RULES & OGRANICZENIA

## 1. PODSTAWOWE ZASADY UMIESZCZANIA (PLACEMENT)

### Rozmiar Tablicy
- **Tablica zawiera X kolumn Y wierszy**
- **Liczba triggerów na tablicy jest OGRANICZONA**
- **Każde trigger zajmuje 1 SLOT**
- **Nie można umieścić tych samych triggerów w 2 miejscach jednocześnie** (jedna instancja per runda)

### Tworzenie Triggerów na Draftach
```
Po każdym dropie:
1. Otrzymasz DRAFT (wybór 3 triggerów)
2. Wybierasz 1 trigger
3. Masz 2 opcje:
   - PLACE (umieść na tablicy)
   - SKIP (pomiń)
```

---

## 2. PLACEMENT RESTRICTIONS - OGRANICZENIA UMIESZCZANIA

### Kategoria: OBSTACLES (Przeszkody)

**Czym są Obstacles?**
- Triggery które są przeszkodami dla innych triggerów
- **Jump Rope** (Skakaniec)
- **Mushroom** (Grzyb)
- Inne triggery które mają "collision"

**ZASADA PODSTAWOWA - NIE MOŻNA STAWIAĆ OBOK SIEBIE:**
```
ZAKAZANE:
Jump Rope    Mushroom
    ↓
ERROR: "Obstacle placed next to another obstacle!"

Musisz pozostawić co najmniej 1 SLOT między nimi!

DOZWOLONE:
Jump Rope  [Empty]  Mushroom
       ↓  ↑
   1 slot między nimi
```

**Dlaczego ta zasada istnieje?**
- Dwa obstacles obok siebie mogłyby się "zablokować"
- Piłka nie mogłaby normalnie odbić się
- System fizyki byłby zbyt chaotyczny

### Kategoria: BOTTOM ROW ONLY (Tylko Dolny Rząd)

**Triggery które mogą być TYLKO w dolnym rzędzie:**
- **Anchor** ($800) - Może być TYLKO na dnie!
- Niektóre inne triggery mogą mieć tę zasadę

**ZASADA:**
```
ZAKAZANE:
Anchor w górze
Anchor w środku

DOZWOLONE:
Anchor w dnie (bottom row)

Dlaczego?
- Anchor zarabia $800, ale ma bardzo krótki "reach"
- Musi być nisko aby piłka mogła go trafić
```

**Praktyka:**
```
POPRAWNE UMIESZCZENIE:
     
     
===== (bottom row)
[Anchor]
```

### Kategoria: ADJACENT ONLY (Tylko Obok Czegoś)

**Triggery które muszą być OBOK konkretnego triggera:**

#### Candle (Świeca)
```
MUSI być OBOK:
- Fireballów (aby się zapalić)
- Campfire (aby się zapalić)
- Torcha (aby mieć ogień)

POPRAWNE:
Campfire
   ↓
Candle ← zapala się

BŁĘDNE:
Candle [EMPTY] [EMPTY] Campfire
   ↓
Candle nie będzie zapalona (za daleko!)
```

#### Egg Carton (Karton Jajek)
```
MUSI być OBOK:
- Chicken (spawner jajek)
- Nest (spawner jajek)

POPRAWNE:
Chicken
   ↓
Egg Carton ← zbiera jajka

BŁĘDNE:
Egg Carton [5 slotsów dalej] Chicken
```

#### Limited Triggers (Ograniczone - Bonusy Sąsiednich)

**Boon: "Whenever limited trigger is placed adjacent to another limited trigger they both gain free charges"**
```
POPRAWNE:
Candle - Campfire
   ↓ (obok siebie)
Oba zyskują EXTRA CHARGES!

BŁĘDNE:
Candle [1 slot] Campfire
```

### Kategoria: SPECIFIC COLUMN/ROW (Konkretna Kolumna/Rząd)

**Niektóre triggery mogą mieć placement restrictions dla konkretnych kolumn:**

#### Brick (Cegła) - Musí być Pod Moverami
```
IDEA:
Mover (np. Jump Rope)
    ↓
Brick (pod spodem)
    ↓
Piłka trafia od DOŁU = tworzy Coin Ball!

ZAKAZANE:
Brick na górze bez niczego pod spodem

DOZWOLONE:
Brick POD Moverem
```

#### Cactus (Kaktus) - Umieszczenie Strategiczne
```
ZAKAZANE:
Cactus obok wartościowych triggerów
(zniszczył by piłkę, zepsuło synergię)

DOZWOLONE:
Cactus w ROGU tablicy
(gdzieś gdzie piłka rzadko wpada)
```

---

## 3. SYNERGY PLACEMENT - UMIESZCZANIE DLA SYNERGII

### Typ 1: Candle + Earners (Świeca + Zarabiające)

**OPTYMALNE UMIESZCZENIE:**
```
    Anchor
      ↓
Tree-Candle-Anchor
      ↓
    Tree

WYJAŚNIENIE:
- Candle w CENTRUM
- Otoczone na 4 strony EARNERAMI
- Każdy zarabia 2x gdy Candle zapalona
- Total: 4 directional buff!
```

**BŁĘDNE UMIESZCZENIE:**
```
Candle osamotniała
Candle w rogu
Candle bez bezpośredniego dostępu do ognia
= Candle nie będzie zapalona
```

### Typ 2: Food Build (Budowa Jedzenia)

**OPTYMALNE UMIESZCZENIE:**
```
Bread Spawner
      ↓
 Jump Rope (kieruje)
      ↓
Hungry Mouth ← zarabia $1600

VERTYKALNE:
- Spawner na górze
- Mover w środku
- Holder na dnie
```

**BŁĘDNE UMIESZCZENIE:**
```
Hungry Mouth na górze
Bread Spawner na dnie
(piłka nigdy nie dotrze do Mouth)
```

### Typ 3: Egg Carton Build (Budowa Kartonu Jajek)

**OPTYMALNE UMIESZCZENIE:**
```
    Chicken
       ↓
Egg Carton ← zbiera jajka
       ↓
   Anchor ← zarabia 8x gdy pełne

VETICAL ALIGNMENT:
- Spawner (Chicken) wysoko
- Holder (Egg Carton) pośrodku
- Earner (Anchor) nisko
```

**KLUCZOWE:**
- Jajka muszą WPAŚĆ do Cartonu (gravitacja!)
- Anchor musi być nisko aby benefit 8x działał
- Wszystkie 3 muszą być w LINE lub ADJACENT

### Typ 4: Spawner Cascade (Kaskada Spawnerów)

**OPTYMALNE UMIESZCZENIE:**
```
Firecracker (spawner)
      ↓
Mushroom (mover)
      ↓
Candle (limited)
      ↓
Anchor (earner)

KASKADA:
- Spawner tworzy Fireballa
- Mover odbija go
- Candle zapalania się (2x)
- Anchor zarabia $1600
```

---

## 4. PLACEMENT CONFLICTS (KONFLIKTY UMIESZCZANIA)

### Problem: Dwa Obstacles Obok Siebie

**BŁĄD:**
```
SLOT: [Mushroom][Jump Rope][Empty]
      
ERROR: "Obstacle placed next to another obstacle!"
```

**ROZWIĄZANIE:**
```
SLOT: [Mushroom][Empty][Jump Rope]
      
      lub

SLOT: [Jump Rope][Empty][Mushroom]
```

### Problem: Anchor w Górze

**BŁĄD:**
```
[Empty]
[Anchor]
[Empty]

ERROR: "Anchor can only be placed in bottom row!"
```

**ROZWIĄZANIE:**
```
[Empty]
[Empty]
[Anchor] ← bottom row
```

### Problem: Trigger Daleko od Adjacent Requirementa

**BŁĄD:**
```
Candle [EMPTY][EMPTY][EMPTY] Firecracker

RESULT: Candle nigdy się nie zapali
(Fireball musi być BLISKO aby zapalić)
```

**ROZWIĄZANIE:**
```
Candle
  ↓ (OBOK)
Campfire

RESULT: Candle zapalona!
```

### Problem: Brak SLOT na Umieszczenie

**BŁĄD:**
```
[Trigger][Trigger][Trigger][Trigger][Trigger]
(Tablica pełna, nie ma miejsca)

ERROR: "Board is full! Cannot place trigger!"
```

**ROZWIĄZENIE:**
- Użyj REMOVAL (usuń trigger)
- Wtedy będzie slot na nowy trigger

---

## 5. REMOVAL STRATEGY - STRATEGIA USUWANIA

### Kiedy Używać Removals?

```
1. ZŁE TRIGGERY NA TABLICY
   - Cactus w "traffic lane"
   - Mushroom blokujący drogę
   → REMOVE IT!

2. BRAK MIEJSCA NA NOWY TRIGGER
   - Tablica pełna
   → Remove cokolwiek aby zrobić miejsce

3. ZMIANA SYNERGII
   - Chcesz inną budowę
   → Remove old, make space for new
```

### Ile Removals Mam?

**Standardowo:**
```
Na START rundy: 0 Removals

ZDOBYWASZ Removals z:
- Boonów: "Immediately gain 5 removals"
- Special Triggers: "When placed gain 1 removal"
- Bonusów: Za każde skipped trigger
```

### Co Się Dzieje Gdy Usunę Trigger?

```
PRZED:
[Mushroom]
   ↓
Zarabia: $0 (brak wartości)

USUWAM (Remove):
[EMPTY]
   ↓
Dostaję: 1 Extra Draft do wyboru
          (nowy trigger!)

PO:
[Candle] ← nowy trigger!
   ↓
Zarabia: 2x dla sąsiadów!
```

### Boon: "Whenever You Remove a Trigger Gain Extra Choice"

```
NORMALNIE:
Remove → 3 trigery do wyboru

Z BOONEM:
Remove → 4 triggery do wyboru!
         (lepsze szanse na GOOD trigger)
```

---

## 6. SPECIAL PLACEMENT RULES - SPECJALNE ZASADY

### Teleportery (Teleporters)

**ZASADA #1: Muszą być PARAMI**
```
POTRZEBNE:
Teleporter #1
    +
Teleporter #2

BŁĄD:
Samotny Teleporter
= Nie będzie się teleportować!

DLACZEGO?
- Teleporter wysyła piłkę do innego teleportera
- Bez pary = nigdzie się nie wysyła
```

**ZASADA #2: Kierunek Jest WAŻNY**
```
POPRAWNE:
Teleporter (na DNIE)
      ↓
Teleporter (na GÓRZE)
= Piłka wpada na dnie, wyskakuje na górze

BŁĘDNE:
Teleporter (na GÓRZE)
      ↓
Teleporter (na GÓRZE)
= Teleporter wysyła piłkę do siebie?
```

### Limited Triggers (Ograniczone Triggery)

**ZASADA: Mają Cooldowny**
```
Candle zapala się
     ↓ (zużywa 1 ładunek)
Cooldown 3 sekund
     ↓
Candle może się zapalić znowu

UMIESZCZENIE STRATEGICZNE:
- Umieść obok Spawnerów
- Spawner będzie tworzyć nowe piłki
- One będą zapalać Candle wielokrotnie
```

### Bomb Goblin (Bomby Goblina) - Attackable

**ZASADA: Musi być Dostępny do Ataku**
```
POPRAWNE:
Bomb Goblin w CENTRUM
(łatwo dostępny dla Sword-ów)

BŁĘDNE:
Bomb Goblin w rogu
(trudno go zaatakować)
```

**STRATEGIA:**
```
Sword (atak)
   ↓
Bomb Goblin ← musi być BLISKO
   ↓
Zniszczony = +4 Fireballe!
```

---

## 7. MOVEMENT & GRAVITY - KIERUNEK PIŁEK

### Normal Gravity (Normalna Grawitacja)

```
Piłka pada ZE GÓRY
      ↓
Trafia w Triggery
      ↓
Odbija się na boki
      ↓
Pada do DNA tablicy
```

### Invert Gravity (Odwrócona Grawitacja)

**Boon: "All Spawners Invert Gravity"**
```
NORMALNIE:
Firecracker → Fireball pada na DÓŁ

Z BOONEM (Invert):
Firecracker → Fireball pnie na GÓRĘ!

PLACEMENT CONSIDERATION:
- Spawners powinny być na GÓRZE
- Fireballe będą latać w GÓRĘ
- Trafiać w triggery POWYŻEJ
```

### Teleporter Gravity

```
Piłka wpada w Teleporter
      ↓
TELEPORTUJE
      ↓
Wyskakuje z drugiego Teleportera
      ↓
ZMIENIA KIERUNEK!
```

---

## 8. PRAKTYCZNE PRZYKŁADY - PLACEMENT GUIDE

### Przykład #1: Early Game Setup

```
[Empty]  [Bread]   [Empty]
[Jump Rope][Tree]  [Jump Rope]
[Hungry Mouth][Anchor][Hungry Mouth]

WYJAŚNIENIE:
- Bread spawner na górze
- Jump Ropes pośrodku (moverów)
- Hungry Mouths na dnie (collectors)
- Anchor zarabia
```

### Przykład #2: Mid Game - Candle Build

```
[Empty]   [Empty]   [Empty]
[Tree]  [Candle]    [Tree]
[Anchor] [Empty]    [Anchor]

WYJAŚNIENIE:
- Candle w CENTRUM
- 4 strony: Tree, Tree, Anchor, Anchor
- Wszystkie zarabiają 2x
- Campfire musi być OBOK aby zapalić
```

### Przykład #3: Egg Carton Build

```
[Empty]  [Chicken]  [Empty]
[Empty] [Egg Carton] [Empty]
[Anchor] [Empty]    [Anchor]

WYJAŚNIENIE:
- Chicken na GÓRZE
- Jajka spadają do Cartonu
- Anchor poniżej (zarabia 8x)
```

### Przykład #4: Teleporter Corridor

```
[Teleporter] [Empty] [Tree]
[Empty]      [Empty] [Anchor]
[Teleporter] [Jump Rope] [Bomb Goblin]

WYJAŚNIENIE:
- Górny Teleporter wysyła piłkę do dolnego
- Piłka odbija się od Jump Rope
- Trafia w Tree i Anchor
- Bomb Goblin na dnie (safety backup)
```

---

## 9. COMMON MISTAKES - CZĘSTE BŁĘDY

### Błąd #1: Dwa Obstacles Obok Siebie
```
❌ BŁĘDNIE:
[Jump Rope][Mushroom]

✅ POPRAWNIE:
[Jump Rope][Empty][Mushroom]
```

### Błąd #2: Anchor W Górze
```
❌ BŁĘDNIE:
[Anchor] ← górny rząd

✅ POPRAWNIE:
[Empty]
[Empty]
[Anchor] ← bottom row
```

### Błąd #3: Samotny Teleporter
```
❌ BŁĘDNIE:
[Teleporter] ← sam

✅ POPRAWNIE:
[Teleporter]
[...]
[Teleporter] ← para!
```

### Błąd #4: Candle Daleko od Ognia
```
❌ BŁĘDNIE:
[Candle][Empty][Empty][Campfire]
         ↓
Candle nigdy się nie zapali

✅ POPRAWNIE:
[Candle]
[Campfire] (obok)
           ↓
Candle zapala się!
```

### Błąd #5: Cactus w Drodze Ruchu
```
❌ BŁĘDNIE:
[Bread]
[Cactus] ← zniszczy piłkę!
[Mouth]

✅ POPRAWNIE:
[Bread]
[Jump Rope]
[Mouth]

[Empty][Empty][Cactus] ← w rogu
```

---

## 10. BOARD MANAGEMENT - ZARZĄDZANIE TABLICĄ

### Kiedy Tablicy Się Mają Miejsce:

**Sytuacja #1: Tablica Pełna**
```
STATUS: [ALL SLOTS FILLED]

ROZWIĄZANIE:
- Skip nowy trigger (LUB)
- Remove stary trigger (najlepszy opcja)
```

**Sytuacja #2: Złe Placement**
```
STATUS: "Can't place here - adjacent obstacle"

ROZWIĄZANIE:
- Umieść 1 slot dalej (LUB)
- Remove przeszkadzający trigger
```

### Reroll Strategy (Strategia Rerollowania)

```
SCENARIUSZ:
Draft: Cactus, Mushroom, Anchor
"Nie chcę żadnego z tych..."

OPCJE:
1. Skip All (pomiń wszystkie) - żaden nie dodany
2. Reroll (jeśli masz rerolls) - nowy draft

KIEDY REROLLOWAĆ?
- Gdy nie ma synergii
- Gdy chcesz konkretny trigger
- Gdy wszystkie są "bad fit"
```

---

## PODSUMOWANIE - PLACEMENT RULES

**Pamiętaj te KLUCZOWE ZASADY:**

1. ✅ **OBSTACLES** - NIE mogą być obok siebie
2. ✅ **ANCHOR** - TYLKO bottom row
3. ✅ **ADJACENT REQUIREMENTS** - Candle, Egg Carton, itp. muszą być BLISKO
4. ✅ **TELEPORTERS** - Muszą być PARAMI
5. ✅ **REMOVALS** - Używaj do czyszczenia tablicy
6. ✅ **SPACING** - Planuj rozmieszczenie z GOD-view
7. ✅ **GRAVITY** - Zrozumiej kierunek piłek
8. ✅ **SYNERGY** - Umieszczaj triggery dla synergii

**OSTATECZNA WSKAZÓWKA:**
Każde placement matters! Jeden złe umieszczenie może zniszczyć całą strategię. Zawsze myśl o:
- Kierunku piłek
- Sąsiednich triggerach  
- Dostępności dla spawnerów
- Collision restrictions

**GRAJ MĄDRZE, UMIESZCZAJ STRATEGICZNIE!**
