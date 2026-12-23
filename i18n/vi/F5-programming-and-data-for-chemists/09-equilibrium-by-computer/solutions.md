---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/solutions.md
source_hash: fa68b17d
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:building-stones
1. $\ce{HPO4^{2-}}$ có một $\ce{H+}$ và một $\ce{PO4^{3-}}$, không có gì của các viên khác. Điện tích là $1 - 3 = -2$. Khớp.
2. Chỉ bộ thứ nhất, ($\ce{H+}$, $\ce{NH4+}$). Trong bộ này, $\ce{NH3}$ là $\ce{NH4+}$ với $-1$ của $\ce{H+}$. Với ($\ce{H+}$, $\ce{OH-}$) thì không ai viết được $\ce{NH3}$, và chính $\ce{OH-}$ cũng là một từ làm từ $\ce{H+}$. Bộ thứ ba thừa một viên gạch, vì $\ce{NH4+}$ ghép được từ hai viên kia.
3. $\lg c = 9{,}252 - 8 - 5 = -3{,}748$, vậy là $1{,}8 \times 10^{-4}$ mol/L.
4. Lượng của nó hầu như không đổi, dù vài hạt tan trong đó làm gì đi nữa. Vì vậy nó là một con số cố định, và đã nằm sẵn trong các hằng số.
:::

::: answer chk:what-was-put-in-is-still-there
1. Tổng của $\ce{H+}$. Ba $\ce{HCO3-}$ mang theo 3, $\ce{CO2}$ mang 2 cho mỗi phần của 0,5, và $\ce{NaOH}$ mang $-1$. Vậy là $3 + 1 - 1 = 3{,}0$ chứ không phải 5,0. Ai viết 5,0 là đã cho $\ce{OH-}$ dấu cộng.
2. Tổng của $\ce{CO3^{2-}}$ tăng 0,3 và tổng của $\ce{H+}$ tăng 0,6 mmol/L.
3. Không tổng nào. Sodium và chloride không có mặt trong tên nào của 15 tên, nên chúng không lấy gì và không cho gì. (Chúng góp vào lực ion, và bạn cần đến chúng khi hiệu chỉnh ở @sec:eqc-salt.)
4. Bảy.
:::

::: answer chk:think-in-powers-of-ten
1. Nó chỉ giữ nguyên bước $-0{,}6$. Hai bước kia dài hơn một luỹ thừa của mười. Chương trình rút ngắn chúng, và rút ngắn luôn các bước của những viên gạch khác theo cùng một tỉ lệ.
2. Tính với lượng thường, hệ số là $1 - 2{,}303 \times 0{,}6 = -0{,}38$, nên được $-7{,}6 \times 10^{-6}$ mol/L. Tính với logarit, nó là $10^{-0{,}6} = 0{,}25$, nên được $5{,}0 \times 10^{-6}$ mol/L.
3. $2{,}303 \times 2 \times 2 \times 0{,}01 = 0{,}092$.
4. Năm bước ấy thuộc về nhau. Chúng là đường đi thẳng đến điểm mà cả năm tiếp tuyến gặp nhau. Nếu bạn rút ngắn một bước, bạn đi sang một hướng khác, một hướng chẳng ai bảo bạn đi.
:::

::: answer chk:read-the-bottle
1. $\ce{Mg^{2+}}$. Nó có 0,5 mmol/L, còn $\ce{HCO3-}$ có 5, gấp mười lần.
2. Cứ tăng một đơn vị pH thì tỉ số của $\ce{NH3}$ so với $\ce{NH4+}$ lớn lên mười lần. Lúc trước là 0,0044 so với 0,196, vậy bây giờ là $0{,}22$ so với 1. Trong 0,2 mmol/L, đó là khoảng 0,037 mmol/L. (Mười lần 0,0044 là 0,044. Con số này hơi nhiều quá, vì $\ce{NH4+}$ ít đi.)
3. Không. Có $6 \times 10^{-8}$ mmol/L, và trong một lít, chừng ấy vẫn là khoảng $4 \times 10^{13}$ phân tử. Nói "gần như không có" thì đúng.
4. Tổng của $\ce{H+}$ giảm 1 mmol/L, từ 4,7 xuống 3,7. pH đổi ít hơn trong nước tinh khiết. Ở đó, 1 mmol/L $\ce{NaOH}$ cho pH 11, còn ở đây $\ce{CO2}$ và một phần $\ce{HCO3-}$ nhận lấy $\ce{OH-}$.
:::

