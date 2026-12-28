---
title: Đếm đủ mọi cách
source: content/P6-statistical-thermodynamics/09-leftover-entropy/04-count-every-way.md
source_hash: a672bde0
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước đá thật thì khó vẽ và khó đếm. Vậy ta làm cho nó phẳng, cho nó nhỏ, và không cho nó mép nào.

## Nước đá vẽ thành mũi tên {#sec:lef-arrows}

Hãy đặt các nguyên tử oxygen lên các điểm của một mạng ô vuông. Mỗi nguyên tử có bốn láng giềng, như trong nước đá thật. Rồi thay mỗi nguyên tử hydrogen bằng một *mũi tên* trên đường nối của nó. Mũi tên đi từ nguyên tử oxygen có hydrogen ở gần sang nguyên tử oxygen kia. Khi ấy quy tắc thứ nhất nói: mỗi đường nối có một mũi tên. Quy tắc thứ hai nói: *ở mỗi điểm, hai mũi tên đi ra và hai mũi tên đi vào*.

::: figure fig:lef-arrows {fig=p6-09-ice-as-arrows width=1}
Cùng một mẩu nước đá phẳng, vẽ hai lần. Trái: với các nguyên tử hydrogen. Phải: với các mũi tên. Ở mỗi điểm, hai mũi tên đi ra và hai mũi tên đi vào.
:::

Một tấm nhỏ thì có mép, và các phân tử ở mép có quá ít láng giềng. Ta chữa chuyện này bằng một mẹo. Đường nối nào đi ra khỏi tấm ở bên phải thì đi vào lại ở bên trái, và đường nào đi ra ở phía trên thì đi vào ở phía dưới. Tấm này có *mép nối liền*. Bây giờ phân tử nào cũng có bốn đường nối, và một tấm $N$ phân tử có đúng $2N$ đường nối.

## Mười tám {#sec:lef-eighteen}

Tấm nhỏ nhất có hai hàng, mỗi hàng hai phân tử. Nó có tám đường nối, và tám mũi tên có $2^8 = 256$ cách đặt. Bao nhiêu cách trong số đó hợp lệ?

::: example ex:lef-two-by-two (Mọi cách của bốn phân tử)
*Trước hết hãy nhìn các mũi tên dọc.* Giữa hai hàng có hai đường dọc, và hai đường nữa đi từ hàng dưới qua mép đến hàng trên. Hãy lấy một hàng hai phân tử. Mũi tên nào đi vào hàng trên một đường ngang thì cũng đi ra trên một đường ngang, vì hàng này khép kín. Vậy có bao nhiêu mũi tên dọc đi vào từ dưới thì có bấy nhiêu mũi tên đi ra ở trên. *Số mũi tên chỉ lên thì bằng nhau ở mọi tầng.* Số ấy là 0, 1 hoặc 2.

*Không có mũi tên nào chỉ lên.* Ở mỗi phân tử, một mũi tên dọc đi vào và một mũi tên dọc đi ra. Vậy một mũi tên ngang phải đi vào và một phải đi ra. Mọi mũi tên ngang của một hàng đều chỉ sang phải, hoặc đều chỉ sang trái: 2 cách cho mỗi hàng, và $2\times2 = 4$ cho cả tấm.

*Hai mũi tên chỉ lên.* Cũng thế, chỉ khác là mọi mũi tên dọc đều đảo chiều: 4 cách.

*Một mũi tên chỉ lên.* Trong tầng dưới, mũi tên chỉ lên đứng ở bên trái hoặc bên phải, và trong tầng trên cũng vậy. Nếu trong hai tầng nó đứng *cùng* một bên thì các mũi tên ngang của mỗi hàng lại có 2 cách. Như thế là $2\times(2\times2) = 8$ cách. Nếu nó đứng *khác* bên thì một phân tử có cả hai mũi tên dọc đi ra, còn phân tử kia có cả hai đi vào. Khi ấy các mũi tên ngang của mỗi hàng không còn lựa chọn nào. Như thế là 2 cách.

