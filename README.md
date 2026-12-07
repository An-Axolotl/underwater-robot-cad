# Crush: Underwater Robot CAD

![Crush underwater robot: front view showing the wide camera window, and side view showing the thrusters](images/crush_grid.png)

<p align="center"><img src="images/crush_cad_orbit.gif" alt="Orbiting the Crush CAD model in SolidWorks" width="640"></p>

<p align="center">
  <img src="images/crush_swim_concept.gif" alt="Concept animation: the Crush CAD render gliding through an underwater scene" width="640">
  <br><sub>Concept animation made from the CAD render, not real footage. Regenerate with <code>python3 tools/make_swim_gif.py</code>.</sub>
</p>

Full SolidWorks CAD for **Crush**, a compact autonomous underwater robot I solo designed (and take all responsibility for some poor CAD decisions). This work was originally done to be used by my former underwater robotics team, [MuddSub](https://www.muddsub.org/), at Harvey Mudd College.

Crush was the team's experimental research platform, built alongside the original robot, Alfie. Compared to Alfie it is:

- **About half the size**, so it's safer in pool tests and more agile in tight spaces.
- **Built for vision**, with two wide windows that take stereo cameras (a ZED 2 is in the assembly) for visual sensor fusion and SLAM.
- **Light**: a shelled-out aluminum body with 3D-printed carbon fiber sensor and motor mounts.
- **Ducted Blue Robotics T200 thrusters** in horizontal and vertical motor assemblies.

## Opening the CAD

Open `cad/CR-A-0001-Crush.SLDASM` in SolidWorks. It's the top-level assembly, and every part and subassembly sits in the same `cad/` folder, so references resolve automatically. For other CAD tools, open the assembly in SolidWorks and export it to STEP.

## Files

Part numbers follow the team convention: `CR-A` = assembly, `CR-SA` = subassembly, `CR-P` = part.

| File | What it is |
|---|---|
| `CR-A-0001-Crush.SLDASM` | Full robot (top-level assembly) |
| `CR-A-0004b-VerticalMotorAssem.SLDASM` | Vertical thruster assembly |
| `CR-SA-003-HorizontalMotorsAndMount.SLDASM` | Horizontal thrusters and mount |
| `CR-SA-HorizontalThrusterAndMount.SLDASM` | Single horizontal thruster and mount |
| `CR-SA-0003a-Electronics Enclosure.SLDASM` | Electronics enclosure (body and lid) |
| `CR-SA-ElectricalHaul-SplitAssem.SLDASM` | Electrical hull, split plates |
| `CR-P-0003a/0004a-Electronics Enclosure, Body/Lid` | Main pressure-housing body and lid |
| `CR-P-0005b-Frame-MotorMount Horizontal/Vertical` | Frame motor mounts |
| `CR-P-0007-FacePlate`, `CR-P-0016-P-FrontWindow`, `CR-P-0019-P-DownWindow` | Front face plate, front and down-facing camera windows |
| `CR-P-0008-MotorMount` | Thruster mount |
| `CR-P-0011-Butt`, `CR-P-0026-BasePlate`, `CR-P-0027-TopFin`, `CR-P-0017-LiscencePlate` | Rear cap, base plate, top fin, plate |
| `ElectricalHaul`, `CR-P-0030…0033-ElectricalHaul-*Plate` | Electrical hull and its front/side/rear plates |

### Third-party parts

These vendor models are included so the assembly opens complete. They belong to their manufacturers and are **not** covered by this repo's license:

| File | Part | Source |
|---|---|---|
| `CR-P-0003-T200-THRUSTER-R1.SLDPRT` | T200 thruster | [Blue Robotics](https://bluerobotics.com/) |
| `LUMEN-ASM-R3-PUBLIC.SLDPRT` | Lumen subsea light | [Blue Robotics](https://bluerobotics.com/) |
| `ZED2.step` | ZED 2 stereo camera | [Stereolabs](https://www.stereolabs.com/) |
| `6082A12_Draw Latch.SLDPRT` | Draw latch | [McMaster-Carr](https://www.mcmaster.com/6082A12/) |

## License

My original CAD and images are dedicated to the public domain under [CC0 1.0](LICENSE). Use, modify and share them however you like, no credit required, though a link back is appreciated. The third-party parts listed above are **not** covered by CC0 and keep their manufacturers' terms.
