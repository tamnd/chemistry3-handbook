---
title: Ba lần R
source: content/P6-statistical-thermodynamics/08-solids-that-go-quiet/01-three-times-r.md
source_hash: a6189300
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đặt ba khối lên bàn: chì, đồng và kim cương. Mỗi khối có một mol nguyên tử. Trông chúng chẳng giống nhau chút nào.

::: figure fig:qui-three-blocks {fig=p6-08-three-blocks-one-mole width=1}
Một mol nguyên tử, ba lần, vẽ theo cùng một tỉ lệ. Dưới mỗi khối là khối lượng của nó và lượng nhiệt nó cần cho một độ ở 25 °C. Khối lượng riêng lấy từ [@hubbell2004], kích thước ô mạng của kim cương từ [@wyckoff1963], và nhiệt dung từ [@janaf1998], riêng của kim cương từ [@wagman1968].
:::

Khối chì nặng gấp 17 lần khối kim cương. Nhưng hãy nhìn các nhiệt dung trong @fig:qui-three-blocks. Chì cần 26,8 J cho một độ, đồng 24,4 J. Khối lượng không có tiếng nói nào ở đây. Điều đáng kể là *số* nguyên tử. Chỉ có kim cương lạc hàng, với 6,1 J.

## Sáu nửa cho mỗi nguyên tử {#sec:qui-six-halves}

Vì sao lại là 25? Nguyên tử trong tinh thể có những nguyên tử bên cạnh ở mọi phía. Khi nó rời chỗ, chúng đẩy nó về. Vậy nó giống một quả cầu treo giữa các lò xo. Nó dao động được sang trái và sang phải, ra trước và ra sau, lên và xuống. Đó là ba chuyển động, và không chuyển động nào làm phiền chuyển động nào (@fig:qui-three-springs).

::: figure fig:qui-three-springs {fig=p6-08-springs-in-three-directions width=1 interactive=springs-in-three-directions}
Một nguyên tử của tinh thể, được giữ theo ba hướng. Mỗi hướng là một lò xo riêng. Trong hình động, bạn xoay được tinh thể.
:::