::: answer chk:which-constant-matters
1. Hằng số của $\ce{NH4+}$, 9,252.
2. Chẳng hạn một hằng số sai, và một dạng bị thiếu trong danh sách.
3. Với $\ce{HPO4^{2-}}$. Phần hiệu chỉnh tăng theo bình phương của điện tích, nên nó lớn gấp bốn lần.
4. Với một tỉ lệ hay một pH mà bạn làm tròn đến 0,1 thì không đáng kể. Nếu có người đo pH đến 0,01, hoặc nếu bạn muốn biết hai bảng có lấy từ cùng một phép đo không, thì đáng kể.
:::

## Những bước đầu tiên

::: answer exr:eqc-five-rows
(a) Xem bảng trong lời giải. (b) $\ce{MgOH+}$, vì nó được ghép với $\ce{OH-}$. (c) 11,40.
:::

::: solution exr:eqc-five-rows
(a)

| Dạng | H⁺ | Mg²⁺ | CO₃²⁻ | SO₄²⁻ | Điện tích |
| ------ | --: | --: | --: | --: | --------------- |
| $\ce{MgOH+}$ | −1 | 1 | | | $-1 + 2 = +1$ |
| $\ce{HSO4-}$ | 1 | | | 1 | $1 - 2 = -1$ |
| $\ce{CO2}$ | 2 | | 1 | | $2 - 2 = 0$ |
| $\ce{MgHCO3+}$ | 1 | 1 | 1 | | $1 + 2 - 2 = +1$ |
| $\ce{MgSO4}$ | | 1 | | 1 | $2 - 2 = 0$ |

(b) $\ce{MgOH+}$ là $\ce{Mg^{2+}}$ với một phân tử nước đã mất một $\ce{H+}$. Nước không được đếm, nên còn lại $-1$ của $\ce{H+}$.

(c) Bảng kia bắt đầu từ $\ce{HCO3-}$, còn ta bắt đầu từ $\ce{H+}$ và $\ce{CO3^{2-}}$. Vì vậy hãy cộng thêm hằng số của $\ce{HCO3-}$: $1{,}07 + 10{,}329 = 11{,}40$.
:::

::: answer exr:eqc-three-totals
(a) $\ce{H+}$ 10, $\ce{Ac-}$ 10 mmol/L. (b) $\ce{H+}$ 4, $\ce{Ac-}$ 10. (c) $\ce{H+}$ 4, $\ce{CO3^{2-}}$ 7. (d) Chúng không có mặt trong dạng nào khác.
:::

::: solution exr:eqc-three-totals
(a) Mỗi $\ce{HAc}$ là một $\ce{H+}$ và một $\ce{Ac-}$. Trong nước chỉ một ít bị tách ra, nhưng điều đó không can gì đến các tổng.

(b) Muối mang theo 10 $\ce{Ac-}$ và không có $\ce{H+}$ nào. Acid mang theo 4 $\ce{H+}$.

(c) Muối carbonate mang theo 5 $\ce{CO3^{2-}}$. Mỗi $\ce{CO2}$ là hai $\ce{H+}$ và một $\ce{CO3^{2-}}$, nên 2 mmol mang theo 4 và 2.

(d) Ở đây $\ce{Na+}$ và $\ce{Cl-}$ không gặp ai. Bạn có thể cho mỗi ion một viên gạch và một cuốn sổ. Cuốn sổ sẽ nói rằng toàn bộ đều tự do, và không gì khác thay đổi.
:::

