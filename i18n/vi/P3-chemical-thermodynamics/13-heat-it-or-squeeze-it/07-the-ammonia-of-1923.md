---
title: Ammonia năm 1923
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/07-the-ammonia-of-1923.md
source_hash: 22167341
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy, và là cột mốc của tập này.** Bạn cần một máy tính bỏ túi có logarit, tốt hơn nữa là một bảng tính. Các số đo lấy từ bài báo của Larson và Dodge. Chúng được gõ lại hai lần từ ảnh chụp trang báo, cả hai lần đều do một chương trình, và chưa có người nào so chúng với tờ báo.

## Câu hỏi

Hãy cầm lấy các bảng nhiệt. Tính lượng ammonia trong cái ống năm 1923. Rồi nói bạn chắc chắn đến đâu, và cái ống có thể nói gì với các bảng số. Mọi điều bạn đã học ở các Chương 3, 5, 8, 12 và 13 gặp nhau trên trang này. Bạn đã thấy chúng tôi đi qua con đường ấy trong chương này. Bây giờ hãy tự đi, không có chúng tôi, với bốn điểm cùng một lúc.

Năm 1923, một dòng khí chảy chậm qua chất xúc tác trong một cái ống sắt. Nó có 76,2 phần trăm hydrogen, 23,5 phần trăm nitơ và 0,3 phần trăm argon (@fig:sqz-gas-of-1923). Các tác giả cho nó chảy chậm dần, chậm dần, cho đến khi phần ammonia không thay đổi nữa. Họ còn đi từ phía bên kia tới, với quá nhiều ammonia lúc đầu [@larson1923].

::: figure fig:sqz-gas-of-1923 {fig=p3-13-gas-of-1923 width=0.9}
Một nghìn phân tử của khối khí năm 1923: 762 hydrogen, 235 nitơ và ba argon.
:::

Đây là một bộ số liệu để phân tích, và không ai nên làm lại thí nghiệm này. Một cái ống chứa hydrogen ở 100 atmôtphe và 450 °C không phải là thí nghiệm ở nhà, cũng không phải thí nghiệm ở trường. Carl Bosch kể rằng hydrogen đã lấy carbon ra khỏi thép của những cái ống đầu tiên cho đến khi chúng nổ tung, và hydrogen rò ra thường tự bốc cháy [@bosch1932]. Đó là việc của một phòng thí nghiệm được xây dựng riêng cho nó.

::: lab lab:sqz-ammonia-1923 (Các bảng nhiệt đối mặt với một cái ống sắt) {kind=data data=larson-dodge-1923}

Nhiệt độ là 450 °C, tức là 723,15 K. Cho đơn giản, hãy lấy một phần nitơ với ba phần hydrogen. Phần ammonia vì thế thay đổi khoảng 1 phần trăm giá trị của nó.

| $p$ tính bằng atm | $\ce{NH3}$ đo được, phần trăm | $\phi(\ce{N2})$ | $\phi(\ce{H2})$ | $\phi(\ce{NH3})$ |
| ------ | ------ | ------ | ------ | ------ |
| 10 | 2,04 | 1,003 | 1,002 | 1,000 |
| 30 | 5,80 | 1,010 | 1,007 | 1,000 |
| 50 | 9,17 | 1,017 | 1,011 | 0,999 |
| 100 | 16,35 | 1,036 | 1,023 | 0,994 |

Các $\phi$ lấy từ phương trình Peng-Robinson, tính cho hỗn hợp khi cân bằng.

1. **Từ 25 đến 450 °C.** Bắt đầu với $\Delta H^\circ = \qty{-91.80}{kJ/mol}$ và $\Delta S^\circ = \qty{-198.1}{J/(K mol)}$. $\Delta C_p$ của phản ứng, tính bằng J/(K mol), là −44,3 ở 298 K; −39,4 ở 400; −33,3 ở 500; −27,5 ở 600; −22,4 ở 700 và −21,3 ở 723 K. Trung bình của hai giá trị cạnh nhau nhân với bước của $T$ cho một dải của nhiệt. Cũng trung bình ấy nhân với $\ln(T_2/T_1)$ cho một dải của entropy. Cộng các dải lại, và tìm $\Delta H^\circ$ cùng $\Delta S^\circ$ ở 723 K.
2. **Hằng số.** Tính $\Delta G^\circ$ và $K$ ở 723 K.
3. **Khí lí tưởng.** Giải @eq:sqz-root cho bốn áp suất. Một atmôtphe là 1,01325 bar. Mỗi kết quả lệch bao nhiêu phần trăm giá trị của nó?
4. **Khí thực.** Tính $K_\phi$ cho mỗi hàng rồi giải lại.
5. **Vẽ.** Lấy một bản sao của tờ giấy trống ở @fig:sqz-milestone-page. Vẽ độ lệch của cả hai lí thuyết theo áp suất. Hàng điểm nào đứng yên, hàng nào đi bộ? (Các độ lệch của bạn lớn hơn một chút so với ở @fig:sqz-enthalpy-that-fits. Hình ấy dùng khối khí của năm 1923, có cả argon của nó.)
6. **Lật ngược lại.** Từ mỗi phần ammonia đo được, tính $q$ bằng @eq:sqz-one-equation, rồi từ đó tính $K$, với $K_\phi$ của bạn. Lấy trung bình của bốn hằng số. $\Delta_\mathrm{f}H^\circ$ của ammonia phải dịch bao nhiêu để bảng số cho đúng $K$ này?
7. **So sánh.** Đặt nhiệt của bạn cạnh $-45{,}94 \pm \qty{0.35}{kJ/mol}$ của CODATA [@cox1989], và viết một câu mà bạn có thể bảo vệ được.
:::

