# 🎰 BALLIONAIRE - Gambling Edition

Hazardowa gra typu Plinko/Pachinko z adrenaliną!

## Uruchomienie

```bash
pip install pygame
python ballionaire.py
```

## Sterowanie

| Akcja | Opis |
|-------|------|
| **SPACJA** | Rozpocznij grę (menu) |
| **Przeciągnij dźwignię** | Puść kulki (pociągnij w dół i puść) |
| **Lewy klik** | Wybierz bonus / Postaw blok na kołku |
| **Prawy klik** | Anuluj stawianie |
| **Najedź na kołek** | Zobacz opis bloku |
| **ESC** | Restart / Wyjście |

## Mechanika Gry

### 🎯 Cel
Zdobywaj pieniądze trafiając kulkami w kołki i sloty. Co 5 rund musisz spełnić limit punktowy!

### ⏱️ Timer
- 30 sekund na rundę
- Timer startuje gdy pociągniesz dźwignię
- Kulki spadają przez piramidę kołków

### 🎰 Sloty (Dół planszy)
Statystycznie trudniejsze sloty = więcej punktów:
- Środek: $50-100
- Krawędzie: $500-1000

### 🔮 Specjalne Bloki

| Blok | Efekt |
|------|-------|
| 💥 BUMPER | Odbija, +$50 |
| 🌲 TREE | +$100 (tylko od dołu, max $500) |
| ⭐ MEGA_BUMPER | Mocniejsze odbicie, +$150 |
| 🌀 TELEPORTER | Przenosi do drugiego portalu |
| ✖️ MULTIPLIER | x2 następne trafienie |
| 💣 BOMB | +$500 ale niszczy piłkę! |
| 🧲 MAGNET | Przyciąga piłki, +$25 |
| 🌈 RAINBOW | Losowy bonus $50-$300 |
| 💀 SKULL | -$100! Unikaj! |
| 💎 DIAMOND | Gwarantowane +$200 |

### 🔄 Reroll
Za $100 możesz przelosować dostępne bonusy w sklepie.

### 📈 Progresja
- Co 5 rund: sprawdzenie limitu punktowego
- Limit rośnie x2.5 co 5 rund
- Nie osiągniesz limitu = GAME OVER

## Efekty

- 🌟 Combo za serie trafień
- 💫 Screen shake przy trafieniach
- ✨ Floating text z punktami
- 🔥 Glow effects na kulkach
