# Q-Arm Warehouse Picker: 3D-Printed Gripper and Order System

A robotic arm that packs warehouse orders. The customer logs in and scans products, then a Quanser Q-Arm picks up each item with a gripper we designed and 3D printed, drops it in the packing area and prints a receipt.

This was a team project by five people. We designed the gripper in Autodesk Inventor and wrote the order system in Python.

<p align="center"><img src="photos/final-gripper.jpg" width="485" alt="The printed gripper mounted on the arm, with rubber bands wrapped around both fingertips"></p>

[Demo](demo/README.md) · [Drawings](cad/README.md) · [Report](docs/report.md) · [Logbook](docs/logbook.md) · [Object guide](docs/objects.md) · [Early concepts](docs/concepts.md) · [Design process](docs/design-process.md)

## Demo

You can run the full order flow without the robot. A stand-in prints each arm command instead of moving the hardware.

```
pip install -r requirements.txt
python demo/run_demo.py --auto
```

| Picking the items | Receipt |
|---|---|
| ![Terminal output listing the arm commands for a sponge and a rook](demo/screenshots/2-picking-items.png) | ![Terminal output showing an itemized receipt](demo/screenshots/3-receipt.png) |

More screenshots and instructions are in [`demo/`](demo/README.md).

## Why we built it

Sorting, packing and moving products by hand can strain and injure warehouse staff. Robotic arms can take over that work, but many grippers struggle with unusual shapes. We wanted one simple gripper that could handle very different objects, plus software that takes an order from login to receipt with nobody touching the items.

### Key objectives

- **Handle different shapes** with a single gripper, without damaging the item.
- **Keep it simple:** few moving parts and as little movement as possible.
- **Use little material,** to keep the gripper light, cheap and less wasteful to print.
- **Make it easy to use:** the customer only logs in and scans.

We also worked within fixed limits: a gripper under 100 g, powered only by the arm's servo, less than 2 minutes to move the objects, and at most one roll of filament for every prototype.

## The objects

The arm had to pick up six objects, from an easy block shape to a cone and a half sphere.

| Object | Shape | What makes it tricky | How the arm picks it up |
|---|---|---|---|
| **Sponge** | soft block | the easiest one, with flat parallel sides | grips the straight sides |
| **Bottle** | cylinder | round sides give little contact area | closes around it, with rubber tips for friction |
| **Rook** | chess piece | uneven outline from top to bottom | closes around it at a saved position |
| **12-sided die (D12)** | many flat faces | only opposite faces are parallel | closes along two parallel faces, further than for the sponge |
| **Witch hat** | cone | sloped sides are hard to hold | starts with the gripper only partly open, then closes tightly |
| **Bowl** | half sphere | slips when grabbed near its base | flips it over first, then grips it |

The exact position and gripper angles for each object are in the [object guide](docs/objects.md).

## What I did

- **Led `lookup_products()`**, which matches the scanned items to the product list, finds their prices and skips anything it doesn't recognize. I planned it with [this flowchart](docs/flowcharts/lookup_products.png) first.
- **Supported `authenticate()`**, the login step.
- **Designed and modelled a [three-finger claw](docs/concepts.md#aden)** as my own concept before we chose a team design.
- **Drew the [housing lid](cad/drawings/housing-lid.png)**, the part that holds the rack in place.
- **Took on the base** during CAD work: modelling the part that sits on the arm's platform, then trimming extra material to reduce weight.

The rest of the design, printing and testing was shared across the team. Function leads are credited in the [source code](src/warehouse_system.py).

## How it works

1. **Log in or sign up.** New customers create an account. Passwords must meet a strength rule and are hashed with `bcrypt`.
2. **Scan.** The scanner reads the products, and the program looks up each name and price in `products.csv`.
3. **Pick.** The arm opens the gripper and moves to that object's saved position.
4. **Grip.** The servo turns the gear, the gear slides the rack, and the moving finger closes against the fixed one.
5. **Pack.** The arm lifts the object, carries it to the packing area, lets go and returns home. This repeats for each item.
6. **Pay.** The program applies a random 5 to 50% discount and 13% tax, prints a receipt and saves the order.
7. **Finish.** The customer can order again or see their order history.

## The gripper

One finger is fixed and the other slides. The arm's servo turns a spur gear, the gear pushes a rack, and the rack carries the moving finger. Moving only one finger means fewer parts and less material.

| Final assembly | Exploded view |
|---|---|
| ![CAD render of the gripper on the arm's mounting platform](cad/renders/final-assembly.png) | ![Exploded drawing with numbered parts](cad/drawings/exploded-view.png) |

- **Angled fingers** stay level with the table when the arm reaches down.
- **Rubber bands** on ridged tips add friction for round and odd shapes.
- **A 33.5 mm gear** replaced the original 34 mm one, which pressed too tightly against the rack.

The final version picked up [all six objects](#the-objects).

### Engineering drawings

Click a drawing to see it full size.

| Base with fixed arm | Rack | Moving arm |
|---|---|---|
| [![Drawing of the base with fixed arm](cad/drawings/base-with-fixed-arm.png)](cad/drawings/base-with-fixed-arm.png) | [![Drawing of the rack](cad/drawings/rack.png)](cad/drawings/rack.png) | [![Drawing of the moving arm](cad/drawings/moving-arm.png)](cad/drawings/moving-arm.png) |
| **Housing lid** | **Spur gear** | **Exploded view** |
| [![Drawing of the housing lid](cad/drawings/housing-lid.png)](cad/drawings/housing-lid.png) | [![Drawing of the spur gear](cad/drawings/spur-gear.png)](cad/drawings/spur-gear.png) | [![Exploded view](cad/drawings/exploded-view.png)](cad/drawings/exploded-view.png) |

### From sketch to print

| Team sketch | First prototypes | Final gripper |
|---|---|---|
| ![Hand sketch with dimensions](docs/logbook/2026-10-22-team-concept-sketch.jpg) | ![Two printed prototypes](photos/first-two-prototypes.jpg) | ![Final printed gripper](photos/final-gripper.jpg) |

Each of us also designed our own gripper first. All five are in [early concepts](docs/concepts.md).

## Software details

The program is one Python file, with a function for each step and a pickup routine for each object. See the [flowcharts for every function](docs/flowcharts/README.md).

### The bowl problem

The bowl kept slipping out when we grabbed it near its base. We fixed it in software: the arm nudges the bowl to flip it over, then picks it up. That worked much more consistently.

## Limitations

- Pickup positions are fixed coordinates, so each item has to start in the right spot. There is no camera.
- Accounts and orders are stored in plain CSV files. Only the passwords are hashed.
- The program doesn't check whether a pickup worked before it reports the item as packed.

With more time, we would add a gentler curve to the fingertips for round items like the bowl and witch hat.

## Files

| Path | What it is |
|---|---|
| `src/warehouse_system.py` | the full order system and arm routines |
| `demo/` | hardware-free demo, sample products and screenshots |
| `cad/` | dimensioned drawings and renders of each part |
| `docs/` | [project record](docs/README.md): report, logbook, concepts, reviews and flowcharts |
| `photos/` | the mockup, prototypes and final gripper |