::: answer exr:eqc-read-the-shares
(a) $\ce{H2PO4-}$, $\ce{HPO4^{2-}}$ và $\ce{PO4^{3-}}$. (b) Ở pH 7,21, từ hàng của $\ce{H2PO4-}$ và hàng của $\ce{HPO4^{2-}}$. (c) Gấp 1,6 lần.
:::

::: solution exr:eqc-read-the-shares
(a) Ở mỗi pH, hãy lấy đường cong cao nhất. Ở pH 13, đó là $\ce{PO4^{3-}}$, nhưng $\ce{HPO4^{2-}}$ vẫn còn gần một phần năm.

(b) Hai đường cong cắt nhau ở chỗ hai lượng bằng nhau. pH ở đó là hiệu của hai hằng số, $19{,}553 - 12{,}346 = 7{,}207$.

(c) $\lg(\text{tỉ số}) = 7{,}4 - 7{,}207 = 0{,}193$, nên tỉ số là 1,56. Trên hình, đó là khoảng 61 so với 39 phần trăm. Trong máu thật, tỉ số lớn hơn, gần 4, vì muối và hơi ấm của máu làm hằng số dời đi (@sec:eqc-salt).
:::

::: answer exr:eqc-minus-two
(a) 2 mmol $\ce{NaOH}$ hoặc 1 mmol $\ce{Ca(OH)2}$ trong một lít. (b) $\ce{OH-}$; $5 \times 10^{-12}$ mol/L $\ce{H+}$; pH 11,3. (c) Không, tổng ấy bằng không.
:::

::: solution exr:eqc-minus-two
(a) Mỗi $\ce{OH-}$ được đếm là $-1$. Vậy công thức pha nào có 2 mmol $\ce{OH-}$ và không có gì mang theo $\ce{H+}$ đều được.

(b) $[\ce{OH-}] = 2 \times 10^{-3}$, nên $[\ce{H+}] = 10^{-14}/(2 \times 10^{-3}) = 5 \times 10^{-12}$ mol/L và pH là 11,3. Lượng thì lớn hơn không, dù tổng thì nhỏ hơn không.

(c) Muối mang theo $\ce{CO3^{2-}}$, vốn là một viên gạch và không có $\ce{H+}$ nào. Vì vậy tổng của $\ce{H+}$ đúng bằng không. Nước trở nên có tính base vì một phần $\ce{CO3^{2-}}$ lấy $\ce{H+}$ của nước: $\ce{HCO3-}$ được đếm $+1$, còn $\ce{OH-}$ ở lại được đếm $-1$. Cộng lại vẫn là không. Tổng nói về công thức pha. pH nói về những gì công thức ấy đã trở thành.
:::

## Thêm một ý nữa

::: answer exr:eqc-weak-acid-by-stones
(a) $h - 10^{-14}/h + K h a = C$ và $a + K h a = C$. (b) $h - 10^{-14}/h - a = 0$: các điện tích cộng lại bằng không. (c) Nếu $h$ lớn hơn $10^{-7}$ nhiều.
:::

::: solution exr:eqc-weak-acid-by-stones
(a) Bảng có bốn hàng: $\ce{H+}$ (1, 0), $\ce{A-}$ (0, 1), $\ce{OH-}$ ($-1$, 0) và $\ce{HA}$ (1, 1). Lượng của $\ce{HA}$ là $K h a$. Hãy đi dọc từng cột.

(b) $\ce{HA}$ mất đi, $C$ cũng mất. Còn lại $[\ce{H+}] - [\ce{OH-}] - [\ce{A-}] = 0$. Đó là điện tích của toàn bộ nước. Ta đã không đưa nó vào. Nó tự hiện ra, như @eq:eqc-charge nói.

(c) Ở pH 5, $\ce{OH-}$ ít hơn $\ce{H+}$ một vạn lần, nên bạn được phép quên nó. Khi ấy $a = h$, và cuốn sổ thứ hai là $h + K h^2 = C$. Với $h = 10^x$, đó là phương trình của ví dụ.
:::