Mỗi dao động có hai bình phương: một của tốc độ, một của độ dãn lò xo. Một bình phương đang thức mang $\tfrac12kT$ (@sec:stp-squares). Vậy một dao động mang $kT$, và một nguyên tử với ba dao động của nó mang $3kT$. Với một mol nguyên tử, năng lượng là $3RT$, và mỗi độ thêm vào tốn
$$ 3R = 3\times\qty{8.314}{J/(mol.K)} = \qty{24.9}{J/(mol.K)}. $$ {#eq:qui-three-r}

Đó là quy tắc năm 1819. Pierre Louis Dulong và Alexis Thérèse Petit đã tìm ra nó bằng một nhiệt kế và một chiếc đồng hồ. Họ để các chất bột nguội đi và đo thời gian. Rồi họ nhân nhiệt dung của một gam với trọng lượng của nguyên tử. Với mười ba nguyên tố, từ lưu huỳnh đến vàng, các tích gần như bằng nhau, từ 0,368 đến 0,383 theo đơn vị của họ. Họ viết rằng nguyên tử của mọi đơn chất có đúng cùng một khả năng chứa nhiệt [@petit1819]. Theo đơn vị ngày nay, con số của họ là 25,1 J/(K mol).

::: law law:qui-dulong-petit (Định luật Dulong và Petit) {lean="none: đếm các bình phương, mỗi bình phương đang thức có nửa kT"}
Khi mọi dao động của tinh thể đều đang thức, một mol *nguyên tử* của nó có nhiệt dung
$$ C_V = 3R = \qty{24.9}{J/(mol.K)}. $$ {#eq:qui-dulong-petit}
Nó không phụ thuộc vào khối lượng nguyên tử, cũng không phụ thuộc vào các lò xo.
:::

Hãy đọc lại điều kiện một lần nữa: *khi mọi dao động đều đang thức*. Năm 1819, không ai biết rằng một chuyển động có thể ngủ.

@fig:qui-ten-solids cho thấy quy tắc này tốt đến mức nào ở 25 °C. Tám trong mười hai chất rắn nằm cách vạch không quá 2 J/(K mol). Bốn chất nằm dưới vạch: silicon (silic), beryllium (beri), boron (bo) và kim cương. Chúng có điểm gì chung không? Chúng nhẹ, và chúng cứng. Hãy nhớ điều này cho mục sau.

::: figure fig:qui-ten-solids {fig=p6-08-heat-per-mole-of-atoms width=1}
Nhiệt dung của một mol nguyên tử ở 25 °C [@janaf1998], của kim cương lấy từ [@wagman1968]. Đường gạch là $3R$. Với hai muối, một mol nguyên tử là nửa mol theo công thức.
:::

## Hai nguyên tử, sáu dao động {#sec:qui-two-atoms}

Công thức $\ce{NaCl}$ có hai nguyên tử. Quy tắc đếm nguyên tử, không đếm công thức. Vậy trong một mol muối, mỗi đơn vị công thức có sáu dao động (@fig:qui-salt-six).

::: figure fig:qui-salt-six {fig=p6-08-salt-has-two-atoms width=1}
Một mẩu muối ăn. Cặp được đánh dấu là một đơn vị công thức: hai nguyên tử, mỗi nguyên tử ba lò xo, cộng lại sáu dao động.
:::

::: example ex:qui-salt (Nhiệt dung của muối ăn)
Mỗi đơn vị công thức có hai nguyên tử, nên
$$ C_V = 2\times3R = 6\times\qty{8.314}{J/(mol.K)} = \qty{49.9}{J/(mol.K)}. $$
Bảng ghi 50,5 J/(K mol) ở 25 °C [@janaf1998]. Một mol có khối lượng 58,44 g. Vậy một gam muối cần
$$ \frac{\qty{50.5}{J/(mol.K)}}{\qty{58.44}{g/mol}} = \qty{0.864}{J/(g.K)}. $$

*Nhìn lại.* Con số bạn đoán ở trang đầu là 25, 50 hay 75. Bạn đã đếm công thức, nguyên tử hay dao động? Trong @lab:qui-cold-salt, bạn thử con số này bằng muối lấy từ tủ lạnh. Một gam nước cần nhiệt nhiều gần gấp năm lần. Nước không phải chất rắn, còn nước đá thì có một bài của chương này xem đến.
:::

Potassium chloride (kali clorua) có 51,3 J/(K mol), dù đó là một muối khác với khối lượng khác. Vậy ở đây việc đếm nguyên tử làm hết mọi thứ, còn hoá học gần như không làm gì.

::: remark rem:qui-cp-cv (Ta đo nhiệt dung nào?)
Chúng ta đã đếm ở thể tích cố định, nhưng khối chất trên bàn thì nở ra được. Người ta đo nó ở áp suất không đổi, và $C_p$ lớn hơn một chút. Với đồng ở nhiệt độ phòng, tỉ số của hai nhiệt dung là 1,030 [@ledbetter1974]. Vậy 24,4 J/(K mol) trong bảng là 23,7 ở thể tích cố định, và chỗ chênh là 0,7. Khi lạnh, nó nhỏ đi. Trong chương này ta bỏ qua nó. Khi một nhiệt dung đo được vượt lên trên $3R$ một chút, hãy nhìn vào đây trước.
:::

::: check chk:qui-three-salts
Hãy dự đoán nhiệt dung của một mol silver chloride (bạc clorua) $\ce{AgCl}$, calcium fluoride (canxi florua) $\ce{CaF2}$ và magnesium oxide (magie oxit) $\ce{MgO}$ (@fig:qui-check-salts). Hai trong ba giá trị đo được [@wagman1968] thấp hơn hẳn con số của bạn. Bạn ngờ hai chất nào?
:::

::: figure fig:qui-check-salts {fig=p6-08-check-heat-of-a-salt width=1}
Ba tinh thể và ba ô trống. Hãy đếm nguyên tử, rồi điền số dao động và nhiệt dung. Các giá trị đo được nằm ở phần lời giải.
:::
