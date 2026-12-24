---
title: Điều tệp không nói
source: content/F5-programming-and-data-for-chemists/03-files-from-instruments/04-what-the-file-does-not-say.md
source_hash: 7407b0b2
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn đọc được tệp rồi. Số nào cũng đứng trong cột của nó, không mất số nào. Đây là một số trong đó: 0,412. Nó là gì?

## Một con số không tên {#sec:fil-number-alone}

Nó có thể là một độ hấp thụ. Nó có thể là khối lượng tính bằng gam, áp suất tính bằng bar, hay giá của một món gì đó. Không có lời đi kèm, nó chỉ là một con số, chưa phải là kết quả.

::: figure fig:fil-number-without-a-name {fig=f5-03-number-without-a-name width=1}
Một con số, và bảy lời nó cần trước khi người lạ dùng được.
:::

Bây giờ hãy hỏi tệp thật của chúng ta như vậy. Nó có tiêu đề, `pvo201`, có nghĩa với người đã đặt ra. Nó nói ngày giờ, với một ngày có thể đọc theo nhiều cách. Về mẫu, nó có chữ "Start" (bắt đầu). Còn những điều sau:

- Trong ống đo là enzyme nào, và bao nhiêu?
- Thiết bị đo ở màu ánh sáng nào?
- Ống đo ấm đến đâu?
- Ai đứng bên cạnh?

Bốn câu hỏi, và tệp không trả lời câu nào. Đây không phải là lời trách. Những người làm thí nghiệm biết hết các điều này, và câu trả lời có trong bài báo của họ và trong phần lời đi kèm dữ liệu. Nhưng chúng không nằm *trong tệp*. Hãy chép tệp vào một chiếc USB, gửi cho bạn bè, mười năm sau tìm lại, và thứ bạn có là 133 con số.

::: definition def:fil-metadata (Siêu dữ liệu) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Siêu dữ liệu** (metadata) là những lời thuộc về một bộ dữ liệu: đã đo gì, trên mẫu nào, bằng thiết bị nào và đặt ra sao, theo đơn vị nào, khi nào, ai đo, và người khác được làm gì với nó. Đó là dữ liệu về dữ liệu.
:::

Bạn biết danh sách này rồi. Nó là trang sổ thí nghiệm với tám ô (@sec:nbk-eight-fields), và phép thử cũng không đổi: một người lạ có dùng được mà không phải hỏi câu nào không (@law:nbk-stranger)? Điều mới chỉ là tệp thì đi xa, còn cuốn sổ thì ở nhà.

## Ba tệp, một chất {#sec:fil-three-settings}

Một chỗ chỉnh trên máy có đáng một dòng trong tệp không? Hãy nhìn ba bản ghi của MassBank, một bộ sưu tập mở gồm các phổ từ những thiết bị cân phân tử [@horai2010]. Cả ba đến từ một phòng thí nghiệm và một thiết bị, và lần nào chất cũng là caffeine (cafein). Một thiết bị như thế cho các phân tử mang điện tích, để chúng va vào một chất khí khiến một số phân tử vỡ ra, rồi cân các mảnh. Mỗi mảnh là một vạch, và vị trí của vạch cho biết mảnh nặng bao nhiêu.

::: figure fig:fil-three-settings {fig=f5-03-three-settings width=1}
Ba phổ của caffeine từ một thiết bị. Vạch lớn nhất của mỗi phổ được đặt bằng 999. Chỉ một chỗ chỉnh được thay đổi, năng lượng va chạm. Dữ liệu: Eawag, trong MassBank [@eawagcaffeine].
:::

::: example ex:fil-three-settings (Vạch nào lớn nhất?)
Trong phần đầu, ba bản ghi khác nhau ở một dòng, `COLLISION_ENERGY` (năng lượng va chạm). Nó là 30, 60 hoặc 90 phần trăm trên thang của hãng làm máy.

| Mức chỉnh | Số vạch | Vạch lớn nhất | Độ cao của phân tử nguyên vẹn |
| ---- | ---- | ---- | ---- |
| 30 % | 2 | 195,088 | 999 |
| 60 % | 10 | 138,066 | 443 |
| 90 % | 13 | 138,066 | không có vạch trong bản ghi |

Ở mức nhẹ, gần như mọi phân tử còn nguyên, và vạch lớn nhất thuộc về phân tử nguyên vẹn thêm một proton. Ở mức mạnh, vạch ấy đã biến mất, chỉ còn các mảnh. Nếu phần đầu không ghi mức chỉnh, ba người trung thực sẽ cho ba câu trả lời khác nhau khi được hỏi caffeine trông ra sao trong thiết bị này.
:::

Bạn có nhận ra các bản ghi này khác tệp của enzyme ở đâu không? Chúng cũng là văn bản thuần. Nhưng phần đầu có nhiều dòng hơn phần dữ liệu. Nó ghi tên thiết bị, cột, dung môi, tốc độ dòng, những người đo, năm và giấy phép. Gần như tất cả những thứ ấy một chương trình có thể ghi được, vì thiết bị biết mình đang được chỉnh ra sao. Đó là loại siêu dữ liệu tốt nhất: được ghi ngay lúc đo, khi mọi người còn biết, và do một cái máy không biết chán ghi lại.

