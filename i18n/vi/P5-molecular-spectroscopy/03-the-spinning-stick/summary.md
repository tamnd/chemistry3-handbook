---
title: Tóm tắt
source: content/P5-molecular-spectroscopy/03-the-spinning-stick/summary.md
source_hash: c838e7dc
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy nhìn @fig:rgd-summary-map và che các chữ trên mũi tên. Mũi tên nào cần một điện trường? Mũi tên nào cần hai vạch, và mũi tên nào cần một đồng vị thứ hai?

::: figure fig:rgd-summary-map {fig=p5-03-summary-map width=1}
Từ một chiếc lược đến năm câu trả lời. Trên mỗi mũi tên là thứ bạn cần cho nó.
:::

- *Cái thang và chiếc lược.* Các mức của một cây gậy quay là $\tilde BJ(J+1)$, nên khoảng cách của chúng lớn dần. Ánh sáng chỉ nhìn thấy các bước, và mỗi lần các bước lớn thêm cùng một lượng. Vì thế chiếc lược đều (@law:rgd-lines).
- *Một cây thước.* Khoảng cách của các răng là $2\tilde B$. Nó cho moment quán tính, và với hai nguyên tử thì cho độ dài liên kết (@eq:rgd-length).
- *Một nhiệt kế.* Một mức cao có nhiều hướng và ít phân tử cho mỗi hướng. Đám đông có đỉnh ở chỗ hai điều ấy cân nhau, và răng dài nhất xuất phát từ một mức còn cao hơn (@der:rgd-strongest).
- *Hai độ dài.* Một chiếc lược cho một con số. Thay một nguyên tử bằng đồng vị khác thì có con số thứ hai, hay vị trí của chính nguyên tử ấy (@eq:rgd-where-is-it).
- *Độ dài là gì.* Các lối đi khác nhau ở chữ số thứ ba hoặc thứ tư, vì trong cùng một thung lũng, mỗi phân tử dao động theo cách riêng của nó (@sec:rgd-pairs-disagree).
- *Các hình dạng.* Cây gậy và con quay có chiếc lược đều, và răng của con quay thì bị tách. Quả cầu không có răng nào. Phân tử méo có một rừng vạch (@sec:rgd-three-axes).
- *Một điện trường.* Nó làm vạch dời đi, độ dời tỉ lệ với bình phương của điện trường, và từ độ dời ta biết lưỡng cực (@eq:rgd-field).
- *Độ dãn.* Các răng từ từ xích lại gần nhau. Từ đó bạn biết liên kết cứng đến đâu mà không cần thấy nó dao động (@law:rgd-stretching).

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------------------ | ------------ | ------------------------------ |
| $\tilde F(J) = \tilde BJ(J+1)$ | @eq:rgd-levels | phân tử thẳng và cứng, tự do trong chất khí |
| $\tilde\nu = 2\tilde B(J+1)$ | @eq:rgd-lines | như trên, có lưỡng cực |
| $R^2 = 168\,576/(m_\mathrm{r}\tilde B)$ | @eq:rgd-length | hai nguyên tử; với u, pm và cm⁻¹ |
| $N_J \propto (2J+1)\,\mathrm{e}^{-hc\tilde BJ(J+1)/kT}$ | @eq:rgd-crowd | chất khí có một nhiệt độ |
| $J_\text{đám đông} = \sqrt{T/2\theta} - \tfrac12$ | @eq:rgd-top-of-crowd | nhiều mức có phân tử |
| $\Delta I = M\Delta m\,z^2/(M+\Delta m)$ | @eq:rgd-where-is-it | phân tử thẳng; thay nguyên tử mà các độ dài vẫn như cũ |
| $\tilde F = \tilde BJ(J+1) + (\tilde C - \tilde B)K^2$ | @eq:rgd-top | con quay đối xứng và cứng |
| $\Delta\nu_{M=0} = \tfrac4{15}x^2/B$ | @eq:rgd-field | vạch đầu tiên, điện trường yếu: $x \ll B$ |
| $\tilde\nu = 2\tilde B(J+1) - 4\tilde D(J+1)^3$ | @eq:rgd-stretching | độ dãn nhỏ |

Có ba con số đáng thuộc lòng. Vạch đầu tiên của carbon monoxide đứng ở 115 GHz. Liên kết của nó dài 113 pm. Và trong một căn phòng ấm, mức đông nhất của nó là $J$ = 7.

## Những chỗ hay sai

| Người ta nói | Điều đúng là |
| ------------------------------ | ------------------------------------------ |
| "Các vạch cách đều, vậy các mức cũng thế." | Các mức thì không; chỉ các bước giữa chúng lớn dần đều đặn (@sec:rgd-equal-steps). |
| "Vạch đầu tiên mạnh nhất." | Chỉ trong một chất khí rất lạnh (@sec:rgd-first-strongest). |
| "Khoảng cách của các vạch là $\tilde B$." | Nó là $2\tilde B$. |
| "Cây gậy là một lò xo." | Mỗi mô hình trả lời câu hỏi riêng của nó (@sec:rgd-stick-or-spring). |
| "Liên kết dài 113,09 pm." | Đúng, nếu hiểu là trung bình của trạng thái thấp nhất (@sec:rgd-one-length). |

## Kí hiệu

| Kí hiệu | Nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $J$, $M$, $K$ | các số của chuyển động quay | @eq:rgd-levels, @sec:rgd-field, @sec:rgd-top |
| $\tilde F(J)$ | độ cao của một mức, cm⁻¹ | @eq:rgd-levels |
| $\tilde B$, $B$ | hằng số quay, cm⁻¹ và Hz | @eq:rgd-constant |
| $\tilde C$ | hằng số cho trục đặc biệt của một con quay, cm⁻¹ | @eq:rgd-top |
| $\tilde D$, $D$ | hằng số dãn, cm⁻¹ và Hz | @eq:rgd-stretching |
| $I$ | moment quán tính, u pm² hoặc kg m² | @eq:rgd-constant |
| $m_\mathrm{r}$, $M$ | khối lượng rút gọn, và khối lượng của cả phân tử, u | @eq:rgd-length, @eq:rgd-where-is-it |
| $R_0$, $R_\mathrm{e}$ | độ dài trung bình của trạng thái thấp nhất, và điểm thấp nhất của thung lũng, pm | @sec:rgd-which-length |
| $\theta$ | $hc\tilde B/k$, K | @eq:rgd-top-of-crowd |
| $z$ | khoảng cách từ một nguyên tử đến khối tâm, pm | @eq:rgd-where-is-it |
| $\mu$, $\mathcal E$ | lưỡng cực, D, và điện trường, V/cm | @eq:rgd-field |

## Sáu câu hỏi cho ngày mai

1. Các mức cách xa nhau dần, còn các vạch thì không. Hãy nói vì sao trong một câu, không dùng công thức.
2. Một chiếc lược dày hơn trước. Chuyện gì đã xảy ra với phân tử?
3. Vì sao trong một chất khí ấm, $J$ = 0 gần như trống, dù nó là mức thấp nhất?
4. Đồng vị thứ hai cho bạn điều gì mà vạch thứ hai không cho?
5. Vì sao methane không có chiếc lược nào, và vì sao oxygen không có lưỡng cực mà vẫn có vạch?
6. Từ một chiếc lược, có thể biết ba điều mà không phải chạm vào chất khí. Đó là những điều gì?