::: answer exr:eqc-one-step-benzoic
(a) Phần còn lệch $+0{,}00685$, độ dốc 0,0753, bước $-0{,}0910$, $x$ mới là $-3{,}091$. (b) Bước $-0{,}0248$, $x$ mới là $-3{,}116$. (c) Còn cách 0,0015. Bước thứ ba đưa nó đến 3,117.
:::

::: solution exr:eqc-one-step-benzoic
(a) $\ce{H+}$ là 0,00100, và $\ce{HA}$ là $10^{4{,}20 - 6} = 0{,}01585$. Tổng là 0,01685 và phần còn lệch là $+0{,}00685$. Độ dốc là $2{,}303 \times (0{,}00100 + 2 \times 0{,}01585) = 0{,}0753$, và bước là $-0{,}00685/0{,}0753 = -0{,}0910$.

(b) Từ $x = -3{,}091$: $\ce{H+}$ là 0,000811, $\ce{HA}$ là 0,01042 và tổng là 0,01124. Phần còn lệch là 0,00124 và độ dốc là 0,0499. Bước là $-0{,}0248$.

(c) Số đoán đầu cách đáp án 0,117, số thứ hai cách 0,026 và số thứ ba cách 0,0015. Khi đã ở gần đáp án, khoảng cách mới vào cỡ bình phương của khoảng cách trước đó, nhân với một số gần bằng hai. Vì vậy sau bước thứ ba chỉ còn lệch vài phần triệu. Ở đó chương trình tìm được $-3{,}117239$, còn điểm cuối là $-3{,}117244$.
:::

::: answer exr:eqc-forgotten-sulfate
(a) 0,756 mmol/L là tự do, và tích thì khớp. (b) 19 phần trăm. (c) Không. Một phép thử tìm sulfate thì cho biết, hoặc khối lượng của tất cả những gì còn lại khi nước bay hơi hết.
:::

::: solution exr:eqc-forgotten-sulfate
(a) $1{,}0 - 0{,}244 = 0{,}756$ mmol/L. Lượng của cặp là $10^{2{,}30} \times 0{,}001617 \times 0{,}000756 = 2{,}44 \times 10^{-4}$ mol/L.

(b) $0{,}080 + 0{,}020 + 0{,}039 + 0{,}244 = 0{,}383$ trong 2,0 mmol/L, tức là 19 phần trăm. Lúc trước là 7,8 phần trăm.

(c) Không bài nào. Lần tính đầu trung hoà về điện, mọi viên gạch cộng lại đều khớp, và pH gần như không khác, 7,601 và 7,609. Chương trình đã làm đúng điều được bảo. Đây là @mis:eqc-not-listed. Chỉ có nhìn vào chính thứ nước ấy mới giúp được. Hãy để ý cả pH: nó hầu như không đổi. Với pH thì sulfate không quan trọng, còn với calcium thì có.
:::

::: answer exr:eqc-gas-in-the-water
(a) Ở pH 6,35. (b) 18 phần trăm. (c) Khoảng 0,6 mmol/L. (d) Cao hơn.
:::

::: solution exr:eqc-gas-in-the-water
(a) Hằng số giữa hai dạng là $16{,}681 - 10{,}329 = 6{,}352$. Ở pH này, chúng bằng nhau.

(b) $\lg(\ce{CO2}/\ce{HCO3-}) = 6{,}352 - 7{,}0 = -0{,}648$, nên tỉ số là 0,225 và phần của $\ce{CO2}$ là $0{,}225/1{,}225 = 0{,}18$.

(c) Lúc đầu có 0,218 mmol/L $\ce{CO2}$ và 3,862 $\ce{HCO3-}$, cộng lại là 4,08. Ở pH 7,0, $\ce{CO2}$ chiếm 18 phần trăm của khoảng 4,1, tức là 0,75. Trong đó acid đã tạo ra $0{,}75 - 0{,}22 = 0{,}53$. Các phosphate và các cặp có calcium cũng nhận một ít. Chương trình nói 0,59 mmol/L.

(d) $\ce{CO2}$ là acid của cặp này. Nếu nó bay đi, tỉ số của $\ce{HCO3-}$ so với $\ce{CO2}$ tăng, và pH cao hơn. Một cốc nước giếng để hở lâu sẽ có tính base hơn.
:::

