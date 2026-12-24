---
title: Từ bình kín sang bình hở
source: content/P3-chemical-thermodynamics/03-the-heat-tables/02-from-closed-to-open.md
source_hash: f8c2cff0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một gam naphthalene cháy, rồi thêm một gam nữa. Lần đầu nó ở trong một bình thép không nở ra được. Lần sau nó ở dưới một chiếc nắp trượt tự do, với sức nặng của không khí đè lên. Điểm đầu và điểm cuối có cùng nhiệt độ. Hai lần có cho cùng một lượng nhiệt không?

## Chiếc nắp biết nhường {#sec:tab-two-vessels}

@fig:tab-closed-free vẽ cả hai lần. Naphthalene là $\ce{C10H8}$, và nó cháy theo phương trình $\ce{C10H8(s) + 12O2(g) -> 10CO2(g) + 4H2O(l)}$. Mười hai mol khí đi vào, mười mol đi ra. Trong bình thép, điều này chỉ làm áp suất thay đổi. Dưới chiếc nắp tự do, lúc cuối khí cần ít chỗ hơn, nên nắp hạ xuống. Không khí bên ngoài đẩy nắp xuống, và cú đẩy ấy là công thực hiện lên khối khí.

::: figure fig:tab-closed-free {fig=p3-03-closed-and-free width=1}
Cùng một phản ứng cháy, trong bình thép và dưới chiếc nắp tự do, cả hai đều đã trở về 25 °C. Trong bình thép không có gì chuyển động, nên toàn bộ năng lượng ra đi dưới dạng nhiệt. Ở bên kia nắp hạ xuống, và công của không khí cũng trở ra dưới dạng nhiệt.
:::

Bạn đã biết cuốn sổ từ chương trước: $\Delta U = q + w$. Trong bình thép không có công, nên nhiệt ở thể tích không đổi chính là $\Delta U$. Dưới chiếc nắp, công của không khí đi vào hệ. Điểm cuối vẫn như thế, nên phần năng lượng thêm này cũng phải trở ra dưới dạng nhiệt. Bình hở toả *nhiều* nhiệt hơn một chút, và nhiệt của nó ta gọi là $\Delta H$ (@def:hea-enthalpy).

Một chút là bao nhiêu? Hãy đếm khí.

## Đếm khí {#sec:tab-count-gas}

