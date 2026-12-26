"""Make the data set water-steam: water and steam at the edge between the two, from 5 to 200 degrees Celsius.

The numbers are computed and not measured. The formulas are the industrial formulation of 1997 for water and steam, release
R7-97(2012) of the International Association for the Properties of Water and Steam (iapws2012 in refs/): region 1 for the
liquid, region 2 for the steam, region 4 for the pressure. `--check` compares the program with the test values that the release
prints for this purpose.

usage:
  python3 -I fetch.py           print the table
  python3 -I fetch.py --write   write extract/water-steam.csv
  python3 -I fetch.py --check   test the formulas and compare the extract with the program, without the network
"""

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "water-steam.csv")
R = 0.461526                                                          # kJ/(kg K)

# the coefficients of the release: (I, J, n)
N1 = (
    (0, -2, 0.14632971213167), (0, -1, -0.84548187169114), (0, 0, -3.756360367204),
    (0, 1, 3.3855169168385), (0, 2, -0.95791963387872), (0, 3, 0.15772038513228),
    (0, 4, -0.016616417199501), (0, 5, 0.00081214629983568), (1, -9, 0.00028319080123804),
    (1, -7, -0.00060706301565874), (1, -1, -0.018990068218419), (1, 0, -0.032529748770505),
    (1, 1, -0.021841717175414), (1, 3, -5.283835796993e-05), (2, -3, -0.00047184321073267),
    (2, 0, -0.00030001780793026), (2, 1, 4.7661393906987e-05), (2, 3, -4.4141845330846e-06),
    (2, 17, -7.2694996297594e-16), (3, -4, -3.1679644845054e-05), (3, 0, -2.8270797985312e-06),
    (3, 6, -8.5205128120103e-10), (4, -5, -2.2425281908e-06), (4, -2, -6.5171222895601e-07),
    (4, 10, -1.4341729937924e-13), (5, -8, -4.0516996860117e-07), (8, -11, -1.2734301741641e-09),
    (8, -6, -1.7424871230634e-10), (21, -29, -6.8762131295531e-19), (23, -31, 1.4478307828521e-20),
    (29, -38, 2.6335781662795e-23), (30, -39, -1.1947622640071e-23), (31, -40, 1.8228094581404e-24),
    (32, -41, -9.3537087292458e-26),
)
N2_IDEAL = (
    (0, -9.6927686500217), (1, 10.086655968018), (-5, -0.005608791128302), (-4, 0.071452738081455),
    (-3, -0.40710498223928), (-2, 1.4240819171444), (-1, -4.383951131945), (2, -0.28408632460772),
    (3, 0.021268463753307),
)
N2 = (
    (1, 0, -0.0017731742473213), (1, 1, -0.017834862292358), (1, 2, -0.045996013696365),
    (1, 3, -0.057581259083432), (1, 6, -0.05032527872793), (2, 1, -3.3032641670203e-05),
    (2, 2, -0.00018948987516315), (2, 4, -0.0039392777243355), (2, 7, -0.043797295650573),
    (2, 36, -2.6674547914087e-05), (3, 0, 2.0481737692309e-08), (3, 1, 4.3870667284435e-07),
    (3, 3, -3.227767723857e-05), (3, 6, -0.0015033924542148), (3, 35, -0.040668253562649),
    (4, 1, -7.8847309559367e-10), (4, 2, 1.2790717852285e-08), (4, 3, 4.8225372718507e-07),
    (5, 7, 2.2922076337661e-06), (6, 3, -1.6714766451061e-11), (6, 16, -0.0021171472321355),
    (6, 35, -23.895741934104), (7, 0, -5.905956432427e-18), (7, 11, -1.2621808899101e-06),
    (7, 25, -0.038946842435739), (8, 8, 1.1256211360459e-11), (8, 36, -8.2311340897998),
    (9, 13, 1.9809712802088e-08), (10, 4, 1.0406965210174e-19), (10, 10, -1.0234747095929e-13),
    (10, 14, -1.0018179379511e-09), (16, 29, -8.0882908646985e-11), (16, 50, 0.10693031879409),
    (18, 57, -0.33662250574171), (20, 20, 8.9185845355421e-25), (20, 35, 3.0629316876232e-13),
    (20, 48, -4.2002467698208e-06), (21, 21, -5.9056029685639e-26), (22, 53, 3.7826947613457e-06),
    (23, 39, -1.2768608934681e-15), (24, 26, 7.3087610595061e-29), (24, 40, 5.5414715350778e-17),
    (24, 58, -9.436970724121e-07),
)
N4 = (
    1167.0521452767, -724213.16703206, -17.073846940092, 12020.82470247,
    -3232555.0322333, 14.91510861353, -4823.2657361591, 405113.40542057,
    -0.23855557567849, 650.17534844798,
)