::: answer exr:eqc-change-the-stones
(a) $\ce{H+} = \ce{CO2} - \ce{HCO3-}$, $\ce{OH-} = \ce{HCO3-} - \ce{CO2}$, $\ce{CO3^{2-}} = 2\,\ce{HCO3-} - \ce{CO2}$. (b) $-6{,}352$; $-7{,}648$ và $-3{,}977$. (c) Xem lời giải. (d) Có, $2{,}5 \times 10^{-8}$ mol/L.
:::

::: solution exr:eqc-change-the-stones
(a) Từ $\ce{H+ + HCO3- <=> CO2 + H2O}$, bạn thấy $\ce{H+}$ là một $\ce{CO2}$ bớt đi một $\ce{HCO3-}$. Điện tích là $0 - (-1) = +1$. $\ce{OH-}$ thì y như vậy nhưng đổi dấu. Còn $\ce{CO3^{2-}}$ là một $\ce{HCO3-}$ bớt đi một $\ce{H+}$, tức là $\ce{HCO3-} - (\ce{CO2} - \ce{HCO3-})$. Điện tích của nó là $2 \times (-1) - 0 = -2$.

(b) $\ce{H+}$: $-(16{,}681 - 10{,}329) = -6{,}352$. $\ce{OH-}$: $-14{,}000 + 6{,}352 = -7{,}648$. $\ce{CO3^{2-}}$: $6{,}352 - 10{,}329 = -3{,}977$.

(c) Trong một cái giếng, hai dạng này có lượng lớn. Lấy chúng làm viên gạch thì dễ có số đoán đầu tiên, và bạn thấy ngay cái gì giữ pH. Một bảng cho mọi người thì cần những viên gạch không thiên về một thứ nước nào. $\ce{H+}$ và các ion không có $\ce{H+}$ là cách chọn thường dùng.

(d) $\lg c = -6{,}352 + \lg(2{,}176 \times 10^{-4}) - \lg(3{,}862 \times 10^{-3}) = -6{,}352 - 3{,}662 + 2{,}413 = -7{,}601$. Vẫn là thứ nước ấy.
:::

::: answer exr:eqc-which-test-sees-it
(a) 1: điện tích của hàng. 2: chỉ có bảng thứ hai. 3: tổng của mọi điện tích. 4: chỉ có bảng thứ hai, hoặc một phép đo. 5: con mắt của nhà hoá học. (b) 0,063 nhân với khoảng ba phần tư. (c) Cặp này lấy $\ce{CO3^{2-}}$ và bỏ lại $\ce{H+}$ của nó.
:::

::: solution exr:eqc-which-test-sees-it
(a) Lần 1 còn không chạy được, vì hàng ấy không khớp với các viên gạch của nó. Lần 3 không trung hoà về điện: trong những gì đã cho vào thiếu 0,18 mmol/L điện tích cộng. Ở lần 5, toàn bộ calcium nằm trong một cặp yếu, và nước giếng thành ra chua. Ai hiểu về nước sẽ dừng lại ở đó. Lần 2 và lần 4 nhìn từ phía nào cũng ổn. Muốn thấy lỗi thì cần một bảng thứ hai, hoặc một cái chai mà pH đã được đo.

(b) Hằng số của $\ce{HCO3-}$ tăng $10{,}392 - 10{,}329 = 0{,}063$. Nhân đôi nó (0,30) làm pH giảm 0,23, tức là ba phần tư. Vậy phải thấy khoảng $0{,}063 \times 0{,}75 = 0{,}047$. Chương trình nói $7{,}601 - 7{,}557 = 0{,}044$. Một khoảng dời nhỏ như thế lúc đầu không làm phiền ai, và vì vậy một lỗi chép như thế có thể sống trong một bảng suốt nhiều năm.

