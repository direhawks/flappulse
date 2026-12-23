# FlapPulse

A mechanical split-flap display for Home Assistant. Show a single message or arrange a clock, sensor readings and text on rotating pages.

![A bronze station board showing a departure](docs/board.jpg)

## Install

1. In HACS, open **Custom repositories**. Add [direhawks/flappulse](https://github.com/direhawks/flappulse) as a **Dashboard** repository.
2. Download FlapPulse, reload the dashboard and select **FlapPulse** in the card picker.
3. Tap the board to replay a transition and enable audio after a reload. Choose **Motion & sound → Mute** for silent operation.

For manual installation, copy `dist/flappulse.js` to `/config/www/flappulse.js` and add `/local/flappulse.js` as a JavaScript module in dashboard resources. Use only one installation method.

## Build a layout

![A walnut board with a double-size clock and a temperature sensor](docs/grid.jpg)

- **Board** sets rows and columns independently from the displayed width and height. Width is relative to the dashboard column. Use **Auto height** for natural proportions. A fixed height stretches the board to fit.
- **Layout & pages** starts in message mode. A selected entity replaces the message. Choose **Create grid** to keep that content as an item or **Start empty grid** to start fresh.
- Add a clock, text or entity. Search by entity ID or friendly name, then select a state or a scalar attribute. Unavailable grid readings show `--`. The clock uses the browser's local time.
- Drag items in the grid or use the offset sliders. Increase item width and height before changing character scale. A clock at scale 2 occupies 10 columns and 2 rows. Text wraps and clips at the item boundary. Overlapping items share cells, with later characters taking priority.
- Use **Find item** to filter items by type, text or ID. Duplicate an item to reuse its settings. Each page has its own display time. Removing the last page restores message mode.
- Page changes flip through blank unless **Skip blank reset** is enabled. Live values update only the affected characters. Above 1,200 cells the card simplifies intermediate animation frames. A 100 × 100 grid is supported, but performance depends on the device.
- **Frame** offers 23 designs plus a frameless option. **Flaps** adjusts three surface types. **Motion & sound** controls speed, volume and [seven recorded sound profiles](CREDITS.md).

## Examples

Existing message cards keep the default 3 × 20 layout. Text is uppercased, including Danish **æ, ø, å → Æ, Ø, Å**. Unsupported characters become spaces.

```yaml
type: custom:flappulse-card
message: |-
  KØBENHAVN H
  AFGANG 22:45
  SPOR 4
```

Replace the example sensor with one from your installation. Offsets start at zero.

```yaml
type: custom:flappulse-card
rows: 3
columns: 20
group: Wood
material: Walnut
pages:
  - seconds: 15
    items:
      - {kind: clock, x: 5, y: 0, w: 10, h: 2, scale: 2}
      - {kind: entity, entity: sensor.office, x: 0, y: 2, w: 20, h: 1}
  - seconds: 10
    items:
      - {kind: text, text: "WELCOME HOME", x: 0, y: 1, w: 20, h: 1}
```
