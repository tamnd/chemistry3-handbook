---
title: Gỉ và tấm bản đồ của nó
source: content/P7-electrochemistry/12-rust-and-its-map/index.md
source_hash: 2f1e3128
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:pou-opening-two-pipes {fig=p7-12-opening-two-pipes width=1}
Bốn đoạn của cùng một loại ống sắt sau bảy năm nằm trong bốn loại đất. Các thanh rỗng được tính từ dòng điện chạy khi ống còn ở dưới đất. Các thanh đặc là điều cái cân nói khi ống được đào lên. Số liệu từ [@schwerdtfeger1971].
:::

Mùa xuân năm 1960, các kĩ sư chôn những đoạn ống sắt đen ngắn ở bốn nơi trong thung lũng hạ lưu sông Mississippi. Mọi đoạn đều giống nhau. Chúng nằm sâu chừng một mét, và từ vài đoạn có sợi dây đi lên tới mặt cỏ. Bảy năm sau, những đoạn cuối cùng được đào lên, làm sạch và cân. Một đoạn đã mất 125 g. Một đoạn khác, từ một loại đất khác, mất 4,8 g.

Cả hai đều là sắt, cả hai đều ướt, và cả hai đều ở gần không khí. Vì sao đoạn này mất nhiều gấp hơn hai mươi lần đoạn kia?

Trong @fig:pou-opening-two-pipes còn câu đố thứ hai. Không ai đào ống lên để xem chúng ra sao. Cứ vài tháng lại có người đến, đẩy một dòng điện nhỏ qua từng sợi dây và đọc hai máy đo. Các thanh rỗng được tính từ những số đọc ấy. Nhưng một chiếc ống đang gỉ đâu phải là pin. Nó không có hai cực, và không có gì chạy qua sợi dây của nó. Họ đã đo cái gì?

Từ Tập P2 bạn biết gỉ là gì: hai nửa của một phản ứng trên cùng một miếng kim loại (@sec:cor-two-halves). Ở đó ta hỏi sắt đi mất *ở đâu*. Ở đây ta hỏi hai câu khác. Trong thứ nước này và ở điện thế này, sắt *có thể* đi mất hay không? Và đi *nhanh đến đâu*? Câu thứ nhất có một tấm bản đồ, và bạn sẽ tự vẽ nó, từng đường một. Với câu thứ hai, bản đồ không có câu trả lời. Nhiều người không nhận ra điều ấy, và chương này muốn bạn nhận ra.

## Mục tiêu

Sau chương này bạn có thể:

- tìm điện thế và dòng điện của một kim loại đang gỉ từ hai đường cắt nhau;
- vẽ bản đồ theo pH và điện thế, mỗi lần một đường;
- đặt một cốc nước lên bản đồ, và nói bản đồ im lặng về điều gì;
- đổi một dòng điện ra số micrômét trong một năm, và ra gam;
- giải thích một lớp màng chặn được gỉ, và muối làm gì nó;
- nói một khối kẽm hoặc một dòng điện từ bên ngoài làm gì cho ống sắt.

## Bạn đã sẵn sàng chưa?

1. Một giọt nước muối nằm trên sắt. Sắt tan ở chỗ nào, và ai lấy electron của nó? Xem @sec:cor-two-halves.
2. Thế của một cặp là 0,100 V ở 1 mol/L. Một electron đi qua, và dạng oxi hoá loãng đi mười lần. Thế mới ở 25 °C là bao nhiêu? Xem @law:nst-one-electrode.
3. Ở xa trạng thái nghỉ, điện thế phải dịch bao nhiêu để dòng điện lớn gấp mười, khi một electron đi qua và ngọn đồi cân ($\alpha = 0{,}5$)? Đây là độ dốc Tafel của Chương 7.
4. Oxygen phải đi qua một lớp nước đứng yên rồi mới phản ứng. Kim loại nhận mọi phân tử đi tới. Khi kim loại háo hức hơn, dòng điện có tăng không? Đây là cái trần của Chương 9.

Các câu trả lời là: (1) Dưới chỗ giữa của giọt nước, và oxygen lấy chúng, phần nhiều ở gần mép. (2) 0,041 V, vì điện thế giảm 59 mV. (3) 118 mV. (4) Không. Nước định nhịp.

## Dự đoán

Hai chiếc kẹp giấy bằng thép sáng nằm trong hai cốc hở suốt một tuần. Cốc thứ nhất có nước muối, và một dải kẽm chạm vào kẹp. Cốc thứ hai không có kẽm. Trong đó là nước pha ít soda giặt, ở pH 11,6.

- **A.** Cả hai đều còn sáng, và vì cùng một lí do.
- **B.** Cả hai đều còn sáng, và vì hai lí do khác nhau.
- **C.** Chỉ chiếc kẹp có kẽm còn sáng.
- **D.** Chỉ chiếc kẹp trong nước soda giặt còn sáng.

Hãy viết ra chữ cái của bạn cùng một lí do. @sec:pou-two-ways-to-stay-bright sẽ quay lại câu này.
