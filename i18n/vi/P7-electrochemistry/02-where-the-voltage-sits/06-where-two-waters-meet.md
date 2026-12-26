---
title: Nơi hai chỗ nước gặp nhau
source: content/P7-electrochemistry/02-where-the-voltage-sits/06-where-two-waters-meet.md
source_hash: 7c2e041b
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là một pin mà trong đó lẽ ra không có chuyện gì xảy ra. Hai sợi dây bạc, cả hai đều có lớp phủ silver chloride. Dây bên trái đứng trong hydrochloric acid 0,1 mol/L, dây bên phải đứng trong potassium chloride 0,1 mol/L. Hai dây giống nhau, hai lớp phủ giống nhau, và cả hai gặp cùng một lượng chloride. Theo @eq:sit-chloride, chúng có cùng thế điện cực. Hai chất lỏng chạm nhau ở một chỗ, và không ai khuấy.

Đồng hồ chỉ 26,8 mV. Số này đã được đo cẩn thận, và không phải tại dây bẩn [@mesmer1991]. Trước khi đọc tiếp, hãy dùng @eq:sit-with-junction. Những vôn này nằm ở đâu?

## Kẻ nhanh chạy trước {#sec:sit-two-waters}

Chúng nằm trong nước, ở chỗ hai chất lỏng chạm nhau.

Lúc đầu có một ranh giới rõ nét: acid ở bên trái, muối ở bên phải. Rồi các ion đi lang thang qua đó, như mọi khi. $\ce{H+}$ sang phải và $\ce{K+}$ sang trái. Nhưng $\ce{H+}$ nhanh gần gấp năm lần. Điện tích dương đến bên phải nhiều hơn số rời đi. Sau vài phần tỉ giây đầu tiên, bên phải hơi dương, và bây giờ điện tích ấy kéo ngược lại. Nó hãm những ion nhanh và thúc những ion chậm, cho đến khi điện tích đi chiều này bằng điện tích đi chiều kia. Một điện áp đứng ở đó, và nó còn đứng chừng nào hai chỗ nước còn khác nhau.

::: figure fig:sit-two-waters-meet {fig=p7-02-two-waters-meet width=1}
Hydrochloric acid đặc hơn và loãng hơn chạm nhau. Bên trái: khoảnh khắc đầu tiên. Ở giữa: $\ce{H+}$ chạy trước $\ce{Cl-}$. Bên phải: điện tích đã tách ra giữ $\ce{H+}$ lại và kéo $\ce{Cl-}$ theo, rồi cả hai đi tiếp cùng một nhịp. Hình vẽ có quá ít ion và quá nhiều điện tích tách ra so với thật.
:::

Điện áp ấy là **thế tiếp xúc lỏng**. Với một muối ở hai nồng độ, bạn tính được nó bằng những gì Chương 1 đã cho.

::: derivation der:sit-junction (Một muối, hai nồng độ) {lean="none: hai dòng cộng lại bằng 0, lấy tích phân một lần"}
*Câu hỏi.* Một muối gồm $\ce{C+}$ và $\ce{A-}$ có nồng độ $c_1$ ở bên trái và $c_2$ ở bên phải. Giữa chúng là một lớp mà trong đó $c$ thay đổi. Trong các dây không có dòng điện. $\varphi_2 - \varphi_1$ lớn bao nhiêu?

*Mỗi ion có hai lí do để đi*: độ dốc của nồng độ và điện trường $-\mathrm{d}\varphi/\mathrm{d}x$. Lượng ion đi qua một mét vuông trong mỗi giây là
$$ J_+ = -D_+\frac{\mathrm{d}c}{\mathrm{d}x} - u_+c\,\frac{\mathrm{d}\varphi}{\mathrm{d}x}, \qquad J_- = -D_-\frac{\mathrm{d}c}{\mathrm{d}x} + u_-c\,\frac{\mathrm{d}\varphi}{\mathrm{d}x}. $$
Ở mỗi chỗ hai ion có cùng $c$, vì phần điện tích tách ra nhỏ quá, không đáng kể.

*Không có dòng điện* nghĩa là $J_+ = J_-$. Đưa $D = uRT/F$ từ @der:mob-einstein vào rồi gom lại:
$$ -(u_+ - u_-)\frac{RT}{F}\frac{\mathrm{d}c}{\mathrm{d}x} = (u_+ + u_-)\,c\,\frac{\mathrm{d}\varphi}{\mathrm{d}x}. $$
Chia cho $(u_+ + u_-)\,c$. Hai phân số $u_+/(u_+ + u_-)$ và $u_-/(u_+ + u_-)$ chính là các số tải của @def:mob-transport-number:
$$ \frac{\mathrm{d}\varphi}{\mathrm{d}x} = (t_- - t_+)\frac{RT}{F}\,\frac{1}{c}\frac{\mathrm{d}c}{\mathrm{d}x}. $$