(c) Với hằng số sai, mỗi $\ce{Ca^{2+}}$ lấy một $\ce{CO3^{2-}}$. Trong nước hầu như không có sẵn, nên nó đến từ $\ce{HCO3-}$, và $\ce{HCO3-}$ phải thả $\ce{H+}$ của mình ra. Một $\ce{HCO3-}$ khác nhận $\ce{H+}$ này và thành $\ce{CO2}$. Cuối cùng có 2,09 mmol/L $\ce{CO2}$ và chỉ 0,108 $\ce{HCO3-}$. pH là $6{,}352 + \lg(0{,}108/2{,}09) = 5{,}06$.
:::

## Xa hơn một bước

::: hint exr:eqc-mineral-water
Chia mỗi khối lượng cho khối lượng một mol, rồi nhân với độ lớn của điện tích.
:::

::: answer exr:eqc-mineral-water
(a) Cộng 6,98, trừ 6,51 mmol/L. (b) 3,5 phần trăm, nhiều hơn mức mà cách làm cẩn thận để lại. (c) 29 mg/L. (d) Không.
:::

::: solution exr:eqc-mineral-water
(a) Cộng: calcium $2 \times 100/40{,}08 = 4{,}99$, magnesium $2 \times 12/24{,}31 = 0{,}99$, sodium $23/22{,}99 = 1{,}00$, tất cả là 6,98. Trừ: hydrogencarbonate $305/61{,}02 = 5{,}00$, sulfate $2 \times 48/96{,}06 = 1{,}00$, chloride $18/35{,}45 = 0{,}51$, tất cả là 6,51.

(b) $(6{,}978 - 6{,}506)/(6{,}978 + 6{,}506) = 0{,}035$, tức là 3,5 phần trăm. Sáu con số cộng lại là 506 mg/L, nên 1 hoặc 2 phần trăm là mức thường gặp, và ở đây nhiều hơn thế. Việc làm tròn trên nhãn không giải thích được. Nửa miligam ở mỗi con số làm hai tổng dời đi nhiều nhất là 0,12 mmol/L, còn chỗ hở là 0,47. Vậy có lí do để hỏi.

(c) Chỗ hở là 0,472 mmol/L, và $0{,}472 \times 62{,}00 = 29$ mg/L.

(d) Không. Chỗ hở chỉ nói rằng thiếu một ít điện tích trừ, hoặc thừa một ít điện tích cộng. Nếu calcium là 90 chứ không phải 100 mg/L thì chỗ hở cũng khép lại. Cuốn sổ là manh mối, không phải thủ phạm. Đo nitrate thì sẽ rõ.
:::

::: hint exr:eqc-lemon-with-soda
Hãy cộng dồn các hằng số từ $\ce{H+}$ cuối cùng đến $\ce{H+}$ đầu tiên, như trong @ex:eqc-two-steps. Với hai sodium cho mỗi phân tử acid, gần như tất cả là $\mathrm{HCit^{2-}}$. Với một ion đứng ở giữa như thế, @ex:eqc-phosphate đã dùng quy tắc nào?
:::

::: answer exr:eqc-lemon-with-soda
(a) $\lg K$: 5,68; 10,06 và 13,02. (b) $\ce{H+}$ 0,75 và $\mathrm{Cit^{3-}}$ 0,25 mol/L; sau đó $\ce{H+}$ 0,50. (c) $(4{,}38 + 5{,}68)/2 = 5{,}03$. (d) $\mathrm{H_3Cit}$, $\mathrm{H_2Cit^-}$, $\mathrm{HCit^{2-}}$, $\mathrm{Cit^{3-}}$. (e) $\ce{H+}$ cuối cùng đã dùng hết.
:::

:::: solution exr:eqc-lemon-with-soda
(a) Các hàng lần lượt có một, hai và ba $\ce{H+}$, và mỗi hàng có một $\mathrm{Cit^{3-}}$. Các hằng số là 5,68, rồi $5{,}68 + 4{,}38 = 10{,}06$, rồi $10{,}06 + 2{,}96 = 13{,}02$.

