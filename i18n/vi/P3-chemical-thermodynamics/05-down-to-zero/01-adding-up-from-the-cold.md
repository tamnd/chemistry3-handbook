---
title: Cộng dần từ chỗ lạnh
source: content/P3-chemical-thermodynamics/05-down-to-zero/01-adding-up-from-the-cold.md
source_hash: 80a17cf5
translator: agent:vi-2026-12
reviewed_by: ""
---

Khối bột treo trong chân không, ở 88,5 K. Bạn bật bộ đốt nóng một lát. Rồi bạn chờ cho nhiệt kế đứng yên trở lại. Bạn vừa biết thêm được gì?

## Một đợt nhiệt nhỏ {#sec:low-one-push}

@fig:low-pulse có các số đo. Bộ đốt nóng đưa vào 117,1 J, và mẫu đi từ 88,50 K lên 91,50 K. Mẫu nặng 79,24 g, tức là 0,6489 mol. Vậy một mol nhận
$$ \frac{\qty{117.1}{J}}{\qty{0.6489}{mol}} = \qty{180.5}{J/mol} $$
cho 3,00 K, và nhiệt dung của nó là $180{,}5/3{,}00 = 60{,}2$ J/(mol K).

::: figure fig:low-pulse {fig=p3-05-one-heat-pulse width=1}
Một đợt nhiệt. Trước và sau nó, nhiệt kế đứng yên. Các điểm là số mô phỏng cho mẫu của năm 1951, không tính cái bình kim loại bao quanh.
:::

Cái bình thật làm bằng đồng, và nó cũng nhận nhiệt. Ba nhà khoa học đo cả cái bình rỗng rồi trừ phần của nó đi. Đó là mẹo của Chương 3: trước hết tìm xem dụng cụ tốn bao nhiêu, rồi mới hỏi đến chất.

Bây giờ đến entropy. Nhiệt đi vào ở khoảng 90 K, giữa bước ấy. Quy tắc thì bạn đã biết từ tập P2, nhiệt chia cho nhiệt độ:
$$ \Delta S = \frac{q}{T} = \frac{\qty{180.5}{J/mol}}{\qty{90.0}{K}} = \qty{2.01}{J/(mol K)}. $$

Chỉ có thế. Một đợt nhiệt cho một mẩu entropy nhỏ. Phần việc còn lại là lòng kiên nhẫn. Đợt tiếp theo bắt đầu ở 91,5 K, và cứ thế lên đến 25 °C rồi cao hơn nữa.

Nhưng vì sao ta chia cho nhiệt độ ở giữa bước? Trong lúc nhiệt đi vào thì nhiệt độ thay đổi. Vậy đáng ra ta phải cắt đợt nhiệt thành những đợt nhỏ hơn, nhỏ hơn nữa, mỗi đợt ở nhiệt độ của riêng nó. Với một bước bé xíu $\mathrm{d}T$, nhiệt là $C_p\,\mathrm{d}T$, và

