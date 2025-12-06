# BALLIONAIRE - QUICK REFERENCE GUIDE & PLACEMENT RULES CHEAT SHEET

## SZYBKA REFERENCJA - PLACEMENT RESTRICTIONS

### 🚫 OBSTACLES - NIE MOGĄ BYĆ OBOK SIEBIE

| Trigger | Typ | Ograniczenie | Rozwiązanie |
|---------|-----|-------------|-----------|
| Jump Rope | Mover | Nie obok innego Obstacle | Zostaw 1 slot |
| Mushroom | Mover | Nie obok innego Obstacle | Zostaw 1 slot |
| Pinball Bumper | Mover | Brak | - |
| Teleporter | Mover | Musi być w PARZE | 2+ Teleporters |

### ↓ BOTTOM ROW ONLY - TYLKO NA DNIE

| Trigger | Wartość | Ograniczenie | Dlaczego? |
|---------|---------|-------------|---------|
| Anchor | $800 | TYLKO bottom row | Krótki reach, musi być nisko |
| Niektóre Earners | Variable | Możliwe bottom row | Optimization |

### 🔗 ADJACENT REQUIREMENTS - MUSZĄ BYĆ OBOK

| Trigger | Wymaga Bliskości | Efekt | Placement |
|---------|-----------------|-------|----------|
| Candle | Fireball/Campfire/Torch | 2x buff sąsiadów | Obok spawnerów ognia |
| Egg Carton | Chicken/Nest | 8x buff gdy pełne | Pod spawnerem jajek |
| Limited Triggers | Inny Limited (boon) | Extra charges | Obok Limited |

---

## PODSUMOWANIE - ZBIÓR ZASAD

### ✅ ZAWSZE MOŻNA:
- Umieścić Earner obok innego Earnera
- Umieścić Mover z Moverem (z 1 spacją!)
- Umieścić Holder obok Spawner
- Umieścić Carriables gdzie chcesz
- Umieścić Synergy Multipliers wokół Earnerów

### ❌ NIGDY NIE MOŻNA:
- 2 Obstacles obok siebie (Jump Rope + Mushroom = ERROR)
- Anchor poza bottom row (ERROR)
- Samotny Teleporter (nie będzie działać)
- Candle bez dostępu do ognia (nie zapali się)
- Egg Carton bez źródła jajek (bezużyteczne)

---

## STRATEGICZNE UMIESZCZENIE - NAJLEPSZE PRAKTYKI

### 🎯 Early Game (Rundy 1-2)

```
ZAMIAST Plannowania Synergii:
- Umieść kilka Earners (Tree, Anchor, Stopwatch)
- Dodaj Movers (Jump Rope, Teleporter)
- Zbieraj pieniądze

LAYOUT:
[Tree]      [Stopwatch]   [Empty]
[Jump Rope] [Anchor]      [Mover]
[Anchor]    [Anchor]      [Jump Rope]
```

### 🎯 Mid Game (Rundy 2-3)

```
ZAMIAST Synergii:
- Zaplanuj Candle Build
- Otocz Candle Earnerami
- Zapewnij dostęp do ognia

LAYOUT:
[Tree]      [Campfire]    [Tree]
[Anchor]    [Candle]      [Anchor]
[Empty]     [Teleporter]  [Empty]
```

### 🎯 Late Game (Rundy 3+)

```
ZAMIAST Maksymalizacji:
- Candle + Rainbow + Egg Carton = MEGA BUILD
- Piggy Bank + Jump Rope + Tree = MONEY BUILD
- Firecracker + Spawner + Mover = CHAOS BUILD

LAYOUT (Candle Build):
[Empty]     [Anchor]      [Empty]
[Tree]      [Candle]      [Tree]
[Anchor]    [Egg Carton]  [Anchor]
```

---

## DIAGNOSTIC - ROZWIĄZYWANIE PROBLEMÓW

### Problem: "Obstacle placed next to another obstacle!"

**Diagnoza:**
```
Umieściłeś Jump Rope obok Mushroom
```

**Rozwiązanie:**
```
OPCJA 1: Przestaw Jump Rope
[Jump Rope] [Empty] [Mushroom]

OPCJA 2: Przestaw Mushroom
[Empty] [Jump Rope] [Mushroom]

OPCJA 3: Remove jeden z nich
[Jump Rope] [Empty] [Empty]
```

### Problem: "Can't place here"

**Diagnoza:**
```
- Brak wolnego slotu
- Albo placement restrictions
```

**Rozwiązanie:**
```
STEP 1: Sprawdź czy Jest Przestrzeń
STEP 2: Jeśli Tablica Pełna → Use REMOVAL
STEP 3: Umieść Trigger Ponownie
```

### Problem: Candle nie się zapalit

**Diagnoza:**
```
Candle jest daleko od źródła ognia
LUB
Nie ma Fireballów/Torcha
```

**Rozwiązanie:**
```
STEP 1: Umieść Campfire OBOK Candle
[Campfire] [Candle]

STEP 2: Zapewnij Piłki noszące Torch
[Campfire] [Candle] [Anchor]

STEP 3: Testuj - Candle powinna się zapals
```

---

## TIER LIST - BEST PLACEMENT STRATEGIES

