---
title: Vạch nặng
source: content/Q1-quantum-chemistry/05-the-hydrogen-atom/07-the-heavy-line.md
source_hash: 63632421
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần tám con số, một máy tính bỏ túi có chín chữ số và giấy kẻ ô vuông. Một chương trình đã đọc các con số từ cơ sở dữ liệu. Chưa có người nào so chúng với cơ sở dữ liệu.

## Câu hỏi

Hạt nhân nằm ở giữa nguyên tử, nhỏ hơn nguyên tử một trăm nghìn lần. Không kính hiển vi quang học nào cho thấy nó. Bạn có *cân* được nó không, chỉ bằng màu của một ngọn đèn?

::: lab lab:hat-the-heavy-line (Cân một hạt nhân bằng tám bước sóng) {kind=data data=hydrogen-lines}

Ở đây bạn chỉ làm việc với các con số. Đừng tự chế một cái đèn cho bài này. Ống chứa hydrogen cần một điện áp có thể giết người.

Đây là bước sóng của bốn vạch trong chân không, với hydrogen nhẹ và hydrogen nặng [@kramida2024]. Chữ số cuối không chắc chắn vài đơn vị, riêng vạch đỏ thì đến chín đơn vị.

| Mức trên $n$ | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: |
| $\ce{H}$, nm | 656,4632 | 486,2691 | 434,1691 | 410,2899 |
| $\ce{D}$, nm | 656,2824 | 486,1358 | 434,0501 | 410,1775 |

**Việc của bạn.**

1. **Trước khi tính.** Nguyên tử nào có sóng ngắn hơn, và vì sao? Độ dịch tính bằng nm có như nhau ở cả bốn vạch không? Hãy viết ra điều bạn đoán.
2. **Hằng số của mỗi nguyên tử.** Với mỗi số trong tám số, hãy tính $R = \dfrac{1}{\lambda}\Big/\left(\dfrac14 - \dfrac1{n^2}\right)$, theo đơn vị 1/cm. Một cm là $10^7$ nm. Bốn giá trị của một nguyên tử có bằng nhau không?
3. **Một con số cho độ dịch.** Với mỗi vạch, hãy tính $\lambda_\mathrm{H}/\lambda_\mathrm{D} - 1$. Bạn được bốn số nhỏ. Hãy lấy trung bình.
4. **Khối lượng.** Theo @eq:hat-mass-factor, con số ở bước 3 gần đúng bằng $\dfrac{m_\mathrm{e}}{m_\mathrm{H}} - \dfrac{m_\mathrm{e}}{m_\mathrm{D}}$, với khối lượng của hai hạt nhân. Với proton, $m_\mathrm{e}/m_\mathrm{H} = 1/1836{,}153$. Hãy tìm $m_\mathrm{D}/m_\mathrm{e}$, rồi tìm $m_\mathrm{D}/m_\mathrm{H}$.
5. **Bạn chắc đến đâu?** Hãy đổi chữ số cuối của một bước sóng đi một đơn vị, và xem khối lượng xê dịch bao nhiêu. Trong bốn vạch, bạn tin vạch nào nhất?
6. **Một dự đoán.** Hạt nhân của tritium (triti) nặng bằng 5497 electron. Vạch đỏ của nó nằm ở đâu?

:::

::: figure fig:hat-data-lab-lines-plot {fig=q1-05-data-lab-lines-plot width=0.95}
Một cái khung cho bước 2. Trong đó có chỗ cho tám điểm, mỗi nguyên tử bốn điểm. Chúng tôi không vẽ các điểm, vì đó là việc của bạn.
:::

## So sánh

Hãy tự làm trước đã. Đây là các con số của chúng tôi.

