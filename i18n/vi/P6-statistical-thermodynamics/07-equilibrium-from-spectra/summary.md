---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/summary.md
source_hash: 0f460fbf
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:keq-summary gom cả chương vào một hình vẽ. Hãy đi theo bốn dòng từ trái sang phải, và ở mỗi dòng, nói nó làm gì với HD khi lạnh.

::: figure fig:keq-summary {fig=p6-07-summary-spectrum-to-constant width=1}
Từ khối lượng và phổ đến một hằng số cân bằng: khối lượng, chuyển động quay, dao động và sàn. Các con số là của $\ce{H2 + D2 <=> 2 HD}$ ở 298,15 K.
:::

- *Các tấm thẻ.* Những nửa thẻ được xáo lên cho hằng số bằng 4. Phân tử có hai đầu khác nhau chiếm hai góc, phân tử có hai đầu giống nhau chiếm một góc (@sec:keq-cards).
- *Một cái sàn.* Muốn so các phân tử khác nhau, hãy tính mọi năng lượng từ các nguyên tử rời. Bước từ sàn này lên sàn kia là $\Delta E_0$ (@def:keq-delta-e0).
- *Cái giá và con số.* $K$ là tỉ số của các trạng thái mở, nhân với một thừa số cho cái giá (@law:keq-ratio). Khi lạnh thì cái giá quyết định, khi nóng thì con số quyết định.
- *HD.* Khối lượng và chuyển động quay cho 4,25, sàn đưa nó xuống 3,26, còn số đo ở gần nhiệt độ này là 3,28 (@ex:keq-hd-parts). Có cái sàn vì không liên kết nào đứng yên được.
- *HI.* Năm phần từ 1 đến 18 000 cho 54, còn số đo là 53 (@ex:keq-hydrogen-iodide). Cái sàn đến từ một lượng nhiệt, nên phép thử này không chỉ đến từ ánh sáng.
- *Iodine.* Ở 1000 K, liên kết tốn 18 $RT$, thế mà vẫn có 3 % số phân tử đã tách. Hai nguyên tử tự do có số trạng thái gấp $1{,}8\times10^5$ lần phân tử (@ex:keq-iodine-atoms).
- *Giới hạn.* Ở nhiệt độ phòng, 1 kJ/mol trong cái sàn là một thừa số 1,5 (@sec:keq-exponent). Những phần lỏng lẻo không phải lò xo mà cũng không tự do (@sec:keq-loose-parts). Hằng số không có đồng hồ (@pit:keq-no-clock).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| ---------------------------------- | ------------ | ------------------------------ |
| $K = \prod_i\left(\frac{q_i^\circ}{N_\mathrm{A}}\right)^{\nu_i}\mathrm{e}^{-\Delta E_0/(RT)}$ | @eq:keq-ratio | các khí lí tưởng ở cân bằng, mỗi $q$ tính từ sàn của chính nó |
| $\frac{q^\circ}{N_\mathrm{A}} = \frac{kT}{p^\circ\Lambda^3}\,q_\mathrm{rot}\,q_\mathrm{vib}\,q_\mathrm{el}$ | @eq:keq-chairs | các chuyển động không làm phiền nhau, ở 1 bar |
| $\prod_i m_i^{3\nu_i/2}$ | @eq:keq-mass-factor | số phân tử không thay đổi |
| $K = \prod_i s_i^{-\nu_i}$ | @eq:keq-hot-limit | trao đổi đồng vị, $kT$ lớn so với mọi bậc |
| $\Delta H^\circ = \Delta E_0 + \sum_i\nu_i(U_i + RT)$ | @eq:keq-vant-hoff | các khí lí tưởng |
| $x = \sqrt{K/(K + 4p/p^\circ)}$ | @eq:keq-share-split | một phân tử vỡ thành hai phần giống nhau, và không có khí nào khác: $p$ là áp suất chung |

Những con số đáng thuộc lòng. $K$ của các tấm thẻ là 4, còn HD có 3,26 ở nhiệt độ phòng. Ở 1 bar, một liên kết chịu thua khi $D_0$ gấp 12 đến 16 lần $RT$.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $\Delta E_0$ | độ chênh giữa các mức thấp nhất, cho một mol phản ứng theo phương trình đã viết, J/mol | @def:keq-delta-e0 |
| $q_i^\circ$ | tổng của một phân tử trong chỗ rộng của chất khí ở 1 bar, cho một mol, 1/mol | @law:keq-ratio |
| $\nu_i$ | hệ số của chất trong phương trình, âm ở vế trái, không có đơn vị | @law:keq-ratio |
| $s_i$ | số đối xứng, không có đơn vị | @law:keq-hot-limit |
| $U_i$ | năng lượng trung bình của một mol, tính từ sàn của nó, J/mol | @law:keq-vant-hoff |
| $x$ | phần HD, hoặc phần phân tử đã tách, không có đơn vị | @eq:keq-share-hd, @eq:keq-share-split |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Hai loại thẻ được cắt đôi và xáo lên. Vì sao hằng số là 4 chứ không phải 1? (@sec:keq-cards)
2. Khi một phân tử biến thành phân tử khác, phải tính các năng lượng từ đâu? (@sec:keq-one-vessel)
3. Vì sao hydrogen lạnh có ít HD hơn các tấm thẻ? (@sec:keq-floors)
4. Vì sao khối lượng không có tiếng nói ở giới hạn nóng? (@sec:keq-hot)
5. Làm sao một phân tử vỡ được khi $kT$ chỉ là một phần nhỏ của liên kết? (@sec:keq-hot-apart)
6. Có người đưa cho bạn xem một hằng số tính ra. Bạn hỏi gì trước tiên? (@sec:keq-exponent)
