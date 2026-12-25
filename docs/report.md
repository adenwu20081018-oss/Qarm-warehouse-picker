# Design report

*Written by the whole team in December 2026. This version is lightly edited and shortened in places. Administrative pages are left out.*

## Executive summary

Staff in a warehouse filled with products often experience physical strain and workplace injuries due to sorting, packing, and transporting these items. Furthermore, current robotic end effectors designed for warehouse operations often have suboptimal efficiency as they are incapable of handling unusually shaped objects. On a global scale, warehousing operators must address potentially high operational costs, risks of product damage and workplace injuries, efficiency goals, and the environmental implications of their workflow. These problems must be resolved by improving robotic end effectors for warehouse applications.

A new robotic end effector system was designed to package and transport diversely shaped items in the warehouse without manual labour. The objectives for the design were sustainable design, cost efficiency, delicate product handling, minimal movements to pick up products, and user-friendly implementation. The functions of the mechanism are receiving order data, reading a scanned barcode, identifying the location of objects, and transporting objects to the drop-off parcel.

| Constraint | Limit |
|---|---|
| Weight of the mechanism | less than 100 g |
| Power | the arm's servo motor only |
| Time to transport objects | less than 2 minutes |
| Material for all prototypes | at most 1 roll of filament |

The new end effector uses a rack and pinion mechanism with one stationary and one mobile gripper. It attaches to a Q-Arm, which is automated using a software system that fulfills the functions above. The stationary gripper supports the objective of completing actions with minimal movement. Mobile components are only used to move one gripper, instead of two or more, which helped minimize the movements required to hold and transport the item.

The design contains simplified components, so less material was used while 3D printing. This meets the objective of a sustainable design and helps keep the mechanism under the weight constraint. The selected design could successfully and reliably transport products.

## Introduction

Our team focused on creating a gripper that could pick up objects in all different shapes and sizes so that the mechanism could be used in a warehouse environment. We chose a rack and pinion mechanism because it allows only one gripper arm to move, which helps simplify the design, reduces the number of moving parts and lowers the chances of mechanical issues. Throughout the project, our team created initial sketches, developed our own models, tested lots of prototypes, and made significant improvements to reach our final design. This report explains how we got to that point, how our design kept improving after testing, and the challenges we faced along the way.

## Strategy

### Mechanism

The physical design includes a gear, a rack with one of the gripper arms attached to it, a housing for the sliding rack with the other gripper arm attached to it, and the housing lid that attaches with four screws. The initial concept sketches led to a rack and pinion mechanism based on factors such as ease of manufacturing, assembly, and alignment with the team's goals. The rack and pinion were suitable because the rotary motion of a pinion can be converted into linear motion using a rack, thus moving the gripper arm [1]. It was feasible to produce a spur gear from plastic with the precision required for the rack and pinion to properly mesh [2].

Many iterations were completed to achieve the final gripper arm design. A straight arm angled at 45 degrees with rubber bands on the tips was chosen because it worked well with the angle required to pick up the products, and its grip was tight enough to prevent objects from coming loose during transportation.

### Software

The strategy for designing the software was to first create [flowcharts for each function](flowcharts/README.md). Then, the first iteration of each script was coded by the function lead with aid from the supporting partner and other team members, as needed. The functions were tested individually and refined to meet specifications.

The main factor in choosing the final version of each function was how dependably its output adhered to the function's documentation. For instance, `pack_products()` uses coordinate positions to move the Q-Arm to each object, since this was more consistent in locating the objects than using individual movement commands. Lastly, integration tests were performed by combining the functions into one program. Feedback was received at each stage to ensure compliance with the functions' specifications and to aid the refinement of the scripts.

## Iterative process

### Mechanism

Originally, the tips of the arms were intended to pick up the sponge, bottle, dice, and witch hat, and the inner curved section of each arm was meant to pick up the bowl (Figure 1). Due to an error in calculations, the size of the arms was much bigger than needed. Also, the pinion and rack were spaced too close together, resulting in the pinion having difficulty with moving the rack. New gears were printed with smaller diameters offset 0.5 mm and 1 mm from the original diameter of 34 mm. The gear with a 33.5 mm diameter was adequately spaced from the rack, allowing these components to function efficiently.

![Design concept 1](prototypes/concept-1-large-curved-arms.png)

*Figure 1. Design concept 1.*

In the second design, the arms were scaled down so that the gap between the arms had the same diameter as the bowl (Figure 2). The length of the rack was reduced and the base was removed to minimize material use. During the testing of this design, the gripper could not be aligned to grab the objects horizontally. It would approach the objects at an angle and could only pick up the Level 1 object, the sponge. A reviewer suggested that the arms be angled upward so when the Q-Arm goes down, the arms are parallel with the table, making the pickup process easier. Additionally, studies in soft robotics show that softer edges, lined by rubber, perform better than rigid edges while grasping objects [3]. For the next iteration, rubber bands were chosen to cover the plastic edges of the grippers to further improve the mechanism's ability to transport products to the drop-off parcel.

![Printed design concepts 1 and 2](../photos/first-two-prototypes.jpg)

*Figure 2. Design concepts 1 (left) and 2 (right), printed.*

