---
title: Những ý nghĩ sai về việc đi qua ranh giới
source: content/P7-electrochemistry/07-how-fast-does-an-electron-cross/08-wrong-about-crossings.md
source_hash: 3666ed10
translator: agent:vi-2026-12
reviewed_by: ""
---

"Phản ứng cần 1,23 vôn, vậy nó bắt đầu ở 1,23 vôn." Nghe như một phép tính. Thật ra câu ấy trộn lẫn hai cái bảng chẳng liên quan gì đến nhau. Dưới đây là bốn chỗ trộn lẫn như thế. Về mạch điện và pin thì đã có những nghiên cứu xem học sinh nghĩ gì [@garnett1992a]. Chúng tôi đã tìm nghiên cứu về bốn ý nghĩ này và không thấy nghiên cứu nào, nên chúng tôi không thể nói chúng phổ biến đến đâu.

## Cây cầu vắng {#sec:btv-empty-bridge}

::: misconception mis:btv-rest-is-still (Lúc nghỉ, không electron nào đi qua)
*"Đồng hồ chỉ 0, vậy ở kim loại không có gì xảy ra."* Đồng hồ chỉ một hiệu số. Ở một lá bạc có dòng trao đổi 1 mA/cm², mỗi nguyên tử của bề mặt thấy khoảng sáu electron đi qua theo mỗi chiều trong một giây (@ex:btv-exchange-in-atoms, @sec:btv-how-large).
:::

::: figure fig:btv-wrong-rest-is-still {fig=p7-07-wrong-rest-is-still width=1}
Bên trái, sai: một ranh giới lúc nghỉ mà không có gì trên đường. Bên phải: cũng ranh giới ấy với hai đám đông bằng nhau. Trong cả hai hình, đồng hồ đều chỉ 0. Số hạt là tự nghĩ ra.
:::

Ý nghĩ này có một mặt tốt: nó đúng cho dòng điện *tổng*. Nó hỏng ngay khi bạn hỏi vì sao một điện cực cho dòng điện lớn với cái đẩy nhỏ nhất, còn điện cực khác thì không. Một cây cầu vắng không trả lời được câu ấy.

## Cái bảng nhanh {#sec:btv-fast-table}

::: misconception mis:btv-potential-is-speed (Thế cao nghĩa là phản ứng nhanh)
*"Fluorine đứng đầu bảng, vậy phản ứng của nó nhanh nhất."* Bảng thế điện cực chứa năng lượng. Tốc độ nằm ở $j_0$. Hydrogen có cùng một chỗ trong bảng trên mọi kim loại, là 0 V, còn các dòng trao đổi của nó trên platinum và trên thuỷ ngân khác nhau chín luỹ thừa của mười (@sec:btv-ladder).
:::

Có một phép thử cho những câu như thế: đặt chữ "nhiều nhất" vào. "Từ hydrogen và oxygen, bạn được nhiều nhất 1,2 V" là đúng. "Nhiều nhất thì nó nhanh" chẳng có nghĩa gì, và nhờ vậy bạn nhận ra có người đã đổi đề tài.

## Phần của các electron {#sec:btv-share}

::: misconception mis:btv-alpha-is-a-share (Alpha là phần electron qua được)
*"$\alpha = 0{,}5$, vậy một nửa số electron đi qua và một nửa quay lại."* Không electron nào được đếm trong $\alpha$. Nó nói phần nào của một *sự thay đổi năng lượng* hiện ra trong chiều cao ngọn đồi (@def:btv-transfer-coefficient, @sec:btv-top). Trong tất cả các lần thử ở một ngọn đồi 50 kJ/mol, cứ một tỉ lần mới có vài lần thành công, dù $\alpha$ là bao nhiêu.
:::

Ở 25 °C, phần các lần thử thành công là khoảng $\mathrm{e}^{-50/2{,}479} = 1{,}7\times10^{-9}$. Một cái đẩy 0,1 V với $\alpha = 0{,}5$ làm nó lớn gấp bảy. Như thế vẫn còn xa một nửa lắm.

## Cái đồng hồ hỏng {#sec:btv-faulty-meter}

::: misconception mis:btv-overpotential-is-error (Quá thế là một sai số)
*"Pin phải cho 1,2 V mà chỉ cho 0,7. Phần chênh là lỗi của đồng hồ, hoặc của người đo."* Đồng hồ đúng. Phần chênh là cái giá của tốc độ. Mỗi điện cực phải đứng cách cân bằng của nó một đoạn $\eta$ (@sec:btv-away-from-rest) thì mới có dòng điện tổng, và năng lượng của $\eta$ biến thành nhiệt ở bề mặt.
:::

Bạn có thể kiểm tra bằng cách hỏi phần chênh ấy thay đổi ra sao. Lỗi của đồng hồ không phụ thuộc việc bạn nối bao nhiêu điện trở, và nó không làm ấm cái gì. Quá thế thì tăng theo dòng điện, cứ mỗi hệ số mười lại thêm một bậc cố định.

## Hai cái bẫy nhỏ hơn

- *"Phản ứng bắt đầu ở 0,4 V."* Nó đã có đó từ milivôn đầu tiên (@sec:btv-which-form). 0,4 V là chỗ mà thang của bạn cho thấy được nó.
- *"Đẩy gấp đôi thì dòng điện gấp đôi."* Câu này đúng ở dưới khoảng 10 mV. Ở 100 mV, đẩy gấp đôi nghĩa là dòng điện gấp bảy.

::: check chk:wrong-about-crossings
1. Một công ty bán một kim loại "có thế hydrogen cao hơn, nên khí ra nhanh hơn". Hãy sửa lại câu này.
2. Hai điện cực đang nghỉ, một cái có $j_0 = 10$ và một cái có 0,001 mA/cm². Có người nối lần lượt từng cái vào cùng một vôn kế tốt. Các số đọc khác nhau ở đâu?
3. Hiểu theo nghĩa nào thì có thể nói rằng "một nửa" có liên quan đến $\alpha = 0{,}5$?
:::
