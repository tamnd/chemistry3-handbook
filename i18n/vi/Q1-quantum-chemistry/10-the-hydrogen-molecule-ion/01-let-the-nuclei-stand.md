---
title: Để hạt nhân đứng yên
source: content/Q1-quantum-chemistry/10-the-hydrogen-molecule-ion/01-let-the-nuclei-stand.md
source_hash: 04d775ea
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba hạt, và hạt nào cũng chuyển động. Với một cây bút chì thì thế là thừa một hạt. Lối thoát cũng lâu đời như cơ học lượng tử, và nó bắt đầu bằng cái cân.

## Con ruồi giữa hai con bò {#sec:ion-fast-and-slow}

Một proton nặng bằng 1836 electron. Hai bên kéo nhau bằng cùng một lực. Vậy electron đáp lại lực này nhanh hơn proton 1836 lần.

::: figure fig:ion-fast-and-slow {fig=q1-10-fast-and-slow width=1}
Con ruồi giữa hai con bò chậm chạp. Trong khi một con bò bước một bước, con ruồi đã ở khắp nơi giữa hai con bò nhiều lần. Bên dưới, cũng điều ấy với các con số: một lần rung của hai proton lâu bằng 100 vòng của một electron.
:::

Hãy hình dung một con ruồi bay vo ve giữa hai con bò trên đường (@fig:ion-fast-and-slow). Hai con bò không cảm thấy lúc này con ruồi đang ở đâu. Nếu có cảm thấy gì, chúng chỉ cảm thấy con ruồi trải ra quanh mình thế nào. Còn con ruồi thì ở mỗi vòng bay đều để ý đến hai con bò, nhưng với nó, chúng đứng yên.

Bây giờ đến các con số. Một electron cần chừng $1{,}5 \times 10^{-16}$ s cho một vòng quanh proton (Chương 1). Hai proton của $\ce{H2+}$ rung qua rung lại, và bước đầu tiên của sự rung ấy là 2192 cm⁻¹ theo phép tính của chính chúng tôi. Đó là tần số $6{,}57 \times 10^{13}$ lần mỗi giây, nên một lần rung kéo dài $1{,}52 \times 10^{-14}$ s. Trong thời gian ấy, electron đã đi 100 vòng.

Vậy ta chia công việc làm hai.

1. *Đóng đinh hai proton* ở một khoảng cách $R$ nào đó. Khi ấy chỉ electron chuyển động. Hãy tìm năng lượng thấp nhất của nó.
2. *Cộng thêm năng lượng đẩy* của hai proton, bằng $1/R$ tính theo hartree khi $R$ tính theo bohr. Tổng là một con số, $E(R)$.

Rồi nhổ đinh ra, đổi $R$ một chút, và làm lại từ đầu.

::: definition def:ion-born-oppenheimer (Hạt nhân đứng yên) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong **gần đúng Born-Oppenheimer**, các hạt nhân đứng yên trong khi ta giải phương trình sóng của các electron. Năng lượng thu được, cộng với năng lượng đẩy giữa các hạt nhân, là một hàm của vị trí các hạt nhân. Với hai hạt nhân, đó là **đường cong thế năng** $E(R)$.
:::

## Một đường cong từ nhiều bài toán {#sec:ion-one-curve}

@fig:ion-curve-from-problems cho thấy đường cong lớn lên thế nào. Mỗi điểm là một bài toán riêng, được giải từ đầu. Bản thân phân tử không bao giờ đứng ở một điểm nào trong số ấy. Chúng là những câu hỏi mà *chúng ta* đặt ra: đứng ở đây thì tốn bao nhiêu?

::: figure fig:ion-curve-from-problems {fig=q1-10-curve-from-many-problems width=1}
Bảy khoảng cách, bảy bài toán, bảy năng lượng. Đường đi qua chúng là đường cong thế năng của $\ce{H2+}$. Điểm thấp nhất của nó ở 105,7 pm. Về bên phải, nó tiến đến −0,5 hartree, năng lượng của một nguyên tử hydrogen với một proton trần ở rất xa.
:::