### S-TIER (BEST)
1. **Candle Center Build** - Otocz Candle cztery Earnerami
2. **Piggy Bank Chain** - Jump Rope → Tree → Piggy Bank
3. **Egg Carton Stack** - Chicken → Carton → Anchor (8x)
4. **Teleporter Corridor** - Teleporter pair dla efektywnego ruchu

### A-TIER (VERY GOOD)
1. **Food Build** - Spawner → Mover → Hungry Mouth
2. **Multiplier Stacking** - Candle + Rainbow + Glue Ball
3. **Spawner Cascade** - Firecracker → Mover → Limited
4. **Tree Aging Build** - Wiele Trees w górze, Moverów pośrodku

### B-TIER (GOOD)
1. **Mixed Earners** - Różne Zarabiające razem
2. **Simple Movers** - Teleportery dla kierunku
3. **Basic Holders** - Whale lub Piggy Bank z Spawnerami
4. **Safe Setup** - Coś co działa, bez ryzyka

### C-TIER (OKAY)
1. **Experimental Builds** - Próbujesz czegoś nowego
2. **Unplanned Placement** - Coś szybko dodanego
3. **Mixed Strategies** - Kombinacja wszystkiego

---

## MEMORY CHECKLIST - CO SPRAWDZIĆ

**Przed Umieszczeniem Każdego Triggera, Pytaj Się:**

```
□ Czy To Jest OBSTACLE?
  - Jeśli TAK → Sprawdź czy jest 1 slot od innego Obstacle

□ Czy To Jest ANCHOR?
  - Jeśli TAK → Musi być na BOTTOM ROW

□ Czy To Wymaga ADJACENT?
  - Jeśli TAK (Candle/Egg Carton) → Umieść OBOK źródła

□ Czy To Jest TELEPORTER?
  - Jeśli TAK → Sprawdź czy masz PARĘ

□ Czy To Jest LIMITED TRIGGER?
  - Jeśli TAK → Plan dostępu do ładunków

□ Czy TABLICA MA MIEJSCE?
  - Jeśli NIE → Use REMOVAL na złym triggerze

□ Czy To SYNERGUJE?
  - Jeśli TAK → Umieść strategicznie
  - Jeśli NIE → Może SKIP/REMOVE
```

---

## ADVANCED TIPS - ZAAWANSOWANE PORADY

### Tip #1: Use Removals Wisely
```
Nie Usuwaj Losowo:
- Analyze Co jest "dead weight"
- Remove trigery które NIE synergizują
- Keep Synergizing Triggers
```

### Tip #2: Plan 2-3 Moves Ahead
```
Nie Umieszczaj Na Bieżąco:
- Myśl O przyszłych draftach
- Które Triggery przyjdą?
- Jak będą się umieszczać?
```

### Tip #3: Spacing Is KEY
```
Daj Sobie SLACK na Tablicy:
- Zamiast Wszystko Wypełniać
- Zostaw 20-30% pustych slotów
- Dla Flexibilities
```

### Tip #4: Vertical Alignment
```
Kiedy To Możliwe:
- Spawner Na GÓRZE
- Mover W ŚRODKU
- Earner/Holder Na DNIE
= Natural Flow
```

### Tip #5: Edge Cases
```
Umieść "Safety Triggers" Na Krawędziach:
- Parachute (zapobiega upadkowi)
- Catcher Triggers (łapią piłki)
- Backup Earners (ochrona)
```

---

## PLACEMENT RULES BY GAME MODE

### Mode: INITIATE (Początkujący)
- Mniej triggerów do zapamiętania
- Restrictions są jasne
- Błędy Mniej karzą

### Mode: NORMAL (Normalny)
- Więcej triggerów
- Więcej restrictions
- Błędy Bardziej karzą

### Mode: BALLIONAIRE+ (Trudny)
- Dużo triggerów
- Kompleks Restrictions
- 1 Błąd = PEW-NA porażka

### Mode: BALLIONAIRE++ (BARDZO TRUDNY)
- 100+ triggerów
- Wszystko Liczy się
- PERFECT Placement = KONIECZNY

---

## SUMMARY - OSTATECZNY PODSUMOWANIE

**Pamiętaj Te 5 RZECZY:**

1. **OBSTACLES** - Nigdy obok siebie (1 slot!)
2. **ANCHOR** - TYLKO Bottom Row (zawsze!)
3. **ADJACENT** - Obok źródła (Candle, Egg Carton, itp.)
4. **TELEPORTERS** - Parami (1:1 ratio!)
5. **PLANNING** - Myśl O przyszłości (2+ moves!)

**DZIAŁAJ STRATEGICZNIE, PLACEMENT = WYGRANA!**

---

## BONUS: VISUAL REFERENCE

### ✅ POPRAWNE PLACEMENT

```
[Campfire]              (Spawner ognia)
   ↓
[Candle][Empty][Anchor] (Limited + Earner)
   ↓
[Teleporter][Jump Rope][Teleporter]
   ↓
[Hungry Mouth][Egg Carton][Piggy Bank]
(Collectors)
```

### ❌ BŁĘDNE PLACEMENT

```
[Jump Rope][Mushroom]   ❌ (Obstacles obok siebie!)
[Anchor]                 ❌ (W górze, nie na dnie!)
[Candle][Empty][Empty]  ❌ (Daleko od ognia!)
[Teleporter]             ❌ (Samotny!)
```

---

**POWODZENIA W BALLIONAIRE!**
*Pamiętaj: Dobre Placement = 50% Sukcesu!*