- **Các hằng số.** Với $\ce{H}$: 109 678,7; 109 678,6; 109 678,6 và 109 678,5 trên một cm. Với $\ce{D}$: 109 708,9; 109 708,7; 109 708,6 và 109 708,6. Bốn giá trị của một nguyên tử khớp nhau đến 2 phần triệu. Hai nguyên tử chênh nhau 30, tức là 270 phần triệu. Không ai có thể lẫn hai nguyên tử này với nhau.
- **Độ dịch.** 2,755; 2,742; 2,742 và 2,740, mỗi số nhân với $10^{-4}$. Trung bình là $2{,}745 \times 10^{-4}$, 1 phần trong 3640. Tính bằng nm thì các độ dịch *không* bằng nhau: 0,181; 0,133; 0,119 và 0,112. Sóng dài hơn thì dịch một đoạn lớn hơn.
- **Khối lượng.** $m_\mathrm{e}/m_\mathrm{H} = 5{,}446 \times 10^{-4}$. Trừ độ dịch đi thì còn $2{,}701 \times 10^{-4}$. Vậy hạt nhân nặng bằng 3702 electron, tức là gấp 2,016 lần proton. Cân trong một cái bẫy ion thì được 1,999 lần [@codata2022].
- **Chắc đến đâu.** Đổi 0,0001 nm ở vạch đỏ thì khối lượng xê dịch bằng 2 khối lượng electron. Độ không chắc chắn của vạch đỏ cho phép xê dịch lên hoặc xuống chừng 30. Ba vạch kia được biết chính xác hơn.
- **Dự đoán.** Thừa số cho tritium cho 656,232 nm, cách vạch đỏ của hydrogen nhẹ 0,238 nm.

**Số liệu nói gì.** Màu của ánh sáng cho biết khối lượng của hạt nhân, đúng đến 1 %. Không ai phải đặt nguyên tử nào lên cân, và không ai chạm vào nguyên tử nào.

**Phần còn lại.** Khối lượng của ta lớn quá 0,9 %, và bốn vạch không phân tán quanh giá trị thật. Cả bốn đều nằm về một phía. Vậy đây không phải là một sai số ngẫu nhiên. Có phải tại phương trình, vì nó bỏ qua thuyết tương đối và spin không? Không. Hai thứ ấy làm các vạch của hai nguyên tử xê dịch gần như cùng một tỉ lệ, nên chúng biến mất trong tỉ số. Nguyên nhân nằm trong các con số của bảng. Vạch đỏ có bảy phần nhỏ, và có hơn một cách lấy trung bình của chúng. Với deuterium, cơ sở dữ liệu cho trung bình đơn giản của các mức nhỏ. Với hydrogen, mức $n = 2$ của nó nằm trên trung bình đơn giản 6 phần triệu eV. Vậy ta đã so hai trung bình không lấy theo cùng một cách.

**Cùng loại so với cùng loại.** Có một phần nhỏ của vạch đỏ được đo ở cả hai nguyên tử: 656,466464 nm ở hydrogen nhẹ và 656,287893 nm ở hydrogen nặng [@kramida2024]. Độ dịch là $2{,}7209 \times 10^{-4}$. Với một con số tốt như thế, công thức ngắn ở bước 4 quá thô. Hãy dùng @eq:hat-mass-factor cho cả hai nguyên tử:
$$ \frac{\lambda_\mathrm{H}}{\lambda_\mathrm{D}} = \frac{1 + m_\mathrm{e}/m_\mathrm{H}}{1 + m_\mathrm{e}/m_\mathrm{D}}. $$
Hạt nhân nặng bằng 3670,4 electron. Bẫy ion nói 3670,5. Vẫn là phương trình đơn giản ấy với khối lượng proton ấy, mà sai số đã giảm từ một phần trăm xuống còn vài phần trong 100 000. Phương trình để lại cùng một phần sót ở hai nguyên tử, 4,8 phần triệu, và trong tỉ số thì không còn gì của nó.

**Câu hỏi cuối.** Bạn đã dùng khối lượng của proton như một số cho trước. Giả sử không ai cho bạn biết số ấy. Bạn có tìm được cả hai khối lượng từ tám con số không? Hãy thử viết ra hai phương trình, và xem còn thiếu cái gì.
