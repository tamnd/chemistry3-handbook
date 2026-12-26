---
title: Tóm tắt
source: content/P7-electrochemistry/06-a-voltmeter-that-measures-entropy/summary.md
source_hash: 06be2410
translator: agent:vi-2026-12
reviewed_by: ""
---

Điện áp lúc nghỉ là một năng lượng Gibbs. Độ dốc của nó theo nhiệt độ là một entropy, và độ cong của nó là một nhiệt dung. Gộp lại, chúng cho nhiệt của phản ứng và nhiệt của cái pin đang làm việc. @fig:ent-summary-map vẽ con đường đi qua chương này.

::: figure fig:ent-summary-map {fig=p7-06-summary-map width=1}
Chiều cao, độ dốc và độ cong của một đường, và mỗi thứ cho ra điều gì. Ở dưới: nhiệt của một cái pin đang làm việc.
:::

1. Vôn kế thấy khoảng cách giữa năng lượng Gibbs của hai bên. Khi pin ấm lên, khoảng cách ấy thay đổi theo hiệu của hai entropy (@law:ent-slope).
2. Một milivôn cho mỗi kelvin là 96,5 J/(K mol) với một electron và 193 J/(K mol) với hai electron.
3. Hai cái pin giống nhau ở hai nhiệt độ là một động cơ nhiệt. Quy tắc của Carnot cho cùng một entropy như năng lượng Gibbs.
4. Chất khí biến mất thì entropy giảm. Các ion xoay hướng nước quanh chúng thì entropy cũng giảm.
5. Một đường cong điện áp cho $\Delta G$, $\Delta S$, $\Delta H$ và $\Delta C_p$. Mỗi đạo hàm làm mất vài chữ số: một phần mười phần trăm, một phần trăm, mười phần trăm.
6. Hãy đặt hai nhiệt độ ở hai phía của nhiệt độ bạn cần, và càng xa nhau càng tốt.
7. Một phản ứng tăng entropy có thể cho công nhiều hơn nhiệt của phản ứng. Căn phòng trả phần chênh.
8. Ở điện áp trung hoà nhiệt, pin không lấy nhiệt và không cho nhiệt (@def:ent-thermoneutral-voltage).
9. Một cái pin đang làm việc cho nhiệt $I\,(E_\mathrm{tn} - U)$ trong mỗi giây (@law:ent-heat-of-a-cell).
10. Một phần của nhiệt này là cái giá của sự vội vàng, và nó không bao giờ âm. Phần kia là entropy của phản ứng, và nó đổi dấu theo dòng điện.
11. Vôn kế nói nhiệt của cả cái pin. Nó không nói điện cực nào ấm lên.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $\Delta S = zF\,\frac{\partial E}{\partial T}$ | @eq:ent-slope | pin đang nghỉ, áp suất và thành phần không đổi |
| $\Delta H = -zF\bigl(E - T\frac{\mathrm{d}E}{\mathrm{d}T}\bigr)$ | @eq:ent-enthalpy | như trên |
| $\Delta C_p = zFT\,\frac{\mathrm{d}^2E}{\mathrm{d}T^2}$ | @eq:ent-heat-capacity | như trên |
| $E_\mathrm{tn} = -\frac{\Delta H}{zF}$ | @eq:ent-thermoneutral | một phản ứng, với một $z$ |
| $\dot q = I\,(E_\mathrm{tn} - U)$ | @eq:ent-heat-of-a-cell | một phản ứng tạo ra cả dòng điện, nhiệt độ không đổi |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $E$, $E^\circ$ | điện áp của một cái pin lúc nghỉ, và khi mọi hoạt độ bằng một, V | @sec:ent-slope-of-g |
| $\mathrm{d}E/\mathrm{d}T$ | độ dốc của điện áp này, mV/K | @sec:ent-slope-of-g |
| $\Delta G$, $\Delta H$ | năng lượng Gibbs và nhiệt của phản ứng trong pin, kJ/mol | @sec:ent-four-quantities |
| $\Delta S$, $\Delta C_p$ | entropy và nhiệt dung của nó, J/(K mol) | @sec:ent-four-quantities |
| $E_\mathrm{tn}$ | điện áp trung hoà nhiệt, V | @sec:ent-no-heat |
| $U$ | điện áp ở hai đầu một cái pin đang làm việc, V | @sec:ent-volts-missing |
| $I$ | độ lớn của dòng điện, A | @sec:ent-volts-missing |
| $\dot q$ | nhiệt mà pin cho ra trong mỗi giây, W | @sec:ent-volts-missing |

## Những con số nên nhớ

| Cái gì | Số |
| -------------------------------------------- | ------------ |
| 1 mV/K với một electron | 96,5 J/(K mol) |
| hydrogen với silver chloride, độ dốc ở 25 °C | −0,65 mV/K |
| hydrogen với oxygen: lúc nghỉ, và khi không có nhiệt | 1,229 và 1,481 V |
| công lớn nhất chia cho nhiệt của phản ứng: hydrogen, đồng và kẽm, chì | 83, 97 và 103 phần trăm |
| 0,05 mV ở mỗi lần trong hai lần đọc, cách nhau 10 K | 0,7 J/(K mol) |

## Gập sách lại

1. Trong ba dòng, hãy chứng tỏ rằng độ dốc của một điện áp là một entropy.
2. Vì sao động cơ làm bằng hai cái pin không cần nhiên liệu, và phần công của nó là bao nhiêu?
3. Bạn có điện áp ở 5, 25 và 45 °C. Làm sao bạn tìm ra nhiệt của phản ứng?
4. Những pin nào lạnh đi khi làm việc chậm, và vì sao chúng ấm lên khi làm việc nhanh?
5. Phần nào trong nhiệt của một ắc quy mà một ắc quy tốt hơn có thể tiết kiệm được?