::: derivation der:tab-u-to-h (Từ bình kín sang bình hở) {lean="none: hiệu của hai tổng cùng với định luật khí lí tưởng; mô hình thuộc về vật lí"}
Enthalpy là $H = U + pV$. Với một phản ứng có điểm đầu và điểm cuối ở cùng nhiệt độ,
$$ \Delta H = \Delta U + \Delta(pV). $$
$pV$ là bao nhiêu? Với khí lí tưởng, đó là $nRT$. Với chất rắn hay chất lỏng, nó nhỏ đến mức ta bỏ qua, và mục nhỏ tiếp theo sẽ xem sai số ấy. Vậy chỉ tính các chất khí. $T$ trước và sau như nhau, nên
$$ \Delta(pV) = n_\text{sau}RT - n_\text{trước}RT = RT\,\Delta n_\mathrm{gas}. $$
Gộp lại:
$$ \Delta H = \Delta U + RT\,\Delta n_\mathrm{gas}. $$ {#eq:tab-u-to-h}

*Nhưng khoan đã.* Trong bình thép áp suất thay đổi, còn cái bảng dành cho 1 bar. Điều đó có quan trọng không? Với khí lí tưởng thì không. $U$ và $H$ của khí lí tưởng phụ thuộc vào nhiệt độ chứ không phụ thuộc vào áp suất. Với khí thật ở 30 atm thì có một chút, và đó là bước 4 của @fig:tab-steps.

*Ba lần kiểm tra.* Lượng khí không đổi thì $\Delta H = \Delta U$. Sau phản ứng có nhiều khí hơn thì $\Delta H$ lớn hơn $\Delta U$, vì hệ phải đẩy không khí ra. Và đơn vị của $RT$ là J/mol, nên mọi thứ khớp nhau.
:::

Ở 25 °C, $RT$ là 2,479 kJ/mol. Hãy nhớ con số này: *hai kilôjun rưỡi cho mỗi mol khí*. Một lượng nhiệt cháy thì lên đến hàng trăm hay hàng nghìn. @fig:tab-count có năm phản ứng, và hàng nào bạn cũng đếm được trên đầu ngón tay.

::: figure fig:tab-count {fig=p3-03-count-the-gas width=1}
Năm phản ứng và số khí của chúng. Chỉ tính các chất có ghi (g). Cột cuối là $RT\,\Delta n_\mathrm{gas}$ ở 25 °C.
:::

Phản ứng tạo ammonia mất một nửa số khí mà nhiệt lại nhỏ, nên ở đây bước này đáng giá năm phần trăm. Với methane là nửa phần trăm. Với carbon thì không có gì cả. Ở @fig:tab-bars, bạn thấy hai lượng nhiệt khác nhau ít đến mức nào, và vì sao một nhà hoá học chỉ cần đúng đến một phần trăm hay quên nói mình đang dùng lượng nào. Cái bảng thì không được quên.

::: figure fig:tab-bars {fig=p3-03-u-and-h-bars width=1}
$\Delta U$ và $\Delta H$ của năm phản ứng. Ở thang này, hai thanh của mỗi cặp gần như bằng nhau, phải có thước mới phân biệt được. Tính theo @eq:tab-u-to-h từ các enthalpy trong [@wagman1968; @cox1989].
:::

## Có bỏ sót chất rắn không? {#sec:tab-solids}

Ta đã bỏ $pV$ của chất rắn và chất lỏng. Làm thế có trung thực không? Hãy tính thử một chất. Một mol nước chiếm 18 mL. Ở 1 bar, $pV$ của nó là $\qty{1.0e5}{Pa} \times \qty{1.8e-5}{m^3} = \qty{1.8}{J}$. Một mol khí thì có 2479 J. @fig:tab-condensed còn có thêm một viên đá. Sai số là một phần nghìn của một hiệu chỉnh vốn đã nhỏ.

::: figure fig:tab-condensed {fig=p3-03-condensed-hardly-matters width=0.95}
$pV$ của một mol ở 1 bar và 25 °C. Chất khí có nhiều gấp hàng trăm lần nước hay viên đá. Thể tích lấy từ [@robie1995].
:::

Vậy ở những áp suất gần với áp suất không khí, bạn cứ bỏ chúng đi. Dưới đáy biển, hoặc trong nhà máy ở Chương 13, thì phải xem lại.

## Benzoic acid vào bảng {#sec:tab-benzoic}

Bây giờ bạn có đủ năm bước. Hãy lấy con số tốt nhất và đi hết cầu thang.

::: example ex:tab-benzoic-acid (Từ một gam đến một dòng trong bảng)
*Bên trong ranh giới:* mẫu, oxygen và tất cả những gì chúng biến thành. *Đi qua ranh giới:* chỉ có nhiệt, vì khối thép không chuyển động.

Jessup đốt benzoic acid vào năm 1942. Con số của ông đã xong các bước từ 1 đến 3: trong bình, một gam cho 26,433 kJ, tính bằng jun ngày nay [@jessup1942]. Khối lượng mol là 122,12 g/mol.

- *Cho một mol.* $\qty{26.433}{kJ/g} \times \qty{122.12}{g/mol} = \qty{3228.0}{kJ/mol}$. Nhiệt đi ra, nên trong bình $\Delta U = \qty{-3228.0}{kJ/mol}$.
- *Bước 4, trạng thái chuẩn.* Các khí bị nén, một ít carbon dioxide đã tan, và ngay từ đầu đã có sẵn chút nước. Jessup đã tính ra những điều ấy làm gì: chúng làm nhiệt lớn thêm 2,4 kJ/mol. Trừ phần này đi, ta có $\Delta U^\circ = \qty{-3225.6}{kJ/mol}$.
- *Bước 5, bình hở.* Phản ứng $\ce{C7H6O2(s) + 7.5 O2(g) -> 7CO2(g) + 3H2O(l)}$ có $\Delta n_\mathrm{gas} = 7 - 7{,}5 = -0{,}5$. Vậy nhiệt cháy chuẩn trong bình hở là
$$ -\qty{3225.6}{} - \qty{0.5}{} \times \qty{2.479}{} = \qty{-3226.8}{kJ/mol}. $$
- *Vào bảng.* Carbon dioxide và nước đã có trong bảng. Theo @eq:hea-formation, enthalpy tạo thành của acid này là
$$ 7 \times (\qty{-393.51}{}) + 3 \times (\qty{-285.83}{}) + \qty{3226.8}{} = \qty{-385.3}{kJ/mol}. $$

Ai quên bước 4 thì được −382,9, lệch 2,4 kJ/mol. Vì thế trong sách bạn có thể gặp hai giá trị khác nhau cho acid này.
:::

Trong @exr:hea-new-row của P2, cũng bài báo ấy lại cho −385,1. Sao không phải là −385,3? Ở đó số mol không được tính từ khối lượng cân được của acid. Jessup thu carbon dioxide lại rồi cân nó, và cách này cho nhiệt lớn hơn một chút. Hai cách lệch nhau 0,15 kJ/mol, còn sai số của chính ông là 0,32. Vậy theo những gì ta biết được, cả hai con số đều đúng.

::: check chk:tab-rt
1. @fig:tab-check-sign có hai phản ứng trong hộp với chiếc nắp tự do. Ở phản ứng nào nắp nâng lên? Ở đó cái nào lớn hơn, $\Delta H$ hay $\Delta U$?
2. Hydrogen cháy thành nước lỏng, $\ce{H2(g) + 1/2 O2(g) -> H2O(l)}$, với $\Delta H^\circ = -285{,}83$ kJ/mol. Một bình thép sẽ đo được bao nhiêu cho một mol?
3. Cũng phản ứng ấy, nhưng nước ở lại thể hơi. Bây giờ $\Delta n_\mathrm{gas}$ là bao nhiêu?
4. Một người bạn tính $\Delta n = 7 + 3 - 7{,}5 = 2{,}5$ cho benzoic acid. Sai ở đâu?
:::

::: figure fig:tab-check-sign {fig=p3-03-check-sign-of-rt width=1}
Cho @chk:tab-rt. Hai phản ứng, mỗi phản ứng vẽ trước và sau, ở cùng nhiệt độ và cùng áp suất.
:::

Một dòng của bảng đã xong. Nó tốn cả một bài báo hơn hai mươi trang. Nhưng hãy xem ta đã dùng gì ở bước cuối: dòng của carbon dioxide và dòng của nước. *Chúng* thì từ đâu ra? Và nếu một trong hai dòng ấy sai, dòng mới của ta sẽ ra sao?
