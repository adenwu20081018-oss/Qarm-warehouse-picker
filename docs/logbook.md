# Logbook

Notes from our weekly build sessions and team meetings, October to December 2026. They are condensed from the team's minutes. Paperwork tasks are left out, and names in brackets show who took on each task.

**Team roles:** Lara (manager), Daniel (administrator), Elizabeth (coordinator), Nikola and Aden (subject matter experts).

## Schedule

Day 1 was October 5. "Days" is how long each stage took.

| Stage | Planned start | Planned days | Actual start | Actual days |
|---|---|---|---|---|
| Problem statement and mockup | 1 | 7 | 1 | 14 |
| Individual concepts | 8 | 14 | 15 | 1 |
| Team concept and first CAD model | 8 | 14 | 15 | 8 |
| Fabrication session | 21 | 8 | 22 | 1 |
| Design review | 29 | 7 | 29 | 1 |
| Function flowcharts | 35 | 7 | 36 | 7 |
| Coding session | 42 | 7 | 43 | 1 |
| Arm code and checks | 49 | 7 | 50 | 7 |
| Final integration | 56 | 7 | 57 | 7 |
| Demonstration | 63 | 7 | 67 | 1 |
| Report | 63 | 7 | 14 | 54 |

## October

### Oct 5 · Session 1 (80 min)
- Wrote the first problem statement and listed functions, objectives and constraints.
- Built several mockups and picked one.
- Started individual gripper drawings.
- **Next:** draft the schedule [Lara], act on the first review feedback [team].

### Oct 16 · Meeting 1 (50 min, online)
- Rewrote the problem statement and tightened the list of functions.
- Recorded what the mockup taught us.
- Set a weekly meeting on Thursdays.

### Oct 19 · Session 2 (80 min)
- Finished the [individual sketches and CAD models](concepts.md).
- Chose Nikola's rack and pinion mechanism as the team concept.
- Decided to add a pin so the rack can't slide out of the housing.
- **Next:** add the pin and print the first prototype [Nikola].

### Oct 22 · Meeting 2 (60 min, in person)
- Refined the concept, set the dimensions and split up the CAD work.
- **Next:** gripper arms [Lara, Daniel], rack, pinion and housing [Elizabeth, Nikola], base for the arm's platform [Aden].

<img src="logbook/2026-10-22-team-concept-sketch.jpg" width="520" alt="Hand sketch of the team concept with dimensions">

### Oct 25 · Meeting 3 (100 min, online)
- Assembled the parts in Inventor for the first time and corrected dimensions.
- **Next:** place the screw holes, shorten the rack, move the pin and measure how wide the gripper has to open [team].

<img src="logbook/2026-10-25-first-assembly.jpg" width="520" alt="First CAD assembly with large curved arms">

### Oct 26 · Session 3 (80 min)
- Tested the first prototype by hand on the objects.
- Found that the arms could be scaled down so the round gap fits the bowl.
- **Next:** remove extra material from the base [Aden], add mounting holes [Elizabeth], add fasteners to the model [Nikola].

### Oct 29 · Meeting 4 (40 min, online)
- Planned the 3D printing and chose the fasteners for the housing.
- **Next:** printing session on Nov 4 [Nikola, Aden].

<img src="logbook/2026-10-29-refined-arm.jpg" width="520" alt="CAD model of the refined curved arm">

## November

### Nov 2 · Session 4 (80 min)
- Held the [design review](reviews.md#design-review).
- Printed and tested gears with smaller offsets so the rack moves smoothly.
- Trimmed the gripper tips so the gap can hold round objects.
- **Next:** print upward-angled arms [Nikola], bring rubber bands to test [Lara].

### Nov 5 · Meeting 5 (40 min, online)
- Decided on a tighter arm curve, curved tips, shorter arms and a rubber layer on the contact surfaces.
- Moved the housing screws so they don't block the rack.
- Reviewed who leads and supports each function.
- **Next:** update the arm model [Lara].

<img src="logbook/2026-11-05-arm-curvature.jpg" width="520" alt="Whiteboard sketch of the arm curvature">

### Nov 9 · Session 5 (80 min)
- Drew the flowcharts for `pack_products()` and `main()`.
- Added a decision step for placing another order, and a message for unavailable products.

### Nov 11 · Meeting 6 (60 min, online)
- Updated the flowcharts from the feedback.
- Agreed to angle the grippers upward so objects are held level.
- **Next:** model angled and straight versions [Nikola].

<img src="logbook/2026-11-11-angled-arm-idea.jpg" width="520" alt="Whiteboard sketch of an angled arm next to test objects">

### Nov 15 · Meeting 7 (40 min, online)
- Each lead presented their flowchart.
- Compared the new arms and picked the straight version for testing.
- **Next:** correct the arm angle and extend the ridged edge [Nikola], bring rubber material [Lara].

<img src="logbook/2026-11-15-angled-arm-model.jpg" width="520" alt="CAD model of the angled curved arm">

### Nov 16 · Session 6 (80 min)
- Coded `pack_products()` and recorded the arm commands for each product.

### Nov 19 · Meeting 8 (35 min, online)
- Reviewed each other's functions and gave feedback.

<img src="logbook/2026-11-19-code-review.jpg" width="420" alt="Code for the complete_order function shown in the meeting">

### Nov 23 · Session 7 (80 min)
- Got feedback on the individual functions.
- Refined the pickup coordinates in `pack_products()`.
- **Next:** print a raised gear that lines up with the rack [Nikola].

### Nov 29 · Meeting 9 (40 min, online)
- Decided to lift the gear so it sits securely and meshes with the rack.
- Set goals for the last session: precise arm movements and a finished `main()`.
- **Next:** adjust the gear model [Nikola], start `main()` [Elizabeth].

<img src="logbook/2026-11-29-gear-spacing.jpg" width="520" alt="Whiteboard sketch of the gear and rack from the side">

### Nov 30 · Session 8 (80 min)
- Demonstrated the arm code.
- Ran several full orders with different barcodes.
- Filmed the arm picking up every object and moving it to the drop-off parcel.

## December

### Dec 3 · Meeting 10 (two 70 min calls, online)
- Combined all functions into one program and tested them together.
- Split up the engineering drawings: moving arm [Elizabeth, Lara], base with fixed arm [Nikola], housing lid [Aden], spur gear [Daniel].

<img src="logbook/2026-12-03-housing-check.jpg" width="520" alt="CAD model of the housing lid seen from below">

### Dec 8 · Meeting 11 (60 min, online)
- Reviewed the report, refined the drawings and planned the presentation.
- **Next:** merge the code into one file [Elizabeth], finish the report [team].