def pressure(celsius):
    """The pressure in MPa at which water boils at this temperature."""
    n, t = N4, celsius + 273.15
    v = t + n[8] / (t - n[9])
    a, b, c = v * v + n[0] * v + n[1], n[2] * v * v + n[3] * v + n[4], n[5] * v * v + n[6] * v + n[7]
    return (2 * c / (-b + math.sqrt(b * b - 4 * a * c))) ** 4


def liquid(celsius, p):
    """Enthalpy in kJ/kg and volume in m^3/kg of the liquid at p in MPa."""
    t = celsius + 273.15
    tau, pi = 1386 / t, p / 16.53
    a, b = 7.1 - pi, tau - 1.222
    by_tau = sum(n * a ** i * j * b ** (j - 1) for i, j, n in N1 if j)
    by_pi = sum(-n * i * a ** (i - 1) * b ** j for i, j, n in N1 if i)
    return R * t * tau * by_tau, R * t / p / 1000 * pi * by_pi


def steam(celsius, p):
    """Enthalpy in kJ/kg and volume in m^3/kg of the steam at p in MPa."""
    t = celsius + 273.15
    tau = 540 / t
    b = tau - 0.5
    ideal = sum(n * j * tau ** (j - 1) for j, n in N2_IDEAL if j)
    rest = sum(n * p ** i * j * b ** (j - 1) for i, j, n in N2 if j)
    by_pi = sum(n * i * p ** (i - 1) * b ** j for i, j, n in N2)
    return R * t * tau * (ideal + rest), R * t / p / 1000 * (1 + p * by_pi)


def text():
    lines = ["# COMPUTED with the formulas of IAPWS R7-97(2012), not measured. Water and steam at the edge between the two.",
             "temperature_C,pressure_kPa,volume_liquid_m3_kg,volume_steam_m3_kg,h_liquid_kJ_kg,latent_heat_kJ_kg,h_steam_kJ_kg"]
    for t in range(5, 201, 5):
        p = pressure(t)
        (hl, vl), (hv, vv) = liquid(t, p), steam(t, p)
        lines.append(f"{t},{1000 * p:.4g},{vl:.6f},{vv:.4g},{hl:.1f},{hv - hl:.1f},{hv:.1f}")
    return "\n".join(lines) + "\n"


def tests():
    """The test values of the release (its tables 5, 15 and 35)."""
    return [(liquid(26.85, 3)[0], 115.331273), (liquid(26.85, 80)[0], 184.142828), (liquid(226.85, 3)[0], 975.542239),
            (liquid(26.85, 3)[1], 0.00100215168), (steam(26.85, 0.0035)[0], 2549.91145), (steam(426.85, 0.0035)[0], 3335.68375),
            (steam(426.85, 30)[0], 2631.49474), (steam(26.85, 0.0035)[1], 39.4913866),
            (pressure(26.85), 0.00353658941), (pressure(226.85), 2.63889776)]


def main(argv):
    if argv == ["--write"]:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text())
        return 0
    if argv != ["--check"]:
        print(text(), end="")
        return 0
    faults = 0
    for got, want in tests():
        if abs(got / want - 1) > 1e-8:
            print(f"fault: {got:.9g} where the release has {want}")
            faults += 1
    with open(OUT, encoding="utf-8") as f:
        if f.read() != text():
            print("fault: extract/water-steam.csv is not what the program makes")
            faults += 1
    print(f"{len(tests())} test values of the release, {faults} faults")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