*Tổng.* $4 + 4 + 8 + 2 = 18$.

*Nhìn lại.* Mỗi cách đặt hợp lệ có nằm trong đúng một nhóm không? Có: số mũi tên chỉ lên là 0, 1 hoặc 2, và hai mũi tên thì hoặc đứng cùng bên, hoặc không. Chỉ khi nói được điều này thì một phép đếm mới xong.
:::

::: figure fig:lef-eighteen {fig=p6-09-two-by-two-all-18 width=1}
Tất cả 18 cách của tấm nhỏ nhất, xếp theo bốn nhóm của ví dụ. Các mũi tên ở mép đi tiếp ở mép đối diện.
:::

Phép đếm ngắn cho $1{,}5^4 = 5{,}06$ với tấm này. Phép đếm đủ cho nhiều hơn gấp ba lần. Với một tấm nhỏ như thế, Pauling lệch xa, vì đường nối nào cũng khép ngay một vòng.

::: figure fig:lef-frozen {fig=p6-09-many-ways-to-be-frozen width=1}
Mười sáu tấm chín phân tử, lấy bằng số ngẫu nhiên từ 148 cách của tấm này. Tấm nào cũng giữ đúng cả hai quy tắc ở mọi chỗ.
:::

Hãy nhìn các tấm trong @fig:lef-frozen. Không quy tắc nào trong mô hình của ta phân biệt được chúng. Tấm nào cũng là nước đá hoàn hảo, và chúng khác nhau cả. *Một tinh thể ở 0 K nằm theo một trong các cách ấy, và nó không nói là cách nào.* Hai cuốn sổ của hơi nước đếm đúng điều này.

## Từ cách này sang cách khác {#sec:lef-ring}

Làm sao đi từ một tấm hợp lệ sang một tấm hợp lệ khác? Nếu bạn quay một mũi tên duy nhất thì hai điểm hỏng: một điểm có ba mũi tên đi vào, điểm kia có ba mũi tên đi ra. Nhưng hãy tìm một *vòng* mũi tên cùng chạy theo một chiều. Quay tất cả chúng. Ở mỗi điểm của vòng, trước đó một mũi tên đi vào và một đi ra, và sau khi quay thì vẫn thế.

::: figure fig:lef-turn-ring {fig=p6-09-turn-a-ring-of-arrows width=1 interactive=p6-09-turn-a-ring-of-arrows}
Một vòng mũi tên trong một tấm nước đá phẳng, trước và sau khi đảo chiều. Cả hai tấm đều giữ đúng hai quy tắc. Trong hình động, bạn chọn một vòng và quay nó từng bước. Khi nó đang quay, hãy nhìn các điểm.
:::

Vậy các tấm là láng giềng của nhau, và ta có thể đi lang thang từ cách này sang cách khác. Nhưng cả một vòng phải quay. Trong một tinh thể thật, việc ấy cần nhiều nguyên tử hydrogen cùng chuyển chỗ trong một khoảnh khắc, hoặc cần một lỗi đi hết vòng. Khi lạnh, cả hai điều đều không xảy ra.

## Những tấm lớn hơn {#sec:lef-larger}

Chín phân tử có $2^{18}$ cách đặt, còn 36 phân tử có $2^{72}$. Không máy tính nào đi qua từng cách một như thế. Nhưng mẹo của ví dụ trên dùng được cho mọi cỡ: *đi từng hàng một*. Với mỗi cách đặt các mũi tên dọc ở dưới và ở trên một hàng, hãy đếm số cách của các mũi tên ngang ở giữa. Rồi nối các hàng lại. Chương trình của chúng tôi làm việc này bằng số nguyên, và không bỏ sót gì.

::: figure fig:lef-growth {fig=p6-09-growth-of-the-count width=1}
Số cách của các tấm vuông có mép nối liền, đếm đủ. Hai cột cuối là số cách cho mỗi phân tử và phép đếm ngắn.
:::

