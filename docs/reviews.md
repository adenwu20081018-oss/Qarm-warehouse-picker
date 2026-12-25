# Reviews and testing

We had regular reviews through the project. This page lists the main feedback and what we did about it.

## Mockup

What we noticed when we tried it by hand:

- The grippers couldn't open wide enough for the object.
- Thin objects slid out.
- There was no way to attach it to the arm.
- It had to be placed carefully to avoid slipping.

## Fabrication check

| Feedback | Action |
|---|---|
| The base has to be secured to the platform | Add holes to the base that line up with the platform |
| The model needs holes and fasteners | Add the fasteners in CAD |
| The base uses too much material | Remove what isn't needed |
| Parts can move in the assembly | Fully constrain the model |

## Design review

| Feedback | Action |
|---|---|
| The rack and pinion should move with less resistance | Print and test several gear sizes |
| Round objects need more contact area | Trim the tips so the gap is smaller |
| Use a material that adds friction or conforms to the object | Line the edges with rubber and compare it with sandpaper |
| Consider the angle the gripper approaches from | Model and print arms angled upward |

## Software reviews

| Function | Feedback | Action |
|---|---|---|
| `main()` | A customer may want more than one order | Add a decision step for a new order |
| `pack_products()` | Tell the user when an item isn't available | Add an "item not available" message |
| `pack_products()` | Each branch should return to the start of the loop | Fix the flowchart arrows |
| `complete_order()` | Update `orders.csv` after every order | Save each order when it is completed |
| `customer_summary()` | The total cost was stored as an integer | Change it to a decimal number |

## Final tests

On November 30 we ran several full orders by scanning different barcodes. The arm picked up all six objects and moved them to the drop-off parcel. Our notes don't include success rates or timings for each object.