(b) Mỗi $\mathrm{H_3Cit}$ mang theo ba $\ce{H+}$: $3 \times 0{,}25 = 0{,}75$. Mỗi sodium đến cùng một $\ce{HCO3-}$, và $\ce{HCO3-}$ này đã mang một $\ce{H+}$ đi mất, nên $0{,}75 - 0{,}25 = 0{,}50$.

(c) Với hai sodium, $\mathrm{HCit^{2-}}$ đứng ở giữa. Nó có thể cho một $\ce{H+}$ hoặc nhận một $\ce{H+}$, và pH ở gần điểm giữa của hai hằng số hai bên nó.

(d) Hình dưới có đủ các phần.

::: figure fig:eqc-answer-lemon {fig=f5-09-answer-lemon width=0.95}
Bốn dạng của citric acid trong bốn cốc. Những dạng đứng cạnh nhau thì luôn có mặt cùng nhau. Các giá trị được tính ra.
:::

(e) Ở 2,5 sodium, một nửa số $\ce{H+}$ cuối cùng vẫn còn. $\mathrm{HCit^{2-}}$ và $\mathrm{Cit^{3-}}$ bằng nhau, và chúng giữ pH ở 5,7. Ở 3,0 thì không còn $\ce{H+}$ nào để cho. Một ít $\mathrm{Cit^{3-}}$ lấy $\ce{H+}$ của nước, và pH thành 9,5. Đó cũng là cú rơi ở cuối @fig:eqc-drip, chỉ khác là lộn ngược lại.
::::

::: hint exr:eqc-why-one-power
Trước hết hãy tìm độ dốc của $10^x$. Với câu (b), hãy cho $T/c$ đi đến giá trị nhỏ nhất của nó.
:::

::: answer exr:eqc-why-one-power
(b) $-0{,}434$. (c) Bước dài 4342, mà đúng ra phải là 4. (d) Khi đi xuống, tiếp tuyến luôn cẩn thận. Khi đi lên, nó liều lĩnh. Xem lời giải.
:::

::: solution exr:eqc-why-one-power
(a) Độ dốc của $10^x$ là $2{,}303\,c$. Bước là $d = -(c - T)/(2{,}303\,c) = 0{,}434\,(T/c - 1)$.

(b) $T/c$ lớn hơn không, nên $d$ lớn hơn $-0{,}434$. Dù bạn đang ở quá cao đến đâu, tiếp tuyến chỉ đưa bạn xuống chưa đến nửa luỹ thừa của mười.

(c) $T/c = 10\,000$, nên $d = 0{,}434 \times 9999 = 4340$. Chỉ cần bốn luỹ thừa của mười.

(d) Phía dưới đáp án, đường cong nằm gần ngang, và tiếp tuyến của một đường cong nằm ngang thì đi rất xa. Vì vậy giới hạn có tác dụng ở chiều đi lên. Có giới hạn thì mỗi bước bạn leo một luỹ thừa của mười, và từ $10^{-7}$ đến $10^{-3}$ là bốn bước. Còn nếu một bước vọt quá cao, thì mỗi lần bạn xuống được 0,4, chậm nhưng an toàn. Vì thế giới hạn năm luỹ thừa của mười cần nhiều bước hơn giới hạn một: nó nhảy quá cao rồi phải đi bộ xuống.
:::

::: hint exr:eqc-how-sure-is-the-ph
Dời logarit đi 0,05 nghĩa là nhân với $10^{0{,}05}$. Hai sai số độc lập cộng với nhau như hai cạnh của một góc vuông.
:::

::: answer exr:eqc-how-sure-is-the-ph
(a) 12 phần trăm. (b) 0,07. (c) Có. Hằng số của $\ce{CaCO3}$. (d) 7,6. Xem lời giải.
:::

::: solution exr:eqc-how-sure-is-the-ph
(a) $10^{0{,}05} = 1{,}12$ và $10^{-0{,}05} = 0{,}89$. Vậy nhiều hơn 12 phần trăm hoặc ít hơn 11 phần trăm.

(b) $\sqrt{0{,}05^2 + 0{,}05^2} = 0{,}07$.

