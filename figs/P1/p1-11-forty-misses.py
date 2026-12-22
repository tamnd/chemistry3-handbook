"""P1, Chapter 11, fig:sha-forty-misses. How far the measured angles of 40 molecules lie from the ideal ones."""

from _p1_11d import FAR, FORTY, MISS, stack

from chb.figlib import FULL, domains, figure, molecules

RECORDS = {
    "BeCl_2": "structures/beryllium-chloride.yaml", "CO_2": "structures/carbon-dioxide.yaml", "CS_2": "structures/carbon-disulfide.yaml",
    "C_2H_2": "structures/ethyne.yaml", "COS": "structures/carbonyl-sulfide.yaml", "N_2O": "structures/dinitrogen-monoxide.yaml",
    "HCN": "structures/hydrogen-cyanide.yaml", "BF_3": "structures/boron-trifluoride.yaml", "SO_3": "structures/sulfur-trioxide.yaml",
    "C_2H_4": "structures/ethene.yaml", "C_6H_6": "structures/benzene.yaml", "H_2CO": "structures/formaldehyde.yaml",
    "SO_2": "structures/sulfur-dioxide.yaml", "O_3": "structures/ozone.yaml", "NO_2": "structures/nitrogen-dioxide.yaml",
    "CH_4": "structures/methane.yaml", "SiH_4": "structures/silane.yaml", "CCl_4": "structures/tetrachloromethane.yaml",
    "C_2H_6": "structures/ethane.yaml", "CH_3Cl": "structures/chloromethane.yaml", "CH_2Cl_2": "structures/dichloromethane.yaml",
    "CHCl_3": "structures/trichloromethane.yaml", "CH_3OH": "structures/methanol.yaml", "NH_3": "structures/ammonia.yaml",
    "PH_3": "structures/phosphane.yaml", "AsH_3": "structures/arsane.yaml", "NF_3": "structures/nitrogen-trifluoride.yaml",
    "PF_3": "structures/phosphorus-trifluoride.yaml", "H_2O": "structures/water.yaml", "H_2S": "structures/hydrogen-sulfide.yaml",
    "H_2Se": "structures/hydrogen-selenide.yaml", "H_2O_2": "structures/hydrogen-peroxide.yaml",
    "PF_5": "structures/phosphorus-pentafluoride.yaml", "SF_4": "structures/sulfur-tetrafluoride.yaml",
    "ClF_3": "structures/chlorine-trifluoride.yaml", "XeF_2": "structures/xenon-difluoride.yaml",
    "SF_6": "structures/sulfur-hexafluoride.yaml", "BrF_5": "structures/bromine-pentafluoride.yaml",
    "XeF_4": "structures/xenon-tetrafluoride.yaml"}
for _name, _, _, _, _measured, _ in FORTY:
    if _name in RECORDS:                                    # the typed angle is an angle of the record
        _mol = molecules.structure(RECORDS[_name])
        _atoms = domains.models.mo.solid(_mol)[0]
        _all = [domains.angle(_mol, a, j, b) for j in range(1, len(_atoms.atoms) + 1)
                for a in _atoms.neighbours(j) for b in _atoms.neighbours(j) if a < b]
        assert any(abs(round(x, 1) - _measured) < 0.051 for x in _all), (_name, _measured)
    else:
        assert _name == "C_2H_5OH"


@figure("p1-11-forty-misses", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="The formulas of 40 molecules in columns, by the measured angle minus the ideal angle. 22 stand at zero, six "
            "near minus 3 and one at plus 3. Farther to the left are water, NF3 and BrF5 near minus 6, hydrogen "
            "peroxide at minus 9, PF3 at minus 12, PH3 at minus 16, and AsH3, H2S, H2Se and SF4 near minus 18. NO2 stands on "
            "the right, at plus 14.")
def forty_misses(c):
    high = stack(c, sorted(MISS.items(), key=lambda p: abs(p[1])), 3, 1.0, highlight=FAR)
    assert high[0] == 22 and sum(high.values()) == 40
    c.path([(-20.5, 0), (18, 0)], color="ink", width=0.8, arrow="->")
    for x in range(-18, 16, 6):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), f"{x:+d}" if x else "0", pos="below", tick=True)
    c.text((-1.5, -2.3), "measured angle minus ideal angle, in degrees", pos="center")
    c.text((-13.5, 6), "nine are off by more than 6°", pos="center", color="accent")
