---
title: Khi phép cân bằng không khớp
source: content/T1-chemical-engineering-principles/03-the-balance/06-when-it-does-not-close.md
source_hash: b50dc5a0
translator: agent:vi-2026-12
reviewed_by: ""
---

Trên giấy, phép cân bằng nào cũng khớp. Trong nhà máy thì hầu như không. Buổi sáng có người ghi: vào 1000, ra 962. Bạn làm gì với 38 còn lại?

Nhiều người thấy mình như bị bắt lỗi, và tìm cách giấu con số ấy đi. Xin đừng làm vậy. Chỗ chênh là con số có ích nhất trên trang giấy. Chỉ có nó nói cho bạn một điều bạn chưa biết.

## Bốn chỗ cho 38 kilôgam {#sec:mbl-gap}

::: figure fig:mbl-gap-in-the-table {fig=t1-03-gap-in-the-table width=1}
Đã vào 1000 kg, và đã ra 962 kg. 38 kg kia có thể tích lại bên trong, có thể đi ra theo một mũi tên chưa ai vẽ, hoặc có thể là sai số của một đồng hồ đo.
:::

Hãy xem bản vẽ theo thứ tự sau (@fig:mbl-gap-in-the-table).

1. **Có tích lại không?** Có thể cái hộp không ở trạng thái dừng. Một bồn chứa buổi tối đầy hơn buổi sáng đã giữ lại 38 kg ấy. Hãy xem các mực chất lỏng trước khi xem bất cứ thứ gì khác.
2. **Có thiếu mũi tên nào không?** Hơi nước bay ra từ một nắp để mở, một mẫu gửi phòng thí nghiệm, nước khô đi trên sàn. Chỗ rò cũng thuộc loại này.
3. **Có con số nào sai không?** Đồng hồ đo nào cũng có sai số, có khi sai số lớn. Cũng có thể ai đó đã chép số 3 thành số 8.
4. **Có lấy sai khoảng thời gian không?** Nước mía của 10 giờ rời nhà máy dưới dạng si-rô lúc 12 giờ. Nếu so vào và ra của cùng một giờ, bạn so hai mẻ nước mía khác nhau.

Người ta hay nghĩ đến chỗ rò trước tiên. Đó là khả năng li kì nhất, nhưng chỉ là một trong nhiều khả năng. Bạn còn nhớ 40 g của ổ bánh không? Đó là một mũi tên chưa ai vẽ.

## Chỗ chênh có lớn hơn sai số không? {#sec:mbl-gap-and-error}

Trước khi đi tìm chỗ rò, hãy hỏi các con số chắc đến đâu. Giả sử mỗi đồng hồ trong hai đồng hồ đo có sai số khoảng 1 phần trăm. Khi đó "vào" là 1000, hơn kém 10, và "ra" là 962, hơn kém 10. Chỗ chênh là 38. Nó chắc đến đâu?

Những sai số không liên quan gì với nhau thì cộng lại như hai cạnh góc vuông của một tam giác vuông: $\sqrt{10^2 + 10^2} = 14$. Tập F3 cho biết vì sao. Vậy chỗ chênh là 38, hơn kém 14. Nó lớn gần gấp ba sai số của nó. Khó có thể là ngẫu nhiên, và đáng để đi một vòng quanh nhà máy.

Nếu chỗ chênh là 8, hơn kém 14, thì chẳng có gì để tìm. Khi đó bạn đừng nói "nó khớp". Hãy nói: "nó khớp *trong phạm vi sai số của các đồng hồ đo*". Đó là một câu trung thực, và một phép cân bằng không bao giờ nói được nhiều hơn thế.

::: figure fig:mbl-error-bars-on-the-gap {fig=t1-03-error-bars-on-the-gap width=1}
Ba ngày trong một nhà máy. Mỗi điểm là một chỗ chênh, và mỗi thanh cho biết các đồng hồ đo có thể lệch đến đâu. Trong ba chỗ chênh, chỉ có một chỗ là thấy được chắc chắn.
:::

::: example ex:mbl-refinery-gap (Điều mà đồng hồ đo của một nhà máy đường không thấy được)
*Câu hỏi.* Một nhà máy tinh luyện xử lí 700 000 tấn đường mỗi năm. Cứ một vạn phần đường thì nó mất một phần, dưới dạng bụi và đường rơi vãi. Như thế là bao nhiêu, và phép cân bằng có cho thấy không?