(c) $\sqrt{0{,}008^2 + 0{,}013^2} = 0{,}015$. Vừa khớp, và các hằng số khác hầu như không góp thêm gì. Hai hằng số của carbonic acid giữ pH, nhưng người ta biết chúng đến 0,01. Cặp $\ce{CaCO3}$ chỉ giữ một phần nhỏ calcium, nhưng hằng số của nó chỉ biết đến 0,14. Đo lại hằng số này cho tốt hơn thì có lợi cho pH nhất.

(d) Độ phân tán là 0,015, và muối làm pH dời đi 0,017. Vì vậy chữ số thập phân thứ ba chẳng có giá trị gì. Nếu đã hiệu chỉnh theo muối, bạn có thể in 7,58 và nói rằng nó chắc đến khoảng 0,02 nếu công thức pha đúng. Nếu chưa, 7,6 là con số trung thực. Trong một cái giếng thật, công thức pha kém chắc chắn hơn các hằng số.
:::

::: hint exr:eqc-a-solid-that-can-form
Hãy đếm lại như ở @sec:eqc-count: thêm một ẩn số thì cần thêm một phương trình. Với câu (d), hãy viết phản ứng có $\ce{HCO3-}$ ở bên trái.
:::

::: answer exr:eqc-a-solid-that-can-form
(a) Vượt 0,605, tức là gấp 4 lần. Đá vôi có thể tạo thành, và chương trình của ta không nói gì. (b) $\lg[\ce{Ca^{2+}}] + \lg[\ce{CO3^{2-}}] = -8{,}48$; $s$ có mặt trong cả hai cuốn sổ với hệ số 1. (c) $s$ có thể bằng không. (d) Giảm.
:::

::: solution exr:eqc-a-solid-that-can-form
(a) $-2{,}734 - 5{,}141 = -7{,}875$, và $-7{,}875 + 8{,}48 = 0{,}605$. Tích ấy lớn gấp $10^{0{,}605} = 4{,}0$ lần giới hạn. Một lớp trắng có thể bám lên thành chai. Không nhất thiết phải ngay lập tức, vì chất rắn cần một chỗ để bắt đầu. Danh sách của ta không có chất rắn nào, nên chương trình không nói được lời nào về chuyện này.

(b) Phương trình mới chính là giới hạn ấy. Chất rắn lấy một $\ce{Ca^{2+}}$ và một $\ce{CO3^{2-}}$:
$$ [\ce{Ca^{2+}}] + [\ce{CaHCO3+}] + [\ce{CaCO3}] + [\ce{CaHPO4}] + s = \qty{2.0}{}, $$
$$ [\ce{CO3^{2-}}] + [\ce{HCO3-}] + [\ce{CO2}] + [\ce{CaHCO3+}] + [\ce{CaCO3}] + s = \qty{4.2}{}, $$
tính bằng mmol/L. Sáu ẩn số, sáu phương trình. Ở đây $\ce{CaCO3}$ trong ngoặc vuông là cặp đang tan, còn $s$ là chất rắn.

(c) Nếu nước ở dưới giới hạn thì không có chất rắn, và $s = 0$. Không có logarit của số không, nên cuộc đi sẽ cứ xuống mãi, xuống mãi. Vì vậy một chương trình cho chất rắn hỏi trước: nước có vượt giới hạn không? Nếu có, nó đưa $s$ vào như một lượng thường, và lấy chất rắn ra lại khi $s$ tính được nhỏ hơn không.

(d) $\ce{Ca^{2+} + 2 HCO3- <=> CaCO3 + CO2 + H2O}$. Chất rắn lấy $\ce{CO3^{2-}}$ từ $\ce{HCO3-}$, và $\ce{H+}$ bị bỏ lại tạo ra $\ce{CO2}$. $\ce{CO2}$ nhiều lên và $\ce{HCO3-}$ ít đi nghĩa là pH thấp hơn. Chúng tôi đã giải cho một chai kín: mỗi lít có 0,35 mmol chất rắn tạo thành, và pH giảm từ 7,60 xuống 7,15.
:::
