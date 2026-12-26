---
title: Tóm tắt
source: content/B1-biochemistry/08-michaelis-menten-kinetics/summary.md
source_hash: 006fd97a
translator: agent:vi-2026-12
reviewed_by: ""
---

Enzyme chỉ làm ra sản phẩm khi túi của nó đầy. Định luật của Michaelis và Menten đếm những túi đầy, và hai con số của nó cho biết cần bao nhiêu cơ chất để lấp một nửa số túi, và những túi ấy làm việc nhanh đến đâu (@fig:mmk-summary).

::: figure fig:mmk-summary {fig=b1-08-summary-two-numbers width=1}
Cả chương trên một tấm thẻ: các túi, đường cong với hai đường thẳng của nó, hai con số cùng điều chúng nói, và bốn chỗ định luật chấm dứt.
:::

- *Lên cao nghĩa là đầy.* Chiều cao của đường cong là phần số túi đang đầy (@fig:mmk-seats, @thm:mmk-law).
- *Một nửa ở $K_\mathrm{M}$.* $K_\mathrm{M}$ là một lượng cơ chất chứ không phải một tốc độ (@def:mmk-michaelis-constant).
- *Các bội số.* Ở 1, 4 và 9 lần $K_\mathrm{M}$, enzyme có 50, 80 và 90 phần trăm tốc độ cao nhất (@ex:mmk-multiples).
- *Hai đường thẳng.* Trong dung dịch loãng, tốc độ đi theo cơ chất, còn trong dung dịch đặc, nó đứng yên (@sec:mmk-two-lines).
- *Bảng số của năm 1913.* 29 mẫu cho 16,4 ± 1,2 mmol/L và 0,764 ± 0,028 mmol/(L min), khi đã kể các sản phẩm trong túi (@ex:mmk-fit-1913).
- *Độ lệch biết nói.* Nếu các độ lệch của một phép khớp có trật tự thì trong định luật còn thiếu điều gì đó (@fig:mmk-bend-early).
- *Sai số đi thành đôi.* Một $K_\mathrm{M}$ lớn hơn có thể nấp sau một $r_\mathrm{max}$ lớn hơn (@fig:mmk-valley).
- *Hãy khớp đường cong.* Đường thẳng của nghịch đảo tốc độ làm cho điểm tệ nhất thành điểm mạnh nhất (@sec:mmk-straight-line).
- *Số lượt trong một giây.* $k_\mathrm{cat}$ của một enzyme bình thường là khoảng 10, và nó đi từ dưới 1 đến một triệu (@sec:mmk-acts).
- *Hai cơ chất.* Thứ nào đi trước là do $k_\mathrm{cat}/K_\mathrm{M}$ và lượng của chúng quyết định (@thm:mmk-two-substrates). Tỉ số này có một cái trần ở gần $10^9$ L/(mol s).
- *Trong tế bào,* một enzyme gần tốc độ cao nhất để cho cơ chất của nó dồn lại (@ex:mmk-traffic-jam).
- *Bốn chỗ định luật chấm dứt:* nhiều enzyme, những mili giây đầu tiên, nhiều chỗ, một enzyme chết dần (@sec:when-the-law-fails).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi nào |
| ------------------------ | ------------ | ------------------------------ |
| $r = r_\mathrm{max}[\mathrm{S}]/(K_\mathrm{M} + [\mathrm{S}])$ | @eq:mmk-law | cơ chất nhiều hơn enzyme rất nhiều, lúc bắt đầu, ở trạng thái dừng |
| $r \approx (r_\mathrm{max}/K_\mathrm{M})[\mathrm{S}]$ | @eq:mmk-low-end | $[\mathrm{S}]$ nhỏ hơn $K_\mathrm{M}$ rất nhiều |
| $K_\mathrm{M}$ thành $K_\mathrm{M}(1 + a[\mathrm{P}])$ | @eq:mmk-with-products | các sản phẩm chiếm chỗ của cơ chất, với lượng bằng nhau |
| công thức cho cả một lần đo | @eq:mmk-integrated | enzyme không chết dần |
| $k_\mathrm{cat} = r_\mathrm{max}/[\mathrm{E}]_0$ | @eq:mmk-turnover | mọi phân tử enzyme đều làm việc |
| $r_\mathrm{A}/r_\mathrm{B}$ từ $k_\mathrm{cat}/K_\mathrm{M}$ | @eq:mmk-choice | A và B ở trong cùng một ống, tranh nhau cùng một cái túi |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $a$ | cái phanh của các sản phẩm, L/mmol | @sec:mmk-products |
| $[\mathrm{E}]_0$ | toàn bộ enzyme, cả túi đầy lẫn túi trống, mol/L | @der:mmk-law |
| $f$ | phần số túi đang đầy, từ 0 đến 1 | @eq:mmk-full-share |
| $k_1$, $k_{-1}$ | hằng số tốc độ của việc đi vào, L/(mol s), và của việc đi ra nguyên vẹn, 1/s | @fig:mmk-scheme |
| $k_\mathrm{cat}$ | số vòng xúc tác, 1/s | @def:mmk-turnover-number |
| $K_\mathrm{M}$ | hằng số Michaelis, mmol/L | @def:mmk-michaelis-constant |
| $P$ | sản phẩm đã sinh ra, mmol/L | @sec:mmk-every-sample |
| $r$, $r_\mathrm{max}$ | tốc độ và tốc độ cao nhất, mmol/(L min) | @thm:mmk-law |
| $\tau$ | khoảnh khắc đầu tiên, s | @eq:mmk-first-moment |
| $x$ | cơ chất tính theo số lần $K_\mathrm{M}$; trong @lab:mmk-invertase-1913 là phần đã bị cắt | @sec:mmk-multiples |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, một ngày sau hôm nay. Nếu có câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Chiều cao của đường cong cho bạn biết gì về các túi? (@sec:why-more-stops-helping)
2. Bao nhiêu cơ chất, tính theo số lần $K_\mathrm{M}$, thì cho 80 phần trăm? (@sec:why-more-stops-helping)
3. Vì sao định luật đơn giản không khớp với các lần đo của năm 1913? (@sec:the-table-of-1913)
4. Lần đo nào cho bạn biết $r_\mathrm{max}$, và những lần đo nào cho bạn biết $K_\mathrm{M}$? (@sec:the-table-of-1913)
5. Hai cơ chất ở trong một ống. Con số nào cho biết thứ nào đi trước? (@sec:what-the-two-numbers-say)
6. Làm sao bạn phát hiện ra rằng một enzyme chết dần trong lúc đo? (@sec:when-the-law-fails)
