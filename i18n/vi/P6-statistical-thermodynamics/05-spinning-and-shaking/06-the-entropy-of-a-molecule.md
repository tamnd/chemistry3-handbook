---
title: Entropy của một phân tử
source: content/P6-statistical-thermodynamics/05-spinning-and-shaking/06-the-entropy-of-a-molecule.md
source_hash: a16957b6
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhiệt dung đã xong. Bây giờ ta cộng entropy của một chất khí, từng phần một, và lấp khoảng hở mà Chương 4 để lại.

## Các phần {#sec:stp-entropy-parts}

Với mỗi chuyển động của phân tử, entropy là $U/T + Nk\ln q$ (@eq:prt-entropy). Chuyển động bay có công thức riêng, trong đó có $N!$ (@eq:mon-sackur-tetrode). Với một mol phân tử thẳng đang quay, $U/T$ là $R$, nên
$$ S_\mathrm{rot} = R\left(\ln\frac{T}{s\,\theta_\mathrm{r}} + 1\right). $$ {#eq:stp-rot-entropy}
Với dao động, đặt $x = \theta_\mathrm{v}/T$, entropy là
$$ S_\mathrm{vib} = R\left(\frac{x}{\mathrm{e}^x-1} - \ln(1-\mathrm{e}^{-x})\right). $$ {#eq:stp-vib-entropy}

::: example ex:stp-nitrogen (Nitơ ở 25 °C)
*Bay.* Khối lượng là 28,01 u, và kết quả là 150,42 J/(K mol) (bước sóng có ở @exr:mon-nitrogen-wave).

*Quay.* $T/(2\theta_\mathrm{r}) = 298{,}15/(2\times2{,}863) = 52{,}07$. Logarit là 3,952, nên
$$ S_\mathrm{rot} = \qty{8.3145}{J/(K mol)}\times(\qty{3.952}{} + 1) = \qty{41.18}{J/(K mol)}. $$

*Dao động.* $x = 11{,}2$, và dao động cho 0,001 J/(K mol).

*Tổng.* $150{,}42 + 41{,}18 = \qty{191.60}{J/(K mol)}$. Bảng ghi 191,61 [@janaf1998].

*Nhìn lại.* Đã tìm ra 41 đơn vị còn thiếu. Trong một mol nitơ, mỗi phân tử có 52 cách quay, và 5,9 triệu cách bay.
:::

::: figure fig:stp-entropy-parts {fig=p6-05-entropy-in-parts width=1}
Entropy của năm khí ở 25 °C và 1 bar, chia thành từng phần. Chuyển động bay luôn là phần lớn nhất. Vào một ngày ấm, dao động góp rất ít.
:::

Hãy so các thanh của @fig:stp-entropy-parts. Khối lượng làm nên chỗ khác nhau ở phần thứ nhất, còn hình dạng làm nên chỗ khác nhau ở phần thứ hai. Chlorine dài và nặng, nên $\theta_\mathrm{r}$ của nó nhỏ và phần quay của nó lớn.

| Khí | bay | quay | dao động | electron | tổng | bảng |
| -------- | ------: | ------: | ------: | ------: | -------: | -------: |
| $\ce{N2}$ | 150,42 | 41,18 | 0,00 | 0 | 191,60 | 191,61 |
| $\ce{CO}$ | 150,42 | 47,23 | 0,00 | 0 | 197,65 | 197,65 |
| $\ce{O2}$ | 152,08 | 43,88 | 0,04 | 9,13 | 205,13 | 205,15 |
| $\ce{Cl2}$ | 162,00 | 58,65 | 2,24 | 0 | 222,89 | 223,08 |
| $\ce{CO2}$ | 156,05 | 54,72 | 3,01 | 0 | 213,79 | 213,79 |
| $\ce{H2O}$ | 144,91 | 43,77 | 0,03 | 0 | 188,72 | 188,83 |

Table: Entropy ở 25 °C và 1 bar, tính bằng J/(K mol), từ khối lượng và từ các hằng số của phổ. Cột cuối lấy từ [@janaf1998], còn với $\ce{CO2}$ lấy từ [@cox1989].

## Oxygen có ba trạng thái, chỗ khí khác chỉ có một {#sec:stp-oxygen-spin}

Nếu không có cột electron, oxygen sẽ có 196,00. Bảng ghi 205,15. Sai chín đơn vị là không chấp nhận được, vì với nitơ ta đã trúng đến 0,01.

Oxygen là chất khí dính vào nam châm (@sec:lew-oxygen). Hai electron của nó không ghép đôi, và spin của chúng cùng chiều. Q1 gọi đó là một triplet (@def:spi-singlet-triplet): hai spin cùng nhau có thể đứng theo *ba* cách, và cả ba có năng lượng gần như bằng nhau (@fig:stp-three-states). Vậy mỗi phân tử có ba trạng thái, dù nó đang làm gì khác. Nghĩa là $q_\mathrm{el} = 3$, và
$$ R\ln3 = \qty{9.13}{J/(K mol)}. $$

::: figure fig:stp-three-states {fig=p6-05-three-states-of-oxygen width=1}
Trạng thái thấp nhất của các electron trong $\ce{N2}$ và trong $\ce{O2}$. Nitơ có một trạng thái. Oxygen có ba trạng thái với năng lượng gần như bằng nhau, nên mỗi phân tử có ba cách.
:::

::: example ex:stp-oxygen-spin (Oxygen ở 25 °C)
$$ \qty{152.08}{} + \qty{43.88}{} + \qty{0.04}{} + \qty{9.13}{} = \qty{205.13}{J/(K mol)}. $$

*Nhìn lại.* Nhiệt dung không hề biết đến ba trạng thái này, cũng như không hề biết đến $s$. Thừa số 3 như nhau ở mọi nhiệt độ. (Gần không độ thì nó sẽ lộ ra. Ở đó, so với $kT$, ba năng lượng không còn bằng nhau nữa. Nhưng oxygen đã thành chất rắn từ rất lâu trước đó.)
:::

## Nước quay quanh ba trục {#sec:stp-water}

Phân tử thẳng có hai trục. Mọi phân tử khác có ba, và mỗi trục có hằng số riêng. Với nước, các hằng số là 27,877; 14,512 và 9,285 cm⁻¹ [@cccbdb2022], nên ba nhiệt độ là 40,11; 20,88 và 13,36 K.

::: figure fig:stp-water-axes {fig=p6-05-water-turns-three-ways width=1 interactive=water-turns-three-ways}
Ba trục của phân tử nước. Các hydrogen nhẹ chạy trên những vòng tròn khác nhau, nên các bậc cũng khác nhau. Trong hình động, bạn quay phân tử quanh từng trục.
:::

::: law law:stp-water (Một vật quay) {lean="none: diện tích của cái tổng cho một quả cầu, và tích của ba độ rộng; một bài tập chỉ ra trường hợp quả cầu"}
Phân tử có các nguyên tử không nằm trên một đường thẳng thì có ba nhiệt độ quay $\theta_1$, $\theta_2$ và $\theta_3$. Khi $T$ lớn hơn cả ba rất nhiều,
$$ q_\mathrm{rot} = \frac{\sqrt\pi}{s}\,\sqrt{\frac{T^3}{\theta_1\theta_2\theta_3}}, \qquad C_\mathrm{rot} = \tfrac32R. $$ {#eq:stp-water}
:::

Bạn nhìn ra ba bình phương: mỗi trục đem theo một thừa số $\sqrt T$, và vì thế nửa $R$. Con số $\sqrt\pi$ đến từ các quả chuông. Ở @exr:stp-ball, bạn tìm ra nó cho một phân tử tròn như quả bóng.

::: example ex:stp-water (Hơi nước ở 25 °C)
Nửa vòng tráo hai hydrogen cho nhau, nên $s = 2$. Khi ấy
$$ q_\mathrm{rot} = \frac{\qty{1.7725}{}}{2}\sqrt{\frac{(\qty{298.15}{K})^3}{\qty{40.11}{K}\times\qty{20.88}{K}\times\qty{13.36}{K}}} = \qty{43.13}{}. $$
Năng lượng là $\tfrac32kT$ cho mỗi phân tử, nên
$$ S_\mathrm{rot} = R\left(\ln\qty{43.13}{} + \tfrac32\right) = \qty{43.77}{J/(K mol)}. $$
Cộng với phần bay và phần dao động, ta được $144{,}91 + 43{,}77 + 0{,}03 = 188{,}7$ J/(K mol).

*Nhìn lại.* Bảng ghi 188,83. Chúng tôi không truy ra phần 0,1 còn lại. Một lí do dễ có là phân tử không cứng. Hình dạng của nó thay đổi khi nó quay nhanh.
:::

## Ai đã tính bảng số của bạn? {#sec:stp-table-or-test}

Các tổng của ta khớp với bảng số đến vài phần trăm đơn vị. Đây có phải là một phép thử không? Đến giờ bạn đã quen câu hỏi này. Trong các bảng số, entropy của các khí nhỏ được *tính* từ phổ, theo đúng cách của ta và cẩn thận hơn. Hai cái tổng khớp nhau chỉ cho biết rằng ta cộng đúng.

::: figure fig:stp-table-or-test {fig=p6-05-table-or-test width=1}
Hai con đường đến entropy của một chất khí. Con đường ánh sáng cần khối lượng và các mức. Con đường nhiệt bắt đầu từ một tinh thể gần không độ. Hầu hết bảng số in con đường ánh sáng. Phải có cả hai thì mới thành một phép thử.
:::

Một phép thử cần con đường kia của @fig:stp-table-or-test: một tinh thể gần không độ, một sợi dây đốt, và mọi bước nhảy cho đến chất khí. Với oxygen, người ta đã đi cả hai con đường, và chúng khớp nhau (@sec:low-size). Với ba khí thì chúng không khớp:

- Với carbon monoxide, con đường nhiệt cho ít hơn 4,6 J/(K mol) (@sec:low-co). Trong tinh thể, một số phân tử nằm ngược đầu, và dây đốt không nhìn thấy điều đó.
- Với hơi nước, con đường ấy cho ít hơn 3,4. Chương 9 đếm xem các hydrogen của nước đá có thể nằm theo bao nhiêu cách.
- Với hydrogen, con đường ấy cũng cho ít hơn, và Chương 6 nói vì sao.

Trong cả ba trường hợp, ánh sáng nói đúng về chất khí, còn tinh thể thì giữ một bí mật. *Vậy phép đếm trạng thái trong một chất khí có thể cho bạn biết một chất rắn đang làm gì.* Chẳng ai đòi hỏi phép đếm nhiều đến thế.
