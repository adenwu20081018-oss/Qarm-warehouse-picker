# Object guide

The six objects the arm had to pick up, and the settings it uses for each. The numbers come from [`warehouse_system.py`](../src/warehouse_system.py), with positions rounded to three decimals. *Scan name* is what the program expects from the scanner.

| Object | Scan name | Position (x, y, z) | Opens by | Closes by |
|---|---|---|---|---|
| Sponge | `Sponge` | 0.529, 0.112, 0.068 | 100° | 90° |
| Bottle | `Bottle` | 0.531, 0.061, 0.078 | 100° | 100° |
| Rook | `Rook` | 0.534, 0.000, 0.063 | 100° | 100° |
| 12-sided die | `D12` | 0.518, -0.066, 0.044 | 100° | 120° |
| Witch hat | `WitchHat` | 0.521, -0.118, 0.059 | 45° | 120° |
| Bowl | `Bowl` | reached by turning the joints | 100° | 60° |

The angles are the values sent to the gripper's servo, not the width of the opening. The positions are almost the same distance from the arm (x) and spread from side to side (y), so each object has its own spot on the table.

## After every pickup

1. Lift the shoulder by 20° and return to the home position.
2. Move to the packing area at (0.003, -0.305, 0.205).
3. Open the gripper to drop the object.

## Choosing where to grip

- **Objects with parallel faces,** like the sponge and die, are held along the flat sides.
- **Irregular objects,** like the witch hat and bowl, are held across the shortest distance through their centre, which gave the steadiest grip.

## The bowl

The bowl is the only object with its own sequence. Gripping it near the base let it slip once it was lifted.

1. Open the gripper, turn the base 19° toward the bowl and lower the shoulder by 47°.
2. Return home, which flips the bowl over.
3. Turn back to the bowl and lower the shoulder by 46°.
4. Close the gripper and carry it to the packing area.

See the arm commands for the sponge and rook in the [demo](../demo/README.md#2-pick-and-pack).