$$ \mathrm{d}S = \frac{C_p}{T}\,\mathrm{d}T, \qquad S(T_2) - S(T_1) = \int_{T_1}^{T_2} \frac{C_p}{T}\,\mathrm{d}T. $$ {#eq:low-area}

Với những bước nhỏ cỡ 3 K ở 90 K thì lấy điểm giữa là đủ tốt. Tổng chính xác chỉ khác ở chữ số thứ năm. Gần không kelvin thì điều này không còn đúng, và ở đó ta sẽ phải cẩn thận.

## Hai đường cong của một tinh thể {#sec:low-two-curves}

@fig:low-cp vẽ nhiệt dung của benzoic acid từ không đến 410 K. Nó tăng suốt cả quãng. Ở 395,52 K tinh thể nóng chảy, và ta sẽ trở lại chỗ ấy.

::: figure fig:low-cp {fig=p3-05-cp-of-benzoic-acid width=1}
Nhiệt dung của benzoic acid. Dưới 13 K không ai đo, nên đường cong ở đó là nét đứt. Số liệu từ [@furukawa1951].
:::

*Diện tích* dưới đường cong này cho bạn biết gì? Nó là $C_p$ nhân với một bước nhiệt độ, nên nó là nhiệt. Muốn có entropy, bạn cần một đường cong khác. Hãy chia mỗi giá trị cho nhiệt độ của chính nó rồi vẽ. Đó là @fig:low-cp-over-t, và trông nó khác hẳn.

::: figure fig:low-cp-over-t {fig=p3-05-cp-over-t width=0.95}
Cũng số liệu ấy, mỗi giá trị chia cho nhiệt độ của nó. Đường cong cao nhất ở 44 K. Một dải rộng 30 K được tô, và diện tích của nó là một entropy.
:::

Đỉnh ở 44 K. Sao một tinh thể lạnh lại hơn được một tinh thể ấm? Ở 44 K, một kelvin tốn 35 J, còn ở 298 K nó tốn 147 J, gấp bốn lần. Nhưng ở 44 K tinh thể lạnh hơn gần bảy lần. Vậy mỗi jun đáng giá gần gấp bảy, và cái lạnh thắng. Trong căn phòng yên tĩnh, bạn nghe được cả tiếng thì thầm.

Hãy nhìn cả đầu kia của đường cong. Ở bên trái, nó hạ xuống không. Nếu không như thế thì diện tích ở gần không kelvin sẽ rắc rối, vì ở đó bạn chia cho một số gần như bằng không. Ta cần hẳn một mục cho cái góc này.

## Đếm diện tích {#sec:low-count-area}

Ở @fig:low-area, bạn có thể bắt đầu từ không và kéo mép bên phải. Con số bên cạnh là diện tích đến lúc ấy.

::: figure fig:low-area {fig=p3-05-area-from-cold width=1 interactive=p3-area-from-cold}
Entropy tăng khi bạn làm tinh thể ấm lên. Phần tô đậm đi từ 0 K đến 100 K và có 62,42 J/(mol K). Trong hình động, bạn kéo mép bên phải của nó.
:::

Bạn cũng làm được việc này bằng bút chì. Chỉ mười dải là đủ để ngạc nhiên.

::: example ex:low-ten-strips (Mười dải so với bảng)
Cắt quãng từ 0 K đến 300 K thành mười dải 30 K. Lấy chiều cao ở giữa mỗi dải. Với dải thứ hai, điểm giữa là 45 K, và ở đó $C_p$ là 35,77 J/(mol K):
$$ \frac{\qty{35.77}{J/(mol K)}}{\qty{45}{K}} \times \qty{30}{K} = \qty{23.85}{J/(mol K)}. $$
Chín dải kia làm y như vậy. @fig:low-strips có đủ cả. Tổng của mười dải là 169,50 J/(mol K).

Bảng ghi 168,49 ở 300 K [@furukawa1951]. *Ta chỉ cao quá 0,6 phần trăm, với mười dải và một máy tính bỏ túi.*
:::

::: figure fig:low-strips {fig=p3-05-strips-and-table width=1}
Mười dải và đường cong thật. Dưới mỗi dải là diện tích của nó, rồi đến tổng cho tới đó, và hàng dưới cùng là giá trị của bảng ở mép phải của dải.
:::

Sai số từ đâu ra? Hãy nhìn hai dải đầu ở @fig:low-strips. Chúng cao quá, dải này 0,75 và dải kia 0,43, vì ở đó đường cong uốn mạnh. Sau đó các sai số đều nhỏ, và có những sai số mang dấu ngược lại. Vậy một phép đo tốt cần nhiều điểm ở chỗ lạnh, và được phép đi những bước lớn hơn ở chỗ ấm. Ba nhà khoa học biết điều đó. Dưới 50 K, bảng của họ cứ 2 K có một dòng, còn trên 50 K thì cứ 5 K.

Vậy cái bảng không phải là phép lạ. Nó là một tổng dài của những đợt nhiệt nhỏ, mỗi đợt có nhiệt và nhiệt độ của mình. Trong đó còn thiếu một con số. @eq:low-area cho hiệu của hai entropy. Vậy ở điểm xuất phát, ta phải viết gì cho $S$ ở 0 K? Và ai đã đo ở dưới 13 K? Hai câu hỏi này có cùng một địa chỉ.

::: check chk:low-which-area
1. @fig:low-check-area có ba đường cong của một tinh thể, và đường nào cũng có một vùng tô đậm từ 100 K đến 200 K. Diện tích nào là nhiệt, diện tích nào là entropy, và diện tích nào không phải cả hai?
2. Một tinh thể có $C_p = 24$ J/(mol K) từ 290 K đến 310 K. Hãy ước lượng xem trên quãng này entropy của nó tăng bao nhiêu.
3. Cũng tinh thể ấy có nhiệt dung 24 J/(mol K) cả ở quãng từ 90 K đến 110 K. Phần entropy tăng thêm ở đó bằng, gấp ba hay gấp chín lần?
4. Bạn lấy mẫu nhiều gấp đôi. $C_p$ của một mol, nhiệt của một đợt cho cùng bước ấy, và entropy của một mol thay đổi ra sao?
:::

::: figure fig:low-check-area {fig=p3-05-check-which-area width=1}
Cho @chk:low-which-area. Ba đường cong của một tinh thể, trục đứng là $C_p$, $C_p/T$ và $C_p/T^2$.
:::
