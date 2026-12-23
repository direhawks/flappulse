# FlapPulse

Mekanisk afgangstavle med tre rækker à 20 klapper til Home Assistant. Første prototype til afprøvning.

## Installation

1. Tilføj https://github.com/direhawks/flappulse under brugerdefinerede repositories i HACS. Vælg Dashboard.
2. Hent FlapPulse og genindlæs siden. Vælg FlapPulse i kortvælgeren.
3. Tryk på tavlen for at afprøve et skift og tillade lyd på enheden.

Ved manuel installation kan du i stedet kopiere dist/flappulse.js til /config/www/flappulse.js og tilføje /local/flappulse.js som JavaScript-modul under dashboardets ressourcer. Brug kun én installationsmetode.

```yaml
type: custom:flappulse-card
message: |-
  KØBENHAVN H
  AFGANG 22:45
  SPOR 4
group: Metal
material: Bronze
age: 38
thick: 54
mix: [20, 60, 20]
speed: 8
sound: "01"
volume: 48
```

## Afprøvning

- Brug korteditoren til at vælge mellem 23 rammer og rammeløs. Rammen tilpasses kolonnens bredde og tegnes med skærmens pixeltæthed op til 7680 fysiske pixels i bredden. Bredde angiver listens tykkelse i forhold til tavlen.
- Patina gælder rammen. De tre procenter for klapperne gemmes med placeringen. Bland igen ændrer placeringen.
- Angiv eventuelt en teksthjælper som `entity: input_text.flappulse`. Entitetens tilstand overtager beskeden. Skift teksten i hjælperen for at se klapperne køre til sort og derefter skrive næste besked. Ved hurtige opdateringer har den seneste besked prioritet. Vælg `direct: true` for at skifte ændrede tegn direkte.
- Teksten centreres og ombrydes automatisk. Kun de første tre linjer vises. Tegn uden for tavlens alfabet erstattes af mellemrum.
- Tryk på tavlen efter hver genindlæsning for at aktivere lyd. Vælg lydløs med `muted: true`. Alle [syv lyde](https://github.com/direhawks/flappulse/blob/main/CREDITS.md) og grafikken ligger i kortet.