*Phần mất.* Một phần vạn của 700 000 t là
$$ \frac{\qty{700000}{t}}{\qty{10000}{}} = \qty{70}{t} $$
mỗi năm. Mỗi ngày là khoảng 190 kg.

*Các đồng hồ đo.* Với sai số 1 phần trăm, số "vào" không chắc đến 7000 t. Sai số lớn gấp một trăm lần phần mất.

*Câu trả lời.* Không. Trên giấy, phép cân bằng của nhà máy này tháng nào cũng khớp, năm nào cũng khớp, trong khi mỗi ngày 190 kg đường rơi xuống cạnh máy móc.
:::

Vậy phép cân bằng có giới hạn. Nó tìm được những thứ lớn, và không thấy những thứ nhỏ. Muốn thấy những mất mát nhỏ, bạn cần một giác quan khác: phải có người đi khắp toà nhà và *nhìn*.

## Ngày 7 tháng 2 năm 2008 {#sec:mbl-port-wentworth}

Đây không phải là chuyện tự nghĩ ra. Ở Port Wentworth, bang Georgia, Hoa Kỳ, một nhà máy tinh luyện làm ra hơn 700 000 tấn Mĩ đường mỗi năm. Suốt nhiều năm, đường và bụi đường thoát ra khỏi máy móc. Một lần kiểm tra chưa đầy hai tháng trước vụ tai nạn cho thấy người ta phải hết lần này đến lần khác dọn nhiều tấn đường rơi vãi trên sàn, và đưa chúng trở lại nhà máy [@csbimperialsugar2009].

::: figure fig:mbl-sugar-on-the-floor {fig=t1-03-sugar-on-the-floor width=1}
Phép cân bằng nói gì và cái sàn nói gì. Hình do chúng tôi vẽ, không phải là một căn phòng có thật.
:::

Đường cháy được, như mọi thứ ta ăn. Khi là bụi mịn, nó có thể cháy hết trong khoảnh khắc. Tối ngày 7 tháng 2 năm 2008, chuyện ấy đã xảy ra. Mười bốn người chết, và 36 người bị thương [@csbimperialsugar2009].

Cơ quan nghiên cứu vụ tai nạn, Uỷ ban An toàn Hoá chất Hoa Kỳ, không đổ lỗi cho một người nào. Họ viết rằng máy móc không được chế tạo và sửa chữa sao cho giữ được đường ở bên trong. Họ viết rằng việc dọn dẹp chưa đủ tốt. Ngành này đã biết mối nguy từ năm 1925, còn nhà máy thì biết muộn nhất là từ năm 1958. Vụ nổ thứ nhất kéo theo các vụ nổ khác khắp toà nhà. Theo báo cáo, những vụ nổ sau rất khó xảy ra nếu máy móc được giữ trong tình trạng tốt và đường được dọn đi kịp thời [@csbimperialsugar2009].

Điều gì đã thay đổi? Uỷ ban đưa ra mười một khuyến nghị, và đến nay tất cả đều đã khép lại: một số được thực hiện, một số được thay bằng khuyến nghị mới hơn. Công ti đã viết chương trình dọn dẹp cho mọi nhà máy của mình, đào tạo nhân viên và tập cách rời khỏi toà nhà [@csbimperialsugar2026].

Một quyển sách về cân bằng học được gì từ chuyện này? Đường trên sàn *chính là* một mũi tên. Ngày nào nó cũng cắt đường bao quanh máy móc, mà không có mặt trong bảng nào, vì con số của nó nhỏ. **Con số nhỏ không có nghĩa là chuyện nhỏ.** Với mỗi dòng bạn bỏ qua, hãy hỏi: nó đi đâu, và ở đó nó làm gì?

Chuyện này là để đọc, tuyệt đối không phải để thử. Không ai được thử với bột mì, với đường hay với bất cứ thứ bụi nào khác, dù trong bếp hay ngoài sân.

::: check chk:mbl-does-not-close
1. Một nhà máy sữa đếm được 5000 kg sữa vào và 4990 kg ra, với đồng hồ đo có sai số 0,5 phần trăm. Có mất sữa không?
2. Một bồn chứa có 1200 kg buổi sáng và 1260 kg buổi tối. Trong ngày có 5000 kg vào và 4935 kg ra. Chỗ chênh là bao nhiêu?
3. Một phép cân bằng ngày nào trong năm cũng khớp đến từng gam. Vì sao điều đó đáng làm bạn lo?
4. Hãy nêu hai lí do khiến 190 kg mỗi ngày có thể là chuyện quan trọng, dù phép cân bằng không thấy chúng.
:::
