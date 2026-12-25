# How the design changed

## Mockup

We started with sticks, a rubber band and a foam ball to see how a two-finger grip behaves. Thin objects slid out, and the fingers couldn't open very wide.

<img src="../photos/first-mockup.jpg" width="320" alt="Two sticks and a rubber band gripping a foam ball">

## Individual concepts

Each of us sketched and modelled our own gripper before we picked one direction. See [early concepts](concepts.md).

## Concept 1: large curved arms

<img src="prototypes/concept-1-large-curved-arms.png" width="420" alt="CAD render of large curved gripper arms">

The tips were for small items and the curved middle was for the bowl. A calculation error made the arms much bigger than needed, and the gear sat too close to the rack to turn smoothly.

We printed gears with smaller diameters. The 33.5 mm gear, 0.5 mm smaller than the original, ran well.

## Concept 2: smaller arms

<img src="../photos/first-two-prototypes.jpg" width="480" alt="The first two printed prototypes side by side, the second much smaller">

We scaled the arms to fit the bowl, shortened the rack and removed extra base material. The arm approached objects at an angle, though, so this version could only pick up the sponge.

## Concept 3: angled curved arms

<img src="prototypes/concept-3-angled-curved-arms.png" width="420" alt="CAD render of curved arms angled upward">

Angling the arms upward keeps them level with the table when the Q-Arm reaches down.

## Concept 4: angled straight arms

<img src="prototypes/concept-4-angled-straight-arms.png" width="420" alt="CAD render of straight arms angled upward">

Straight arms with ridged tips gave the rubber bands something to hold on to. This version picked up different shapes consistently, so we chose it. After that we only adjusted the gear and the screw holes.

## Software changes

- **Coordinates instead of joint commands.** Sending the arm to a saved position was more repeatable than turning each joint.
- **Flipping the bowl.** Grabbing it near the base let it slip, so the arm now flips it over first.