Hãy đọc đường cong từ bên phải. Ở rất xa là một nguyên tử hydrogen và một proton trần: −0,5 $E_\mathrm{h}$. Lại gần thì năng lượng giảm. Nó thấp nhất ở 2,00 bohr, tức 105,7 pm. *Độ sâu* ở đó là 2,79 eV, tính từ hai phần tách rời. Gần hơn nữa thì lực đẩy của hai proton thắng, và đường cong dựng lên như một bức tường.

Ở bước thứ hai của công việc, các hạt nhân lại được phép chuyển động. Chúng chuyển động *trên* đường cong, như một quả bóng lăn trong thung lũng. Tất cả những gì chúng cảm thấy về electron là độ cao của $E(R)$. Trong Chương 4, một cái lò xo đã đứng thay chỗ của đường cong này. Bây giờ bạn biết cái lò xo ấy từ đâu ra.

::: example ex:ion-three-ions (Một đường cong cho ba ion)
*Có đúng thế không?* Có một phép thử. Electron không cảm thấy hạt nhân nặng bao nhiêu. Vậy $\ce{H2+}$, $\ce{HD+}$ và $\ce{D2+}$ phải có *cùng một* đường cong. Cái khác nhau là sự rung trên đó. Hạt nhân nặng hơn có năng lượng điểm không nhỏ hơn (Chương 4), nên phần độ sâu còn lại lớn hơn.

*Phép tính.* Đường cong chính xác có độ sâu 2,7928 eV. Chúng tôi cho ba cặp hạt nhân rung trên đó. Một phép đo làm vỡ một phân tử đang rung, nên nó tìm thấy độ sâu đã trừ đi năng lượng điểm không.

| Ion | Năng lượng điểm không, eV | Độ sâu còn lại, eV | Giá trị trong NIST WebBook, eV |
| --- | --: | --: | --: |
| $\ce{H2+}$ | 0,1426 | 2,6503 | 2,6507 |
| $\ce{HD+}$ | 0,1236 | 2,6692 | 2,6677 |
| $\ce{D2+}$ | 0,1011 | 2,6917 | 2,6919 |

Một đường cong dùng được cho cả ba ion, và nó đúng đến một hay hai phần nghìn electronvolt [@linstrom2026].
:::

Đó cũng là lời đáp cho một câu hỏi mà có thể bạn mang theo từ Tập P1. Ở đó, ion có độ sâu 2,65 eV và độ dài 105,2 pm, còn ở đây nó có 2,79 eV. Cả hai đều đúng. 2,65 eV là cái giá bạn phải trả cho một phân tử đang rung, còn 2,79 eV là độ sâu của đường cong. Hai độ dài, 105,2 pm từ ánh sáng của ion và 105,7 pm từ phương trình sóng, khác nhau nửa phần trăm.

Bức tranh này bỏ qua điều gì? Ba điều, và mỗi điều có độ lớn của nó.

- *Các hạt nhân kéo lê electron theo một chút.* Đó là phần nghìn electronvolt trong bảng.
- *Tốc độ và kích thước.* Phương trình không biết đến thuyết tương đối, và proton trong đó là một điểm.
- *Một đường cong thứ hai.* Khi hai đường cong lại gần nhau, một hạt nhân chậm có thể đi từ đường này sang đường kia. Khi ấy từ "đường cong của phân tử" mất ý nghĩa. Tập P5 có những trường hợp như vậy, và đó là điều xảy ra khi ánh sáng làm vỡ một phân tử.

::: check chk:let-the-nuclei-stand
1. Trong một phân tử iodine (iot), các hạt nhân nặng gấp 126 lần trong $\ce{H2+}$. Đó là trường hợp tốt hơn hay xấu hơn cho việc để hạt nhân đứng yên?
2. Về bên phải, đường cong của $\ce{H2+}$ tiến đến −0,5 hartree. Ở đầu ấy có gì? Hãy trả lời bằng lời.
3. Một người bạn nói: "Ở 200 pm, phân tử có năng lượng −0,55 hartree." Câu ấy đúng theo nghĩa nào, và sai ở đâu?
4. Vì sao phép đo tìm thấy độ sâu của $\ce{D2+}$ lớn hơn của $\ce{H2+}$, dù cả hai có cùng một đường cong?
:::

Chúng ta đã có cách làm, và nó cần năng lượng của electron ở mỗi khoảng cách. Trước khi hỏi đáp án chính xác, ta đoán bằng hai nguyên tử.
