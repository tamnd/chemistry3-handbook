---
title: Nguyên tố vết
source: content/E4-geochemistry/05-trace-elements/index.md
source_hash: ea892c52
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ppm-opening {fig=e4-05-opening-black-stone-with-numbers width=1}
Một mẩu basalt đen từ đáy Đại Tây Dương, và những gì phòng thí nghiệm tìm thấy trong đó. Hòn đá là hình vẽ. Các con số là số đo, tính bằng miligam nguyên tố trong một kilôgam đá, dữ liệu theo [@hertogen1985].
:::

Một con tàu khoan xuống đáy Đại Tây Dương và đưa lên một mẩu đá đen. Tên nó là 558-29-1. Nhìn bằng mắt thường, đó là một mẩu basalt như cả nghìn mẩu khác. Rồi phòng thí nghiệm đo những thứ chỉ có dấu vết trong đó. Trong các con số có 22,6 ppm cerium và 2,45 ppm ytterbium.

Thế là ít. Cả một kilôgam đá này có lượng cerium còn nhẹ hơn một nhúm muối. Nhưng hãy so hai con số ấy với loại đá già nhất mà ta biết, chondrite. Ở đó cerium có 0,633 ppm và ytterbium có 0,170. Vậy mẩu basalt giàu cerium gấp 36 lần và giàu ytterbium gấp 14 lần.

*Chưa ai từng thấy thứ đá đã nóng chảy ra mẩu basalt này. Hai con số tính bằng ppm nói được gì về nó?*

::: figure fig:ppm-three-views {fig=e4-05-three-views-guest-in-the-melt width=1}
Ba góc nhìn về một nguyên tố vết. Mắt bạn thấy một hòn đá đen. Trong mô hình, một ion lớn không tìm được chỗ trong tinh thể và ở lại trong khối nóng chảy. Bằng kí hiệu, một tỉ số cho biết nó chia mình ra sao.
:::

Một nguyên tố vết không làm gì hòn đá. Nó không đổi màu đá, cũng không đổi nhiệt độ nóng chảy của đá. Nó chỉ chia mình giữa tinh thể và khối nóng chảy, theo một quy tắc đơn giản. Vì thế nó giống như giọt phẩm màu trong nước. Nhìn nó, bạn biết bao nhiêu phần đá đã nóng chảy, khoáng vật nào ở lại, khoáng vật nào bỏ đi sau này. Chương này đưa cho bạn quy tắc ấy, rồi bạn dùng nó cho hai mẩu basalt có thật. Với mẩu thứ nhất, quy tắc chạy tốt. Với mẩu thứ hai thì hỏng, và chính ở đó bạn học được nhiều hơn.

**Không ai cần một hòn đá nào để học chương này.** Mọi con số đều lấy từ các kết quả phân tích đã công bố.

## Mục tiêu

Học xong chương này, bạn có thể:

- nói khi nào một nguyên tố là nguyên tố vết, và vì sao nhờ thế nó có ích;
- từ các khoáng vật, tính xem cả hòn đá giữ một nguyên tố vết chặt đến đâu;
- với mỗi phần nóng chảy, tính xem khối nóng chảy được bao nhiêu và tinh thể giữ lại bao nhiêu;
- đọc một biểu đồ đất hiếm, với độ dốc và vết lõm của nó;
- đánh giá một mô hình qua khoảng cách của nó đến số liệu, và nói một phép khớp tốt không chứng minh điều gì.

## Bạn đã sẵn sàng chưa?

1. Một chất có hệ số phân bố giữa tinh thể và khối nóng chảy bằng 0,1. Khối nóng chảy có 50 ppm chất ấy. Tinh thể có bao nhiêu?
2. Trong 100 kg đá có 7 kg đã nóng chảy. Phần nóng chảy $F$ bằng bao nhiêu, và phần tinh thể bằng bao nhiêu?
3. Trong một tinh thể có những chỗ dành cho $\ce{Mg^2+}$, bán kính 72 pm. $\ce{Ce^3+}$ với 101 pm có thích ngồi vào đó không? Hãy nêu hai lí do cho câu trả lời.
4. $\ln(1{,}2)$ bằng bao nhiêu, và $\ln(1/1{,}2)$ bằng bao nhiêu?

Hãy so các câu trả lời của bạn. Câu 1: 5 ppm. Câu 2: 0,07 và 0,93. Câu 3: không, vì ion ấy quá lớn và thừa một điện tích. Câu 4: 0,18 và −0,18. Nếu có câu nào làm bạn bất ngờ, hãy đọc khung tương ứng dưới đây.

> **Hệ số phân bố.** Tỉ số giữa hai nồng độ của cùng một chất trong hai pha chạm vào nhau, khi không còn gì thay đổi nữa (@def:mvl-partition-coefficient). Ở đây ta luôn lấy tinh thể chia cho khối nóng chảy.

> **Phần nóng chảy.** Đá không nóng chảy ở một nhiệt độ như nước đá. Từ giọt đầu tiên đến tinh thể cuối cùng, tinh thể và khối nóng chảy nằm cạnh nhau, thường qua cả trăm độ hoặc hơn. $F$ là phần khối lượng đã nóng chảy (@def:fdr-partial-melting).

> **Khách trong tinh thể.** Một ion có thể ngồi vào chỗ của ion khác khi hai bên gần nhau về kích thước và điện tích (@def:fex-solid-solution). Nếu nó quá lớn hoặc khác điện tích, nó phải có ai giúp, không thì đứng ngoài. Chương 3 kể chuyện ấy.

> **Logarit của một tỉ số.** Nếu mô hình cho thừa 20 phần trăm, logarit bằng 0,18. Nếu nó cho thiếu cũng đúng hệ số ấy, logarit bằng −0,18. Nhờ vậy thừa và thiếu được tính ngang nhau.

## Chương này đứng ở đâu

Chương 1 đưa ra chondrite và lớp vỏ trong hai bảng (@def:wtc-chondrite, @sec:wtc-crust-and-chondrite). Đó là bảng của những nguyên tố bạn gặp hằng ngày. Bây giờ đến lượt những nguyên tố chỉ có vài ppm. Chương 9 dùng chính mô hình này ở trang cuối (@lab:wea-a-date-and-a-rain), và ở đó bạn tự làm lấy, không ai giúp.

## Dự đoán

Một nguyên tố không tìm được chỗ trong bất cứ tinh thể nào của hòn đá. Hòn đá bắt đầu nóng chảy, và một phần trăm của nó đã lỏng.

*Khối nóng chảy này giàu nguyên tố ấy hơn hòn đá ban đầu bao nhiêu lần: hai lần, mười lần hay một trăm lần?* Hãy viết ra con số của bạn và một dòng lí do. Rồi xem @sec:ppm-one-balance.