The next design featured angled arms with two variations: a design with curved arms (Figure 3) and one with straight arms (Figure 4). The design with straight arms included ridges on the end to help with the rubber band implementation. The use of textured rubber pads can improve contact stability [4]. Rubber bands on the edges of the grippers were used to emulate rubber pads, increasing friction between the grippers and the object. This design change was successful as the Q-Arm consistently picked up different objects. Therefore, the team selected this overall design concept, with minor changes made afterwards to the gear and hole placement for the fasteners.

| ![Design concept 3](prototypes/concept-3-angled-curved-arms.png) | ![Design concept 4](prototypes/concept-4-angled-straight-arms.png) |
|---|---|
| *Figure 3. Design concept 3.* | *Figure 4. Design concept 4.* |

![Printed design concept 4 on the arm](../photos/final-gripper.jpg)

*Figure 5. Printed design concept 4.*

### Software

The team transitioned from using Q-Arm commands to grasp and transport products to using coordinate positions, because coordinate positions were more precise and consistent. When picking up the bowl, the team initially used the coordinates of a position near the base of the bowl as the location to grasp it. However, the bowl would often slip through the grippers once lifted. The team then selected a method that consisted of flipping the bowl using Q-Arm commands and then picking it up, which proved to be more consistent with the finalized gripper.

## Efficacy

The finalized design in Figure 5 consistently picked up the objects from the sponge (Level 1) to the witch hat and bowl (Level 4) with the refined software. The software was designed to grasp objects with parallel edges (e.g. the sponge and dice) along the straight edges, and grasp irregularly shaped objects (e.g. the witch hat and bowl) at points with the shortest distance through the centre of the object, which were determined to be stable grasping positions [5]. The software effectively logged in and signed up the user, permitted the user to scan orders and see prices for the scanned products, transferred products to the packing zone, and finalized and stored orders.

## Future refinements

If we were to continue with our project, we might add a more curved edge to the tip of the arm. We did initially experiment with a curved arm, but found that the curve was too big to properly pick up the bowl. With more time and resources we might have been able to perfect the curve to accommodate rounder objects such as the witch hat or the bowl.

## Plan compared with what happened

We tried to stay as close as possible to our initial schedule, but some tasks took longer than we predicted, such as coding our individual and group functions. We were mostly on track, and many of the delays came from underestimating the length of certain tasks. We also changed our meeting days from every Friday to every Thursday, as it worked better with our schedules. The dates are in the [logbook](logbook.md#schedule).

## Conclusion

The end effector mechanism included parallel grippers, where one gripper moved laterally using the output of a rack and pinion. The software executed the movement of these grippers so that objects could be grasped and transported to the drop-off parcel. During the iterative design process, rubber bands were implemented on the edges of the grippers, optimizing them for transporting irregularly shaped products with round or non-parallel edges. Many decisions were made to minimize the materials used and reduce weight, including shortening the length of the rack and grippers.

The finalized mechanism reliably transported the objects to the drop-off parcel in less than 2 minutes and without human intervention. This robotic end effector presents a viable solution to the use of manual labour for transporting products and current inefficient end effectors in warehouse operations.

## References

1. P. R. N. Childs and M. A. Masen, "Gears," in *Mechanical Design Engineering Handbook*, 3rd ed. Butterworth-Heinemann, 2025, ch. 8, pp. 319–376, doi: 10.1016/B978-0-443-22077-7.00006-5.
2. E. Constans and K. B. Dyer, "Gears and gear trains," in *Introduction to Mechanism Design: With Computer Applications*. CRC Press, 2019, ch. 8, pp. 537–576, doi: 10.1201/b22145-8.
3. M. Białek and D. Rybarczyk, "A comparative study of different fingertips on the object pulling forces in robotic gripper jaws," *Applied Sciences*, vol. 13, no. 3, Art. no. 1247, 2023, doi: 10.3390/app13031247.
4. S. M. Kargar and G. Berselli, "Enhancing gripping stability for delicate object handling: Frictional insights into textured soft pads," *The International Journal of Advanced Manufacturing Technology*, vol. 140, pp. 6413–6424, Oct. 2025, doi: 10.1007/s00170-025-16625-1.
5. K. S. Khor, C. Liu, and C. C. Cheah, "Robotic grasping of unknown objects based on deep learning-based feature detection," *Sensors*, vol. 24, no. 15, Art. no. 4861, Jul. 2024, doi: 10.3390/s24154861.

## Further reading we used

- [How to design custom fingertips](https://blog.robotiq.com/how-to-design-custom-fingertips-for-your-application): fingertip geometry and materials
- [Does your gripper need custom fingertips?](https://blog.robotiq.com/how-to-decide-if-your-gripper-needs-custom-fingertips)
- [Payload and grip force](https://blog.robotiq.com/bid/69524/robotic-end-effectors-payload-vs-grip-force)
- [Modelling with 3D printing in mind](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135)
- [Assembling 3D-printed parts with threaded fasteners](https://www.hubs.com/knowledge-base/how-assemble-3d-printed-parts-threaded-fasteners/)
- [Rack meshing](https://www.tec-science.com/mechanical-power-transmission/involute-gear/rack-meshing/)
- [Research on gripping mechanisms](https://www.mdpi.com/2218-6581/12/1/5)
