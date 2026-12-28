# Citation

Dietmar Siegele, "Measurement data of an air-to-air membrane enthalpy and a heat exchanger", Data in Brief 26 (2019) 104453, <https://doi.org/10.1016/j.dib.2019.104453>. The table is supplement 2 of the paper (`mmc2.xlsx`), read on 2026-12-27 from the open store of PubMed Central (PMC6811974). The book reference is `siegele2019` in `refs/`.

The exchanger warms the fresh air for a house with the used air that leaves it. It is a sealed box between two streams of air, with a coat of foam. The paper has a second exchanger that also hands over water vapour. We do not use it here.

## Files

`extract/exchanger.csv` has 15 rows, one for each steady state of the plain heat exchanger. Each state is a mean over 30 minutes.

| Column | Name in the source | What it holds |
| --- | --- | --- |
| `flow_set_m3h`, `outside_set_C` | the name of the state | the flow and the temperature outside that were asked for |
| `T_out_C` | `T_amb_device_mean` | cold air from outside, where it enters |
| `T_fresh_C` | `T_sup_device_mean` | the same air, where it leaves for the room |
| `T_room_C` | `T_ext_device_mean` | used air from the room, where it enters |
| `T_used_C` | `T_exh_device_mean` | the same air, where it leaves for the outside |
| `V_..._m3h` | `Vdot_...` | flow of air at each of the four places, in m³/h |
| `p_Pa` | `p_abs` | pressure of the air |

## Uncertainty

- The paper gives 5 % for the flows and 0.05 to 0.10 °C for the temperatures.
- The used stream is 4 to 7 % larger than the fresh one, although equal flows were asked for.
- `fetch.py` computes the heat from the flow, the pressure and the temperatures, with 1006 J/(kg K) for dry air. The heat given and the heat taken agree within 4 %.
- The text of the paper says 104 steady states for both devices, and its abstract says 86. We counted 15 for the plain heat exchanger.