::: example ex:lef-sheets (Số cách cho mỗi phân tử)
Một tấm 16 phân tử có 2970 cách. Tính cho mỗi phân tử, đó là con số $w$ thoả mãn $w^{16} = 2970$:
$$ w = 2970^{1/16} = \mathrm{e}^{(\ln 2970)/16} = \mathrm{e}^{\qty{0.4998}{}} = \qty{1.648}{}. $$
Với các tấm 4, 9, 16, 25 và 36 phân tử, nó là 2,060; 1,742; 1,648; 1,608 và 1,587.

*Nhìn lại.* Các con số giảm, và giảm ngày càng chậm. Một tấm nhỏ có mép nối liền thì có những vòng ngắn mà không tấm lớn nào có, và chúng làm con số của nó quá lớn.
:::

Chúng đi về đâu? Năm 1967, Elliott Lieb tìm ra con số cho một tấm vô tận. Ông không cần máy tính, cũng không cần ước lượng nào.

::: law law:lef-flat-ice (Con số của Lieb) {lean="none: dẫn từ bài báo năm 1967, không chứng minh ở đây"}
Một tấm nước đá phẳng, ô vuông và vô tận có, cho mỗi phân tử,
$$ w = \left(\frac{4}{3}\right)^{3/2} = \qty{1.5396}{} $$ {#eq:lef-lieb}
cách [@lieb1967]. Con số này chính xác cho mô hình có hai quy tắc ấy.
:::

::: figure fig:lef-ways-per-molecule {fig=p6-09-ways-per-molecule width=1}
Số cách cho mỗi phân tử trong các tấm từ 4 đến 36 phân tử. Vạch trên là con số của Lieb cho tấm vô tận, vạch dưới là phép đếm ngắn của Pauling.
:::

::: example ex:lef-flat-entropy (Phép đếm ngắn tốt đến đâu?)
Với một mol nước đá phẳng,
$$ R\ln\qty{1.5396}{} = \qty{3.59}{J/(K mol)}, \qquad R\ln\qty{1.5}{} = \qty{3.37}{J/(K mol)}. $$
Phép đếm ngắn thiếu 2,6 % số cách cho mỗi phân tử, và thiếu 0,22 J/(K mol) entropy.

*Nhìn lại.* Đây chính là điều mà trước đó ta không biết được: độ lớn của sai số. Nó lớn bằng độ không chắc chắn của các phép đo. Với một tinh thể phẳng loại này, một phòng thí nghiệm giỏi cũng chỉ vừa đủ thấy phép đếm của Pauling không chính xác.
:::

Nước đá thật thì không phẳng. Vòng của nó có sáu phân tử chứ không phải bốn, nên sai số phải nhỏ hơn. Đúng thế: một phép đếm kĩ hơn cho 3,41 với nước đá thật [@iapws2009], tức là chỉ hơn 3,37 có 0,04. Không phòng thí nghiệm nào thấy được chỗ chênh này. Ở đây, một lập luận đơn giản cùng một phép đếm trung thực trên các trường hợp nhỏ đã làm được nhiều hơn một nhiệt lượng kế tốt hơn.

::: check chk:lef-larger-sheet
1. Tấm 49 phân tử sẽ nằm ở đâu trong @fig:lef-check-larger: A, B hay C? Hãy nói vì sao, trước khi xem câu trả lời.
2. Một tấm có mép nối liền có thể có ít cách cho mỗi phân tử hơn con số của Lieb không, nếu dãy số cứ tiếp tục như lúc đầu?
:::

::: figure fig:lef-check-larger {fig=p6-09-check-larger-sheet width=0.8}
Cho @chk:lef-larger-sheet. Năm tấm trong bài là các chấm, con số của Lieb là một vạch, và có ba chỗ cho tấm 49 phân tử.
:::
