---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/08-solids-that-go-quiet/summary.md
source_hash: 1e34e978
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:qui-summary tóm cả chương trong bốn hình. Hãy kể câu chuyện từ trái sang phải, mỗi hình một con số.

::: figure fig:qui-summary {fig=p6-08-summary-one-step-many-tones width=1}
Từ $3R$ đến mức thấp nhất. Mọi dao động đều thức; một bậc cho tất cả; tất cả các nốt; và nửa bậc ở 0 K.
:::

- *Ba lần R.* Nguyên tử trong tinh thể có ba dao động, mỗi dao động $kT$. Một mol nguyên tử cần $3R$ cho một độ, dù khối lượng của nó là bao nhiêu (@law:qui-dulong-petit). Hãy đếm nguyên tử, đừng đếm công thức: muối có $6R$.
- *Một bậc.* Dưới bậc của mình, lò xo ngủ. Một con số, 1300 K, sắp xếp được mười hai nhiệt dung của kim cương (@ex:qui-diamond). Bậc cao nghĩa là lò xo cứng hoặc nguyên tử nhẹ.
- *Lặng quá mức.* Ở 10 K, một bậc cho đồng ít hơn thật 60 000 lần (@sec:qui-too-quiet). Các nguyên tử cạnh nhau cùng dao động, và sóng dài có bậc nhỏ.
- *Các nốt.* Tinh thể có $3N$ nốt. Số nốt tăng theo luỹ thừa bậc ba của tần số, vì sóng có ba hướng (@law:qui-tones). Khi lạnh, chỉ một quả cầu nhỏ các nốt đang thức, và như thế cho $T^3$.
- *Một con số từ hai phía.* Độ cứng của đồng cho 332 K, và nhiệt dung của nó khi lạnh cho 344 K (@ex:qui-sound).
- *Nửa bậc.* Ở 0 K, sự lựa chọn không còn, nhưng chuyển động của mức thấp nhất thì còn (@sec:qui-half-step). Bạn thấy nó trong HD, trong kích thước của kim cương và trong helium.

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ---------------------------------- | ------------ | ------------------------------ |
| $C_V = 3R$ | @eq:qui-dulong-petit | một mol nguyên tử, mọi dao động đều thức |
| $C_V = 3R\,\frac{x^2\mathrm{e}^x}{(\mathrm{e}^x-1)^2}$, $x = \theta_\mathrm{E}/T$ | @eq:qui-einstein | một bậc cho tất cả; tốt ở trên $\theta_\mathrm{E}/4$, sai khi lạnh |
| $N_\mathrm{t} = 4\pi V\nu^3/v_\mathrm{s}^3$ | @eq:qui-tones | sóng dài hơn nhiều so với khoảng cách hai nguyên tử |
| $\theta_\mathrm{D} = \frac{hv_\mathrm{s}}{k}\left(\frac{3N}{4\pi V}\right)^{1/3}$ | @eq:qui-debye-temperature | phép đếm cho âm thanh, dừng ở $3N$ |
| $C_V = 1944\,(T/\theta_\mathrm{D})^3$ J/(K mol) | @eq:qui-t-cubed | $T$ dưới $\theta_\mathrm{D}/12$, lệch không quá 1 % so với mô hình |
| $E_0 = \tfrac98R\theta_\mathrm{D}$ | @eq:qui-zero-point | cùng phép đếm ấy, ở 0 K |

Những con số đáng thuộc lòng. $3R$ là 25 J/(K mol). Một cái thang thức được một nửa ở một phần ba bậc của nó. Kim cương có nhiệt độ Debye gần 1860 K, đồng gần 340 K, và chì dưới 100 K.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\theta_\mathrm{E}$ | bậc duy nhất của mọi lò xo, viết thành nhiệt độ, K | @law:qui-einstein |
| $\theta_\mathrm{D}$ | bậc của nốt nhanh nhất, viết thành nhiệt độ, K | @def:qui-debye-temperature |
| $\nu$ | tần số của một nốt, 1/s | @law:qui-count-tones |
| $\nu_\mathrm{D}$ | tần số cao nhất của phép đếm, 1/s | @def:qui-debye-temperature |
| $N_\mathrm{t}(\nu)$ | số nốt tính đến một tần số, không có đơn vị | @law:qui-tones |
| $v_\mathrm{s}$ | tốc độ âm thanh trung bình, m/s | @law:qui-tones |
| $E_0$ | năng lượng của các mức thấp nhất trong một mol, J/mol | @eq:qui-zero-point |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Vì sao một mol chì cần nhiệt nhiều bằng một mol đồng? (@sec:qui-six-halves)
2. Vì sao ở nhiệt độ phòng kim cương cần ít nhiệt đến thế? (@sec:qui-cannot-start)
3. Hai điều gì làm một bậc cao? (@sec:qui-what-it-means)
4. Vì sao một tinh thể thật không chết lặng ở 10 K? (@sec:qui-long-waves)
5. Số 3 của $T^3$ từ đâu ra? (@sec:qui-ball)
6. Ở 0 K cái gì dừng lại, và cái gì không? (@sec:qui-what-stops)
