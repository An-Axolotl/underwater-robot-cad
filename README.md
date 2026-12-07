# Crush: Underwater Robot CAD

![Crush underwater robot: front view showing the wide camera window, and side view showing the thrusters](images/crush_grid.png)

<p align="center"><img src="images/crush_cad_orbit.gif" alt="Orbiting the Crush CAD model in SolidWorks" width="640"></p>

SolidWorks CAD for **Crush**, a compact autonomous underwater vehicle I designed for [MuddSub](https://www.muddsub.org/), Harvey Mudd College's RoboSub team. Crush was the team's experimental platform, built alongside its main robot, Alfie.

- About half the size of Alfie, for safer pool tests and tighter maneuvering
- Two wide windows for stereo cameras (ZED 2), for visual sensor fusion and SLAM
- Shelled-out aluminum hull with 3D-printed carbon-fiber sensor and motor mounts
- Ducted Blue Robotics T200 thrusters in horizontal and vertical assemblies

## Opening the CAD

Open `cad/CR-A-0001-Crush.SLDASM` in SolidWorks. All parts and subassemblies are in `cad/`, so references resolve automatically. To use another CAD tool, export the assembly to STEP from SolidWorks.

## Files

Part numbers: `CR-A` assembly, `CR-SA` subassembly, `CR-P` part.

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

Vendor models are included so the assembly opens complete. They belong to their manufacturers and are not covered by this repository's license.

| File | Part | Source |
|---|---|---|
| `CR-P-0003-T200-THRUSTER-R1.SLDPRT` | T200 thruster | [Blue Robotics](https://bluerobotics.com/) |
| `LUMEN-ASM-R3-PUBLIC.SLDPRT` | Lumen subsea light | [Blue Robotics](https://bluerobotics.com/) |
| `ZED2.step` | ZED 2 stereo camera | [Stereolabs](https://www.stereolabs.com/) |
| `6082A12_Draw Latch.SLDPRT` | Draw latch | [McMaster-Carr](https://www.mcmaster.com/6082A12/) |

## License

My CAD and images are released under [CC0 1.0](LICENSE). The third-party parts above keep their manufacturers' terms.
