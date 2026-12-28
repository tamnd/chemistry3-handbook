---
title: Tóm tắt
source: content/E2-environmental-chemistry/03-the-air-we-have/summary.md
source_hash: 27d2e4e0
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong không khí vẫn còn methane vì lúc nào cũng có methane đi vào, và vẫn còn oxygen cũng vì lí do ấy. Không khí của ta là một dãy bồn có vòi đang mở, và nó có trọng lượng, có các tầng và có một người quét dọn. @fig:atm-summary cho thấy cả bốn điều trên một trang.

::: figure fig:atm-summary {fig=e2-03-summary-air width=1}
Bốn bức tranh về không khí: trọng lượng của nó trên một mét vuông, hai tầng dưới của nó, những cái vòi đang mở, và gốc tự do làm sạch nó. Mỗi bức có một con số đáng giữ lại. Hình vẽ.
:::

- *Trọng lượng:* áp suất ở mặt đất là trọng lượng của cột bên trên, $m/A = p/g$. Đó là mười tấn trên mỗi mét vuông ở mực nước biển (@sec:atm-what-a-pressure-weighs).
- *Toàn bộ không khí* có $5{,}1\times 10^{18}$ kg, hay $1{,}8\times 10^{20}$ mol (@ex:atm-all).
- *Theo độ cao,* mỗi lát mỏng lấy đi cùng một phần của áp suất. Độ cao đặc trưng là $RT/(Mg)$, khoảng 7,5 km, và một nửa không khí nằm dưới 5,2 km (@law:atm-barometer).
- *Tầng đối lưu* được sưởi từ dưới và đảo lên đảo xuống. Trong *tầng bình lưu*, bên trên ấm hơn, và nó nằm yên (@sec:atm-turns-over).
- *Xa cân bằng:* ở cân bằng sẽ không còn lấy một phân tử methane. Các nguồn giữ nó lại đó (@sec:atm-should).
- *Trạng thái dừng không phải là cân bằng.* Mực nước đứng yên vì vào bao nhiêu thì ra bấy nhiêu (@sec:atm-taps).
- *OH* lấy một nguyên tử hydrogen của gần như mọi phân tử có hydrogen để cho. Nó được ánh sáng làm ra từ ozone và nước, và trong khoảng một giây là mất (@sec:atm-oh-source).
- *Ít mà đủ,* vì nó được làm ra lại suốt ngày. Một chất khí tồn tại $1/(k[\mathrm{OH}])$: methane khoảng chín năm, formaldehyde khoảng một ngày (@sec:atm-clock).
- *Ai không có gì để cho thì thoát.* CFC đi qua được OH và lên đến tầng bình lưu.

## Các công thức và giới hạn của chúng

| Công thức | Số | Dùng được khi |
| ------------------------------ | ------------ | ------------------------------ |
| $m/A = p/g$ | @eq:atm-weight | không khí đứng yên, hoặc gió chậm |
| $\Delta p = -p\,\Delta z/H$ | @eq:atm-slice | lát mỏng so với $H$ |
| $p = p_0\,\mathrm{e}^{-z/H}$ | @eq:atm-barometer | một nhiệt độ cho mọi độ cao; với 255 K, công thức đúng trong khoảng 6 phần trăm cho đến 12 km vào ngày trung bình |
| $H = RT/(Mg)$ | @eq:atm-barometer | không khí được trộn đều, nên $M$ là trung bình của mọi chất khí |
| $\tau = 1/(k[\mathrm{OH}])$ | @eq:atm-lifetime | OH là cách kết thúc duy nhất, và $k$ ứng với cái lạnh ở nơi có chất khí |

## Chỗ hay sai, và cách tránh

| Bạn đọc hay làm | Cái bẫy | Cách tránh |
| --- | --- | --- |
| "Không khí kết thúc ở 100 km." | áp suất giảm theo từng phần và không bao giờ bằng 0 | hỏi độ cao mà ở đó còn một nửa, hay một phần trăm |
| "Trên núi có ít oxygen hơn, chỉ còn 7 phần trăm." | phần oxygen vẫn là 21 phần trăm, còn áp suất giảm | nhân phần với áp suất |
| "Mực không đổi, vậy chẳng có gì xảy ra." | lấy trạng thái dừng làm cân bằng | hỏi vòi và lỗ thoát |
| "Chỉ có 200 tấn, vậy không đáng kể." | lấy lượng chứa làm dòng chảy | hỏi xem nó được làm ra lại bao nhiêu lần |
| tính thời gian tồn tại từ hằng số tốc độ ở 25 °C | phần lớn không khí lạnh hơn thế nhiều | giữ luỹ thừa của mười, và tìm một mô hình |
| "Khu rừng này làm ra oxygen của năm nay." | cho ra bao nhiêu thì lấy lại bấy nhiêu | so dòng với lượng chứa |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $p$, $p_0$ | áp suất ở một độ cao và ở mặt đất, Pa hoặc hPa | @eq:atm-barometer |
| $g$ | sức kéo của Trái Đất lên một kilôgam, 9,81 N/kg, cũng là 9,81 m/s² | @eq:atm-weight |
| $z$ | độ cao so với mặt đất, m hoặc km | @eq:atm-slice |
| $\rho$ | khối lượng riêng của không khí, 1,2 kg/m³ ở mặt đất | @eq:atm-slice |
| $M$ | khối lượng mol trung bình của không khí, 0,02897 kg/mol | @law:atm-barometer |
| $H$ | độ cao đặc trưng, km | @def:atm-scale-height |
| $[\mathrm{OH}]$ | số gốc trong một xentimét khối, khoảng $10^6$ | @eq:atm-lifetime |
| $k$ | hằng số tốc độ với OH, cm³ mỗi phân tử mỗi giây | @eq:atm-lifetime |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại, và một ngày nữa hãy trả lời. Mục cần xem lại ghi trong ngoặc.

1. Có bao nhiêu tấn không khí đứng trên một mét vuông, và vì sao bạn không cảm thấy chúng? (@sec:atm-what-a-pressure-weighs)
2. Vì sao không khí không có mép trên? (@sec:atm-slices)
3. Vì sao đỉnh của một đám mây dông trở nên phẳng? (@sec:atm-turns-over)
4. Một nghìn năm sau khi mọi vòi đã khoá, không khí sẽ ra sao? (@sec:atm-without-life)
5. Làm sao chưa đến 200 tấn của một chất lại lấy đi được nửa tỉ tấn của một chất khác trong một năm? (@sec:atm-so-little)
6. Một chất khí không có nguyên tử hydrogen và không tan trong mưa. Bạn tìm nó ở đâu? (@sec:atm-clock)