## Tấm thẻ bên cạnh dữ liệu {#sec:fil-card}

Tệp của chính bạn ít khi có phần đầu như vậy. Vậy hãy cho nó một tấm thẻ. Đó là một tệp văn bản nhỏ, cùng tên với tệp dữ liệu và nằm trong cùng thư mục.

::: figure fig:fil-card {fig=f5-03-card-beside-the-data width=1}
Tấm thẻ cho lần đo ở trang đầu chương. Những gì tìm thấy trong tệp thì viết màu đen, những gì tìm thấy trong phần lời bên cạnh các tệp thì viết màu xanh, còn những gì không tìm thấy thì để ngỏ và đánh dấu.
:::

Hãy đi qua tấm thẻ trong hình và nhìn những ô có dấu hỏi. Rất dễ muốn điền vào đó điều "chắc hẳn đã là". Đừng làm thế. Một ô để ngỏ thì biết hỏi, còn một ô đoán mò thì trả lời sai mà trông y như sự thật. Nếu đã đoán, hãy viết chữ "đoán" ở phía trước.

Có ba ô hay bị quên nhất.

1. **Đơn vị.** `time` (thời gian) chưa đủ làm tên một cột. `time_s` hay `time_min` thì đủ. Phần đầu của tệp enzyme ghi `min` cho thời gian. Với độ hấp thụ, nó chỉ có chữ `A`, và chữ ấy thì bạn phải tự biết.
2. **Ngày tháng và thứ tự của nó.** Hãy viết 2020-12-08, năm đứng trước. Đó là một tiêu chuẩn quốc tế, và không ai đảo ngược được nó. Nếu giờ giấc quan trọng, hãy nói đó là giờ của nơi nào trên Trái Đất.
3. **Giấy phép.** Nó nói người khác được làm gì với dữ liệu. Không có nó, người cẩn thận phải đi hỏi bạn, mà mười năm nữa có lẽ chẳng còn ai trả lời được.

## Điện thoại của bạn ghi siêu dữ liệu cả ngày {#sec:fil-photo}

Bạn có một cái máy làm việc này mà không nói một lời. Bức ảnh nào cũng có phần đầu trong tệp của nó, một danh sách nhỏ mà bạn không thấy trong ảnh.

::: figure fig:fil-photo-knows {fig=f5-03-photo-knows width=1}
Tệp của một bức ảnh có thể kể những gì ngoài hình ảnh. Các giá trị này được bịa ra.
:::

Với một phép đo thì đây là món quà. Phần đầu cho biết máy ảnh để ánh sáng vào bao lâu và khuếch đại tín hiệu mạnh đến đâu. Ở bài thực hành của chương này, bạn sẽ cần cả hai. Nhưng chính phần đầu ấy cũng có thể nói bức ảnh được chụp *ở đâu*, chính xác đến vài mét. Đưa ảnh chụp bàn bếp nhà mình lên mạng, bạn có thể đã để lộ gian bếp ấy ở chỗ nào. Vì thế hãy nhìn phần đầu trước khi chia sẻ một tệp, và bỏ thông tin về nơi chụp đi. Nhiều chương trình làm việc đó nếu bạn yêu cầu, và nhiều trang web làm mà không cần ai yêu cầu. Đừng trông chờ vào điều đó.

::: misconception mis:fil-file-is-the-data (Tệp chính là dữ liệu, và nó tự nói lên mọi điều)
*Người ta nghĩ:* mọi thứ tôi đo đều ở trong tệp. Ai cần thì đã có đủ các con số.

*Thật ra:* họ có các con số mà không có gì để treo chúng lên. Bạn đọc tệp của chính mình, thấy 0,412, và trí nhớ của bạn thêm vào "dung dịch xanh, cốc thứ hai, 630 nm, thứ Ba". Trí nhớ ấy không nằm trong tệp. Một năm nữa nó cũng không còn trong đầu bạn. Chúng tôi không biết nghiên cứu nào đã đếm xem chuyện này xảy ra thường đến đâu. Nhưng hãy thử với một tệp của chính bạn từ hai năm trước. Tấm thẻ ở @sec:fil-card là lối ra.
:::

::: figure fig:fil-error-file {fig=f5-03-error-file-is-data width=1}
Điều người ta nghĩ và điều có thật. Bên trái là những gì chủ của tệp thấy, bên phải là những gì người lạ thấy.
:::

::: figure fig:fil-check-missing {fig=f5-03-check-missing width=0.8}
Dùng cho phần tự kiểm tra: phần đầu của một tệp bịa ra, cùng những hàng đầu tiên.
:::

::: check chk:what-the-file-does-not-say
1. Bạn đọc được gì từ phần đầu ở @fig:fil-check-missing, và còn thiếu gì? Hãy kể ít nhất bốn thứ.
2. Ngày ghi trong đó là `04-05-26`. Nó có thể là những ngày nào?
3. Trong những thứ sau, thứ nào là siêu dữ liệu: số đo 0,0534, chữ "Sample 1", bước sóng, trung bình của mọi số đo, tên thiết bị?
4. Bạn gặp một ô không điền được. Một người bạn bảo: "Cứ viết 25 °C, lúc nào chẳng là 25 °C." Bạn viết gì?
:::