*Cộng dồn qua cả lớp*, từ bên 1 đến bên 2. Nếu $t_+$ như nhau ở mọi nồng độ thì nó ra ngoài phép cộng:
$$ \varphi_2 - \varphi_1 = (t_- - t_+)\frac{RT}{F}\ln\frac{c_2}{c_1}. $$ {#eq:sit-junction}

*Thử lại.* Với $t_+ = t_-$ nó bằng 0: hai người chạy ngang sức không làm ra điện áp. Với $c_1 = c_2$ nó cũng bằng 0.
:::

Bề dày của lớp đã biến mất. Đó là chỗ bất ngờ của công thức này. Ranh giới cứ rộng ra mãi, vậy mà điện áp không giảm chừng nào hai đầu còn giữ được nồng độ. Một con đường lên cao 40 m thì vẫn lên 40 m, dù nó dốc hay thoai thoải.

::: figure fig:sit-how-long-a-junction-lasts {fig=p7-02-how-long-a-junction-lasts width=1}
Ở trên: nồng độ acid quanh ranh giới sau một phút, một giờ và một ngày, khi không ai khuấy. Ở dưới: điện thế dọc theo cùng quãng ấy. Độ dốc thoải dần, còn chiều cao thì ở lại. Tính với $D = \qty{3.3e-9}{m^2/s}$ cho hydrochloric acid.
:::

::: example ex:sit-junctions (Bốn ranh giới tính bằng milivôn)
Lấy 25 °C và các viên gạch của @sec:mob-bricks, nên $t_+$ là 0,823 cho hydrochloric acid và 0,497 cho potassium chloride. Thế tiếp xúc lỏng giữa 0,1 mol/L (bên 1) và 0,01 mol/L (bên 2) lớn bao nhiêu? Và khi acid gặp muối thì sao?

*Hydrochloric acid.* $\varphi_2 - \varphi_1 = (0{,}177 - 0{,}823) \times 25{,}7 \times \ln 0{,}1 = \qty{+38}{mV}$. Bên loãng dương, vì $\ce{H+}$ đã chạy sang đó.

*Potassium chloride.* $(0{,}503 - 0{,}497) \times 25{,}7 \times \ln 0{,}1 = \qty{-0.4}{mV}$. Cũng ranh giới ấy, mà điện áp chỉ bằng một phần trăm.

*Acid với muối, cả hai 0,1 mol/L.* Công thức không dùng được, vì có hai muối. Cũng phép cân bằng dòng ấy, cho nồng độ bằng nhau và một ion chung, cho ra $\frac{RT}{F}\ln(\Lambda_1/\Lambda_2)$ (@exr:sit-common-ion làm việc này). Với các giá trị ở 0,1 mol/L thì đó là $25{,}7 \times \ln(391/129) = \qty{28.5}{mV}$. Đồng hồ đã chỉ 26,8.

*Acid 0,1 mol/L với dung dịch potassium chloride bão hoà.* Một công thức dài hơn, cũng lập luận như vậy và mang tên Henderson, cho 4,6 mV [@mesmer1991].

*Cách thứ hai cho trường hợp đầu.* Khi nghỉ, cho một mol điện tích đi qua thì không lấy được công nào. $t_+$ mol $\ce{H+}$ sang phải và $t_-$ mol $\ce{Cl-}$ sang trái. Các phần hoá học của chúng cộng lại là $(t_+ - t_-)RT\ln(c_2/c_1)$, các phần điện cộng lại là $F(\varphi_2 - \varphi_1)$. Tổng bằng 0, và đó lại là @eq:sit-junction.
:::

::: figure fig:sit-junction-sizes {fig=p7-02-junction-sizes width=1}
Thế tiếp xúc lỏng giữa hai dung dịch 0,1 mol/L, bên nào cũng có chloride. Cột: số đo của MacInnes và Yeh, với hai điện cực silver chloride. Vòng: công thức của Henderson cho. Các số lấy từ bảng trong [@mesmer1991], một báo cáo của Phòng thí nghiệm quốc gia Oak Ridge.
:::

Hãy nhìn các vòng và các cột trong @fig:sit-junction-sizes. Lí thuyết xếp đúng thứ tự và lệch một hai milivôn. Khó mà làm tốt hơn thế. Không đo trực tiếp được thế tiếp xúc lỏng, vì nó là một bậc giữa hai chỗ nước mà đồng hồ thì cần dây [@wikipedialiquidjunction2026]. Ở đây "đo" có nghĩa là: ta tin rằng hai dây silver chloride cảm nhận chloride như nhau, và tất cả phần còn lại ta gán cho chỗ hai chất lỏng gặp nhau.

## Vì sao trong cầu có potassium chloride {#sec:sit-bridge}

Tập P2 đặt một cây cầu giữa hai cái cốc và nói rằng nó cho ion đi qua (@sec:ele-the-bridge). Bây giờ bạn nói được trong cầu nên có ion *nào*.

Có hai lí do để chọn potassium chloride. Hai ion của nó nhanh gần bằng nhau. Và nó tan nhiều, nên bạn pha được thật đặc. Ở ranh giới giữa một dung dịch đặc và một dung dịch loãng, phần lớn ion đi qua là từ bên đặc. Nếu chúng chạy ngang sức nhau thì đám đông của chúng giữ nhịp, còn acid với $\ce{H+}$ nhanh nhẹn của nó chỉ là một tiếng nói trong đám ấy.

::: figure fig:sit-bridge-of-equal-runners {fig=p7-02-bridge-of-equal-runners width=1}
Hai cây cầu bên cạnh cùng một acid. Bên trái: potassium chloride loãng, và $\ce{H+}$ của acid quyết định. Bên phải: dung dịch bão hoà. Phần lớn thứ đi qua là $\ce{K+}$ và $\ce{Cl-}$, sánh vai nhau.
:::

::: figure fig:sit-stronger-bridge {fig=p7-02-stronger-bridge width=0.9}
Thế tiếp xúc lỏng giữa acid 0,1 mol/L và potassium chloride, theo nồng độ của chloride. Tính bằng công thức Henderson. Đường trên dùng các giá trị mới hơn cho các ion, đường dưới dùng các viên gạch của năm 1920.
:::

Hai đường của @fig:sit-stronger-bridge dạy ta một bài. Ở đầu đặc chúng cho 4,7 và 3,8 mV. Lí do là chỗ chênh giữa $\ce{K+}$ và $\ce{Cl-}$: gạch năm 1920 là 74,5 và 75,5, còn các bảng mới hơn có 73,5 và 76,4 [@wikipediamolarconductivity2026]. Mỗi viên gạch chỉ đổi khoảng một phần trăm. Chỗ chênh nhỏ giữa chúng, thứ mà cây cầu dựa vào, lại thành lớn gần gấp ba. Một con số là hiệu của hai số gần bằng nhau thì rất mong manh. Ở đầu loãng hai đường cho 26,8 mV, còn cái vòng trong @fig:sit-junction-sizes ở 28,5. Hai đường dùng gạch của dung dịch loãng vô cùng, còn cái vòng dùng độ dẫn điện ở 0,1 mol/L.

Vậy cây cầu không xoá thế tiếp xúc lỏng. Nó làm cho thế ấy nhỏ đi, từ vài chục milivôn còn vài milivôn, và làm cho nó gần như nhau ở những mẫu giống nhau. Khi bạn so hai mẫu với nhau thì nó mất đi. Còn sót 3 mV thì tệ đến đâu? Trên máy đo pH, 59 mV là một đơn vị, nên 3 mV là 0,05 đơn vị. Với một bình điện thì chẳng ai nhận ra.

Có pin nào hoàn toàn không có thế tiếp xúc lỏng không? Có: cả hai điện cực trong *cùng một* chất lỏng. Hydrogen và silver chloride trong cùng một acid là một cặp như thế. Vì vậy người ta đo mốc chính xác của silver chloride bằng cặp này [@bates1954]. Khi thấy một thế điện cực có năm chữ số, hãy tìm xem có phải một pin không có cầu không.

::: check chk:where-two-waters-meet
1. Muối ăn 0,1 mol/L gặp muối ăn 0,01 mol/L. Bên nào thành dương? Hãy trả lời mà không tính.
2. Bạn muốn đo ion bạc. Bạn chọn cây cầu nào trong các cầu này, và mỗi cầu còn lại có gì không ổn: potassium chloride, potassium nitrate, nitric acid?
3. Một đồng nghiệp đọc hai giá trị pH, 4,02 và 4,05, trong hai loại nước quả khác nhau, và bảo loại thứ hai ít chua hơn. Bạn trả lời sao?
4. Ranh giới giữa hai độ đặc của cùng một muối đã được một ngày. Có người cho chất lỏng mới chảy vào từ hai bên, và lớp ấy lại mỏng. Điện áp ra sao?
:::

Vôn có thể nằm ở ba chỗ: chỗ giáp ranh của hai kim loại, của kim loại và chất lỏng, và của hai chất lỏng. Bây giờ bạn đã có đủ cả. Đã đến lúc dựng một cái cột và đếm.
