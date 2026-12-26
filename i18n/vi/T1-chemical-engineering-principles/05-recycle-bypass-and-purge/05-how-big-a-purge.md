---
title: Dòng xả lớn bao nhiêu?
source: content/T1-chemical-engineering-principles/05-recycle-bypass-and-purge/05-how-big-a-purge.md
source_hash: fd7235bc
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn ngồi trong phòng điều khiển của nhà máy. Trước mặt bạn là một cái van nhỏ. Nó quyết định bao nhiêu khí rời khỏi vòng. Mở rộng van thì khí tốt đi ra cùng argon. Đóng gần kín thì vòng đầy dần argon. Bạn sẽ đặt van ở đâu?

Trước hết hãy đoán thử. Dòng xả đang là 10 mol. Nếu giảm nó đi một nửa, bạn có giữ lại được một nửa lượng khí tốt mà nó mang đi không?

## Một bảng, sáu nhà máy {#sec:rec-six-plants}

Ta đi qua chín bước của @ex:rec-loop sáu lần. Chỉ một con số thay đổi: khí rời khỏi vòng được phép có bao nhiêu argon.

| Argon trong dòng xả, phần trăm | Dòng xả, mol | Ammonia, mol | Dòng tuần hoàn, mol | Cả nhà máy dùng được, phần trăm | Argon trước thiết bị phản ứng, phần trăm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 50 | 25,0 | 154 | 50,5 | 1,6 |
| 5 | 20 | 40,0 | 317 | 80,8 | 4,0 |
| 10 | 10 | 45,0 | 390 | 90,9 | 8,2 |
| 15 | 6,67 | 46,7 | 433 | 94,3 | 12,4 |
| 20 | 5,0 | 47,5 | 470 | 96,0 | 16,7 |
| 25 | 4,0 | 48,0 | 508 | 97,0 | 21,1 |

Mọi hàng đều tính cho 100 mol khí mới có 1,00 mol argon, và mỗi lượt 20 phần trăm phản ứng.

::: figure fig:rec-four-curves-of-the-purge {fig=t1-05-four-curves-of-the-purge width=1 interactive=rec-purge-slider}
Bốn con số của nhà máy theo độ lớn của dòng xả. Về bên trái, từ khoảng 5 mol trở xuống, hai trong bốn đường vọt lên. Trong hình động, bạn là người vặn van.
:::

Hãy đọc cột thứ hai và cột thứ ba từ trên xuống. Bước đầu, từ 50 xuống 20 mol, cho thêm 15 mol ammonia. Bước cuối, từ 5 xuống 4 mol, chỉ cho thêm nửa mol. Bây giờ hãy đọc cột thứ tư. Dòng tuần hoàn tăng ở mọi bước, và không hề chững lại. Từ hàng thứ ba đến hàng cuối, bạn được thêm 3 mol ammonia, và phải cho thêm 118 mol khí đi vòng.

Thế còn điều bạn đã đoán? Dòng xả 10 mol mang đi 9 mol khí tốt, còn dòng xả 5 mol chỉ mang đi 4 mol. Vậy giảm một nửa dòng xả thì giữ lại được *hơn* một nửa lượng khí tốt. Lần nào cũng phải có 1 mol argon đi ra, nên tất cả những gì bạn giữ lại được đều là khí tốt.

Vậy không có hàng nào tốt nhất về mọi mặt. Dòng xả nhỏ: ít lãng phí, vòng to, và nhiều argon trong thiết bị phản ứng. Dòng xả lớn: vòng nhỏ, và lãng phí nhiều (@fig:rec-four-curves-of-the-purge). Phép cân bằng không thể bảo bạn chọn hàng nào. Nó cho bạn cái bảng, và trong bảng có sẵn câu hỏi: với bạn, một mol ammonia đáng giá bao nhiêu, và cho một mol khí đi hết một vòng tốn bao nhiêu? Chương 12 đặt giá tiền cho cả hai.

Có một trường hợp loại được ngay. Dưới 1 mol thì dòng xả nhỏ hơn lượng argon đi vào. Khi ấy nó không thể làm nổi việc của mình, dù có mang đi toàn argon.

## Thứ đi ra cùng argon {#sec:rec-price}

::: figure fig:rec-price-of-the-purge {fig=t1-05-price-of-the-purge width=1}
Mười mol của dòng xả, mỗi vòng tròn là nửa mol. Một mol là argon. Chín mol kia đáng lẽ đã thành ammonia.
:::

Dòng xả 10 mol có giá bao nhiêu? Nó có 1 mol argon và 9 mol nitơ và hydrogen (@fig:rec-price-of-the-purge). Chín mol ấy lẽ ra cho 4,5 mol ammonia. Nếu hoàn toàn không có argon, nhà máy sẽ làm được 49,5 mol. Thực ra nó làm được 45,0. Chỗ chênh chính là đó.

