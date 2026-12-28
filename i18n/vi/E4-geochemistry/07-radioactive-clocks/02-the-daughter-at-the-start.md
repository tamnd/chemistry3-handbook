---
title: Nguyên tử con có sẵn từ đầu
source: content/E4-geochemistry/07-radioactive-clocks/02-the-daughter-at-the-start.md
source_hash: "e1b286cb"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Chiếc đồng hồ cát không rỗng {#sec:wcl-glass}

Bạn tìm thấy một chiếc đồng hồ cát. Cát đang chảy, và nửa dưới đã có một ít cát. Nó đã chảy được bao lâu? Bạn đo được cát rơi nhanh đến đâu, và bên dưới có bao nhiêu. Nhưng lúc người ta lật nó lại, bạn không có mặt. Khi ấy nửa dưới có rỗng không?

::: figure fig:wcl-hourglass {fig=e4-07-an-hourglass-with-sand-below width=1}
Cùng một lượng cát bên dưới, và hai câu chuyện. Bên trái, lúc đầu nửa dưới rỗng. Bên phải thì không. Hình vẽ cuối cùng giống hệt nhau.
:::

Với chì trong zircon và argon trong dung nham, nửa dưới rỗng, hoặc gần như rỗng. Với strontium thì không bao giờ. Strontium đứng dưới calcium trong bảng tuần hoàn, mà phần lớn đá có calcium. Vì thế khoáng vật nào khi lớn lên cũng nhận vào một ít strontium, và trong đó luôn có strontium-87. Vào ngày đầu tiên ấy, không có gì đánh dấu nó là "không do phân rã". Một nguyên tử strontium-87 đến từ đâu thì trông cũng như nhau.

*Vậy làm sao biết được bao nhiêu phần là do phân rã?*

## Chia cho một người hàng xóm yên lặng {#sec:wcl-quiet}

Trước hết ta cần một cách đếm. Không phòng thí nghiệm nào đếm hết các nguyên tử strontium của một hòn đá. Người ta đo tỉ số giữa các khối lượng trong một chùm ion, và một tỉ số như thế chính xác hơn hẳn một phép đếm.

Strontium có một người hàng xóm giúp được việc này: strontium-86. Nó không phân rã, và trong đá không có phân rã nào sinh ra nó. Vì vậy số nguyên tử của nó giữ nguyên chừng nào khoáng vật còn kín. Ta đo cả nguyên tử mẹ lẫn nguyên tử con so với nó:

- $x$ là số nguyên tử rubidium-87 chia cho số nguyên tử strontium-86, hôm nay;
- $y$ là số nguyên tử strontium-87 chia cho số nguyên tử strontium-86, hôm nay;
- $y_0$ là chính tỉ số ấy vào ngày đầu tiên.

::: derivation der:wcl-line (Nguyên tử con có sẵn và nguyên tử con sinh thêm) {lean="none: đại số với một mô hình của sự phân rã"}
Giả sử hôm nay một khoáng vật kín chứa $N$ nguyên tử mẹ. Lúc ban đầu nó có $N_0 = N\,e^{\lambda t}$ nguyên tử mẹ. Vậy
$$ N_0 - N = N\,(e^{\lambda t} - 1) $$
nguyên tử mẹ đã thành nguyên tử con. Với $D_0$ nguyên tử con lúc ban đầu, hôm nay có
$$ D = D_0 + N\,(e^{\lambda t} - 1). $$
Chia mỗi số hạng cho số nguyên tử strontium-86, vốn không thay đổi:
$$ \left(\frac{{}^{87}\mathrm{Sr}}{{}^{86}\mathrm{Sr}}\right) = \left(\frac{{}^{87}\mathrm{Sr}}{{}^{86}\mathrm{Sr}}\right)_0 + \frac{{}^{87}\mathrm{Rb}}{{}^{86}\mathrm{Sr}}\,(e^{\lambda t}-1), $$
hay viết gọn
$$ y = y_0 + x\,(e^{\lambda t} - 1). $$ {#eq:wcl-line}
:::

Nếu $D_0$ bằng không, đây là phương trình bạn đã biết từ Tập P10 (@eq:old-daughter-to-mother). Cái mới là số hạng đầu. Nó giữ những gì khoáng vật đã có từ lúc sinh ra.

## Một lần đoán phải trả giá bao nhiêu {#sec:wcl-guess}

Bây giờ hãy lấy một khoáng vật. Bạn đo $x$ và $y$. Phương trình có hai ẩn, $y_0$ và $t$. Một phương trình không đủ cho hai ẩn. Vì thế bạn chỉ có thể đoán $y_0$ rồi tính $t$.

::: example ex:wcl-one-point (Một hòn đá, hai lần đoán)
Một mẩu của thiên thạch Peace River có $x = 0{,}709$ và $y = 0{,}7467$ [@murthy1964]. Nó bao nhiêu tuổi?

*Phương trình cho tuổi.* Từ @eq:wcl-line,
$$ t = \frac{1}{\lambda}\,\ln\!\left(1 + \frac{y - y_0}{x}\right). $$

*Đoán lần thứ nhất,* $y_0 = 0{,}6997$. Khi đó $(0{,}7467 - 0{,}6997)/0{,}709 = 0{,}0663$, và $t = \ln(1{,}0663)/(1{,}395 \times 10^{-11}) = 4{,}60 \times 10^{9}$ năm.

*Đoán lần thứ hai,* $y_0 = 0{,}7050$. Khi đó $(0{,}7467 - 0{,}7050)/0{,}709 = 0{,}0588$, và $t = 4{,}10 \times 10^{9}$ năm.

*Nhìn lại.* Hai con số đoán khác nhau chưa đến một phần trăm. Hai tuổi thì cách nhau 500 triệu năm. Trong riêng hòn đá này, không có gì cho biết lần đoán nào đúng.
:::

::: figure fig:wcl-one-number {fig=e4-07-one-number-two-ages width=1}
Một điểm đo được và hai lần đoán tỉ số ban đầu. Mỗi lần đoán cho một đường thẳng có độ dốc khác, và vì thế một tuổi khác. Điểm lấy từ [@murthy1964].
:::

Vì sao một chút ngờ vực ở $y_0$ lại gây hại đến thế? Hãy nhìn hình. Con số đoán nằm ở đầu trái của một cánh tay đòn ngắn, còn điểm đo nằm ở đầu phải. Cánh tay đòn càng dài thì con số đoán càng ít quan trọng. Độ không đảm bảo $u(y_0)$ của con số đoán trở thành độ không đảm bảo
$$ u(t) = \frac{u(y_0)}{\lambda\,x\,(1+s)} \qquad\text{với}\qquad s = \frac{y-y_0}{x} $$ {#eq:wcl-cost}
của tuổi. Số $x$ đứng ở mẫu số.

*Vậy một khoáng vật có nhiều rubidium và ít strontium thì dễ tha thứ cho một lần đoán sai.* Một mica có thể có $x = 60$. Với nó, cũng bước đi từ 0,6997 đến 0,7050 chỉ làm tuổi thay đổi 6 triệu năm chứ không phải 500. Nhưng nhiệt dễ dàng mở một mica ra, như @sec:wcl-wander sẽ cho thấy. Và nhiều hòn đá không có khoáng vật nào có cánh tay đòn dài như thế.

::: figure fig:wcl-check-which-guess {fig=e4-07-check-which-guess width=1}
Dùng cho phần tự kiểm tra bên dưới. Bốn khoáng vật tự nghĩ ra, mỗi khoáng vật có hai lần đoán tỉ số ban đầu.
:::

::: check chk:wcl-which-guess
1. Với mỗi khoáng vật trong @fig:wcl-check-which-guess, hãy nói mà không tính: tỉ số ban đầu nào cho tuổi lớn hơn?
2. Trong bốn khoáng vật, với khoáng vật nào con số đoán ít quan trọng nhất? Vì sao?
3. Có người lấy $y_0 = 0$, vì "lúc ban đầu không có nguyên tử con nào". Bạn được tuổi nào cho hòn đá của @ex:wcl-one-point? Bạn so nó với cái gì?
:::