::: figure fig:sqz-milestone-page {fig=p3-13-milestone-page width=1}
Tờ giấy cho bước 5, có sẵn một điểm của mỗi lí thuyết. Sáu điểm còn lại là việc của bạn.
:::

## So sánh

Hãy tự làm phần của bạn trước.

**Từ 25 đến 450 °C.** Các diện tích là −13,94 kJ/mol và −30,5 J/(K mol). Vậy $\Delta H^\circ = \qty{-105.74}{kJ/mol}$ và $\Delta S^\circ = \qty{-228.6}{J/(K mol)}$.

**Hằng số.** $\Delta G^\circ = \qty{+59.6}{kJ/mol}$ và $K = 5{,}0 \times 10^{-5}$. Với các bước nhỏ hơn, nó là $4{,}90 \times 10^{-5}$, vậy mấy hình thang của bạn làm lệch 1,5 phần trăm. Hãy đi tiếp với 4,90.

**Khí lí tưởng và khí thực.**

| $p$ tính bằng atm | đo được | lí tưởng, phần trăm | độ lệch | $K_\phi$ | thực, phần trăm | độ lệch | $K$ từ phần đo được |
| ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ |
| 10 | 2,04 | 2,20 | +8 | 0,990 | 2,21 | +8 | 4,14 × 10⁻⁵ |
| 30 | 5,80 | 6,09 | +5 | 0,970 | 6,18 | +7 | 4,25 × 10⁻⁵ |
| 50 | 9,17 | 9,44 | +3 | 0,948 | 9,65 | +5 | 4,33 × 10⁻⁵ |
| 100 | 16,35 | 16,18 | −1 | 0,891 | 16,87 | +3 | 4,49 × 10⁻⁵ |

**Vẽ.** Hàng điểm lí tưởng đi một quãng chín phần trăm và cắt số 0 ngay trước 100 atmôtphe. Hàng điểm của khí thực ở đâu cũng cao quá, và nó đi một quãng năm phần trăm.

**Lật ngược lại.** Trung bình của bốn hằng số là $4{,}30 \times 10^{-5}$. Độ dịch là
$$ \delta = \frac{RT}{2}\ln\frac{\qty{4.90}{}}{\qty{4.30}{}} = \frac{\qty{6.013}{}}{2} \times \qty{0.130}{} = \qty{+0.39}{kJ/mol}, $$
và nhiệt tạo thành trở thành −45,51 kJ/mol. Số 2 đứng đó vì phương trình tạo ra hai phân tử. Cả 28 điểm cộng lại đã cho −45,55 (@sec:sqz-turned).

**Chỗ không khớp.** Hãy nhìn cột cuối của bạn. Các hằng số bò dần lên, từ 4,14 đến 4,49. Đó là 8 phần trăm, còn các tác giả nói nhiều nhất là 3. Với khí lí tưởng, con số ấy sẽ là 20 phần trăm, vậy $\phi$ đã làm phần lớn công việc, nhưng không phải tất cả. Phần còn lại là lỗi của phương trình Peng-Robinson? Hay của phép phân tích, ở 10 atmôtphe, khi năm mươi phân tử mới có một ammonia? Bảng này không nói được. Ở các nhiệt độ khác, chúng bò ít hơn. Chúng tôi kể ra để bạn đừng coi phép chỉnh khớp là nhiều hơn những gì nó có.

**Một câu bảo vệ được.** Ví dụ: "Ở 450 °C, lượng ammonia năm 1923 đòi một nhiệt tạo thành gần −45,5 kJ/mol, hơi ra ngoài khoảng của CODATA, nếu entropy trong các bảng là đúng." Nếu trong câu của bạn có chữ "chứng minh" thì hãy viết một câu khác.

## Thay đổi một điều

- Chỉ dùng điểm ở 10 atmôtphe và khí lí tưởng. Bạn được nhiệt bằng bao nhiêu? Đó có phải là ý hay không?
- Giả sử entropy sai và nhiệt đúng. $\Delta S^\circ$ ở 723 K phải bằng bao nhiêu để $K$ thành $4{,}30 \times 10^{-5}$?

**Đáp số của chúng tôi.** Điểm ở 10 atmôtphe cho $K = 4{,}17 \times 10^{-5}$ và độ dịch +0,48 kJ/mol. Ý ấy hay, vì ở đó khí thực hay lí tưởng hầu như không quan trọng. Nó cũng nguy hiểm, vì bây giờ một lần phân tích khí phải gánh tất cả. Entropy sẽ phải là −229,8 chứ không phải −228,7 J/(K mol). Một đơn vị trong 229 có tác dụng bằng 0,39 trong 46. Chỉ có những điểm ở nhiệt độ khác mới phân biệt được hai điều này.