Còn nguyên liệu sạch hơn thì đáng giá bao nhiêu?

::: example ex:rec-purer-feed (Argon ít đi mười lần)
*Câu hỏi.* Một xưởng làm khí tốt hơn giao khí mới chỉ có 0,100 phần trăm argon thay vì 1,00. Giới hạn trong dòng xả vẫn là 10 phần trăm. Điều gì thay đổi?

*Quanh toàn bộ nhà máy.* Argon đi vào là 0,100 mol. Dòng xả là $0{,}100/0{,}10 = 1{,}00$ mol, nhỏ hơn mười lần. Nó mang đi 0,90 mol chất phản ứng. Nguyên liệu có 99,9 mol, nên 99,0 mol được dùng và cho 49,5 mol ammonia.

*Quanh thiết bị phản ứng.* Đi vào là $99{,}0/0{,}20 = 495$ mol chất phản ứng, và còn lại 396 mol.

*Ở chỗ chia.* $396/0{,}90 = 440$ mol, và 439 mol trong đó quay về.

*Cả nhà máy* dùng được $99{,}0/99{,}9 = 99{,}1$ phần trăm.

*Nhìn lại.* Dòng xả nhỏ đi mười lần, mà dòng tuần hoàn chỉ tăng từ 390 lên 439 mol. Nguyên liệu sạch cho bạn nhiều ammonia hơn, *trong khi* khí vào thiết bị phản ứng vẫn chỉ có chừng ấy phần trăm argon. Vì thế nhà máy rất để ý đến một phần trăm của một thứ khí chẳng làm gì.
:::

Cứ thế mãi được không? Không có argon thì dòng xả bằng 0, và nhà máy có thể khép kín vòng của mình. Nhưng không nguyên liệu nào sạch đến thế.

## Giữ khí tốt lại {#sec:rec-rescue}

::: figure fig:rec-rescue-from-the-purge {fig=t1-05-rescue-from-the-purge width=1}
Một cái hộp đặt trên dòng xả. Nó tách argon khỏi phần còn lại, và khí tốt có thể quay về.
:::

Cũng có thể hỏi theo cách khác: khí tốt có nhất thiết phải đi ra cùng argon không? Chỗ chia chỉ là chỗ ống rẽ nhánh, nó không biết phân loại. Nhưng nếu sau nó bạn đặt một cái hộp biết phân loại thì sao? Khi ấy dòng xả trả lại nitơ và hydrogen, còn argon ra đi một mình (@fig:rec-rescue-from-the-purge). Có những cái hộp như thế thật. Theo một bài trên Wikipedia, các nhà máy ammonia lấy ra một phần khí của mình rồi tách argon khỏi đó, và argon trở thành một sản phẩm bán được [@wikipediahaberprocess2026]. Cái hộp ấy hoạt động ra sao, và khi nào thì có lời, là chuyện của Tập T4.

Bạn đã gặp ý này rồi. Nhà máy ở Zülpich cũng làm như thế với quả thận của họ. Và hãy nhìn phép cân bằng: vị khách vẫn cứ phải ra về. Bạn chỉ chọn xem nó mang theo những gì.

Giờ bạn đã có đủ các bước cho mọi vòng tuần hoàn có khách:

1. Kể ra những gì đi vào. Gạch đi thứ nào phản ứng và thứ nào đi ra cùng sản phẩm.
2. Với những thứ còn lại, hỏi xem vòng chịu được bao nhiêu.
3. Dòng xả = lượng đi vào, chia cho phần của nó trong dòng xả.
4. Đếm xem có bao nhiêu thứ tốt đi ra cùng.
5. Nhìn độ lớn của dòng tuần hoàn. Nếu nó làm bạn phát hoảng, hãy trở lại bước 2.

::: figure fig:rec-check-which-purge {fig=t1-05-check-which-purge width=1}
Câu hỏi tự kiểm tra. Hai nhà máy có cùng nguyên liệu nằm trên đường cong của dòng tuần hoàn. Bạn muốn làm chủ nhà máy nào hơn?
:::

::: check chk:rec-how-big
1. Nhà máy A và nhà máy B nằm trong @fig:rec-check-which-purge. Nhà máy nào làm ra nhiều ammonia hơn, và nhà máy nào cần máy nén lớn hơn?
2. Giới hạn là 8 phần trăm argon trong dòng xả. Dòng xả lớn bao nhiêu, và từ 100 mol nguyên liệu của ta nhà máy làm ra bao nhiêu ammonia?
3. Có người giảm dòng xả của một vòng đi một nửa. Khi vòng đã trở lại trạng thái dừng, phần argon trong dòng xả thay đổi thế nào?
4. Thiết bị phản ứng có chất xúc tác tốt hơn và mỗi lượt dùng được 25 phần trăm. Giới hạn argon vẫn như cũ. Dòng xả có nhỏ đi không?
:::
