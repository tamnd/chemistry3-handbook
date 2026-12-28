---
title: Bài tập
source: content/A3-instrumental-analysis/13-validation/exercises.md
source_hash: 3c4a6460
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc một hình vẽ. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Bạn cần một cây bút chì, giấy kẻ ô và một máy tính bỏ túi. Các con số do chúng tôi đặt ra, trừ khi bài nêu nguồn.

Hãy đoán độ lớn của mỗi câu trả lời trước khi tính.

## Những bước đầu

::: exercise exr:vad-three-pairs {level=1 kind=computation}
Ba phòng thí nghiệm đo calcium trong hai chai nước gần giống nhau, tính bằng mg/L. Chai thứ nhất cho 20,4; 19,1 và 21,4, chai thứ hai cho 20,0; 19,5 và 20,8.

1. Tính $D$ và $T$ cho mỗi phòng thí nghiệm, và độ lệch chuẩn của chúng.
2. Độ phân tán trong một phòng thí nghiệm lớn bao nhiêu, và giữa các phòng thí nghiệm lớn bao nhiêu?
3. Dưới mắt người ngoài, một câu trả lời của một phòng thí nghiệm phân tán bao xa?
:::

::: exercise exr:vad-one-effect {level=1 kind=computation}
Kế hoạch ở @fig:vad-eight-runs cho các kết quả 10,2; 9,7; 10,0; 10,5; 8,9; 8,8; 9,1 và 8,8 mg/L, theo thứ tự các lượt. Một lượt phân tán 0,3 mg/L.

1. Tính tác động của A và của F.
2. Ranh giới, tức hai lần độ phân tán của một tác động, là bao nhiêu?
3. Tác động nào trong hai tác động ấy vượt ranh giới?
:::

::: exercise exr:vad-which-demand {level=1 kind=context views=true}
Một thị trấn muốn biết giếng của mình có dưới 50 mg/L nitrate không. Đến nay con số vào khoảng 20 mg/L. Có ba phương pháp để chọn. X phân tán 0,5 mg/L và cho kết quả thấp hơn sự thật 30 mg/L với nước cứng. Y phân tán 5 mg/L và không có độ chệch. Z phân tán 0,1 mg/L, không có độ chệch, và đắt gấp một trăm lần Y.

1. Từ câu hỏi suy ra yêu cầu nào? Dùng @eq:vad-third.
2. Bạn chọn phương pháp nào, và vì sao không chọn hai phương pháp kia?
3. Vẽ các kết quả của X, Y và Z trên cùng một trục, có cả giới hạn.
4. Năm sau, giếng có 44 mg/L. Bạn có thay đổi lựa chọn không?
:::

::: exercise exr:vad-four-mornings {level=1 kind=context views=true}
Mỗi buổi sáng, một máy sắc kí nhận một hỗn hợp đã biết. Các giới hạn là: thời gian 6,0 ± 0,2 phút, ít nhất 5000 đĩa, cái đuôi nhiều nhất là 1,8, và các diện tích phân tán nhiều nhất 2 phần trăm.

| Buổi sáng | Thời gian, phút | Số đĩa | Cái đuôi | Diện tích, phần trăm |
| --- | --: | --: | --: | --: |
| Thứ Hai | 6,02 | 7400 | 1,2 | 0,8 |
| Thứ Ba | 6,61 | 7300 | 1,2 | 0,9 |
| Thứ Tư | 6,01 | 4100 | 2,1 | 1,0 |
| Thứ Năm | 6,03 | 7200 | 1,2 | 4,6 |

1. Vào những buổi sáng nào máy được phép làm việc?
2. Với mỗi buổi sáng không đạt, hãy nêu một nguyên nhân. Nói xem nó nằm ở đâu: trước cột, trong cột, hay ở bơm.
3. Phác pic của thứ Hai và pic của thứ Tư trên cùng một trục.
:::

## Hai ý cùng lúc

::: exercise exr:vad-two-columns {level=2 kind=data}
Hai cái cột làm cùng một việc bên cạnh nhau trong ba tuần. @fig:vad-problem-columns cho thấy số đĩa của mỗi buổi sáng. Công việc cần ít nhất 6000 đĩa.

::: figure fig:vad-problem-columns {fig=a3-13-problem-new-column width=0.9}
Số đĩa của hai cái cột trong 15 buổi sáng. Đường nét đứt là yêu cầu. Một mô hình.
:::

1. Đọc giá trị đầu và giá trị cuối của mỗi cột. Mỗi cột mất bao nhiêu đĩa trong một ngày?
2. Nếu cứ tiếp tục như vậy, khi nào mỗi cột xuống dưới yêu cầu?
3. P có giá 400 và Q có giá 500, tính bằng tiền của bạn. Với mỗi cột, một ngày làm việc tốn bao nhiêu?
4. Người bán Q viết: "12 000 đĩa, cái cột tốt nhất trên thị trường!" Từng chữ đều đúng. Còn thiếu điều gì?
:::

::: exercise exr:vad-eight-for-tea {level=2 kind=data}
Một nhóm lắc thử phương pháp đo caffeine trong trà của mình. @fig:vad-problem-eight có kế hoạch và các kết quả. Một lượt phân tán 1,2 mg/L.

::: figure fig:vad-problem-eight {fig=a3-13-problem-eight-runs width=1}
Bảy công tắc, tám lượt và tám kết quả, tính bằng mg/L. Các con số do chúng tôi đặt ra.
:::

1. Tính cả bảy tác động.
2. Những tác động nào vượt ranh giới, nếu ranh giới là hai lần độ phân tán của một tác động?
3. Công tắc G là thời gian lắc, và vị trí đã đổi là *lâu hơn*. Dấu của tác động ấy cho bạn biết gì về công thức thường dùng?
4. Bạn viết câu nào vào công thức?
:::

::: exercise exr:vad-certificate {level=2 kind=context}
*Nếu không có nó.* Một trường học mua một cái cân cũ. Trong hộp có một tờ giấy chứng nhận đã ba năm tuổi: "sai số dưới 0,01 g". Thầy giáo nói: "Tốt, vậy ta không cần thử gì nữa."

1. Tờ giấy ấy lo được cho cánh cửa nào trong ba cánh cửa của @fig:vad-first-day?
2. Hãy tưởng tượng không có tờ giấy. Vào ngày đầu tiên, bạn sẽ làm hai phép thử nào, với những thứ có sẵn trong một trường học?
3. Bây giờ hãy đặt tờ giấy trở lại. Nó giúp bạn khỏi phải làm phép thử nào trong hai phép thử ấy?
:::

::: exercise exr:vad-two-clouds {level=2 kind=data}
*Hộp nào?* Hai cuộc thử có 20 phòng thí nghiệm mỗi cuộc, với hai mẫu. Trong cuộc thử X, các tổng phân tán $s_T = 8{,}0$ và các hiệu phân tán $s_D = 2{,}0$. Trong cuộc thử Y, đó là 5,0 và 4,5. Mọi con số tính bằng mg/L.

1. Với cả hai cuộc thử, tính độ phân tán trong một phòng thí nghiệm và giữa các phòng thí nghiệm.
2. Phác hai đám mây.
3. Trong một cuộc thử, mỗi phòng thí nghiệm tự pha dung dịch chuẩn. Trong cuộc kia, tất cả dùng một dung dịch chuẩn chung, nhưng việc tiêm mẫu làm bằng tay. Cuộc nào là cuộc nào?
4. Trong năm hộp của một cái máy, nguồn, mẫu, bộ chọn, đầu dò và con số, bạn sẽ xem xét hộp nào ở mỗi cuộc thử?
:::

## Mỗi bài một buổi tối

::: exercise exr:vad-derive-pairs {level=3 kind=derivation}
Một phòng thí nghiệm đo mỗi mẫu trong $n$ mẫu của mình hai lần. Các mẫu khác nhau rất nhiều, nhưng độ phân tán $s$ của một số đọc như nhau với mọi mẫu.

1. Chứng tỏ rằng $s = \sqrt{\sum D^2/(2n)}$, trong đó $D$ là hiệu của hai số đọc trên cùng một mẫu.
2. Trong @eq:vad-two-samples, chúng ta dùng độ lệch chuẩn của $D$, còn ở đây dùng thẳng bình phương của $D$. Vì sao ở đây làm thế là đúng, và vì sao với hai chai thì lại sai?
3. Dùng công thức ấy cho các hiệu 0,4; −0,2; 0,1; −0,5 và 0,3 mg/L.
4. Số đọc thứ hai lúc nào cũng được lấy vào buổi chiều, mà cái đèn yếu dần trong ngày. Khi ấy công thức của bạn cho ra điều gì?
:::

::: exercise exr:vad-derive-effect {level=3 kind=derivation}
1. Từ quy tắc về các phương sai, hãy suy ra rằng một tác động trong kế hoạch tám lượt phân tán $s/\sqrt 2$.
2. Một tác động phân tán bao xa nếu bạn làm một lượt như thường và một lượt cho mỗi công tắc? Bao xa, nếu bạn làm mỗi lượt ấy $m$ lần?
3. Với $m$ bằng bao nhiêu thì cách đơn giản chắc chắn bằng kế hoạch? Như thế là bao nhiêu lượt?
4. Có những kế hoạch $N$ lượt cho $N-1$ công tắc, với $N = 4, 8, 12, 16$. Hãy tìm độ phân tán của một tác động với mỗi $N$, và số lượt mà cách đơn giản cần để chắc chắn bằng như vậy. Bạn thấy điều gì?
:::

::: exercise exr:vad-alarms-a-year {level=3 kind=estimation}
Một phòng thí nghiệm làm việc 250 ngày trong một năm. Mỗi buổi sáng, họ nhìn bốn con số của cái máy. Mỗi lần dừng tốn hai giờ của một người.

1. Trong một năm có bao nhiêu báo động giả nếu các giới hạn đặt ở hai độ lệch chuẩn? Bao nhiêu nếu đặt ở ba?
2. Việc ấy tốn bao nhiêu giờ?
3. Một lỗi thật làm một con số dời đi ba độ lệch chuẩn. Mỗi loại giới hạn thấy lỗi ấy ngay buổi sáng đầu tiên với xác suất bao nhiêu? Một nửa số đọc của đường cong chuẩn nằm phía trên chỗ giữa của nó, và 84 phần trăm nằm phía trên điểm thấp hơn chỗ giữa một độ lệch chuẩn.
4. Một lỗi bị bỏ sót làm mất cả ngày công, 40 giờ cho năm người, và mỗi năm có khoảng sáu lỗi thật. Loại giới hạn nào rẻ hơn?
:::

::: exercise exr:vad-what-to-pay {level=3 kind=estimation}
*Bạn sẽ trả tiền cho điều gì?* Bạn có tiền cho tám lượt. Một lượt phân tán $s$. Có hai kế hoạch.

*Kế hoạch rộng:* bảy công tắc, theo kế hoạch ở @fig:vad-eight-runs.

*Kế hoạch sâu:* chỉ ba công tắc mà bạn lo nhất. Hai lượt như thường, và hai lượt cho mỗi công tắc trong ba cái ấy.

1. Trong mỗi kế hoạch, một tác động phân tán bao xa?
2. Kế hoạch rộng tốt hơn ở cả hai mặt, số công tắc và độ chắc chắn. Hãy nêu hai điều mà kế hoạch sâu làm được còn kế hoạch rộng thì không.
3. Bạn lo rằng hơi ấm và dung môi tiếp sức cho nhau. Hãy lập một kế hoạch thứ ba với tám lượt chỉ cho hai công tắc này. Nó cho bạn biết gì?
4. Bạn mua kế hoạch nào cho một công thức sẽ gửi đến hai mươi trường học? Kế hoạch nào cho một công thức chỉ mình bạn dùng?
:::

::: exercise exr:vad-sixth-group {level=3 kind=data}
Nhóm thứ sáu đến vào tuần thứ sáu và đo hai chai của @lab:vad-five-groups. Nhóm ấy tìm được 81 mg/L cho A và 80 mg/L cho B. Năm nhóm đầu là số liệu thật [@harcher2025], còn nhóm thứ sáu do chúng tôi đặt ra.

1. Chấm nhóm này vào biểu đồ của bạn. Nhóm này đã làm tốt điều gì, và điều gì đã hỏng?
2. Tính $s_T$, $s_D$ và cả hai loại phân tán cho sáu nhóm.
3. Bây giờ tỉ số các phương sai vượt xa 5,05, ranh giới cho 5 và 5 khoảng cách tự do. Như thế có chứng tỏ rằng *năm nhóm đầu* khác nhau không?
4. Bạn in trung bình nào cho loại nước A, và viết gì bên cạnh?
5. Bạn sẽ hỏi nhóm thứ sáu điều gì?
:::

::: exercise exr:vad-kitchen-scale {level=3 kind=estimation}
Bạn muốn biết một cái cân nhà bếp có đủ tốt để làm một chiếc bánh không, và có đủ tốt để cân một phẩm màu không. Nó hiện từng bước 1 g. Với chiếc bánh, được phép sai 5 phần trăm của 100 g, với phẩm màu, 5 phần trăm của 2 g. Bạn có hai mươi đồng xu. Ở @sec:sca-two-that-agree, bạn đã gặp 2000 đồng xu loại này: trung bình của chúng là 7,52 g, và một đồng xu phân tán 0,034 g.

1. Viết hai yêu cầu thành độ không đảm bảo tính bằng g, theo quy tắc một phần ba.
2. Bạn biết khối lượng của cả hai mươi đồng xu chính xác đến đâu? Như thế có đủ tốt để làm chuẩn cho một cái cân có bước 1 g không?
3. Chỉ với các đồng xu, làm sao thử độ chệch, độ lặp lại và đường thẳng của cái cân?
4. Cái cân hiện 0 khi bạn đặt nhẹ một đồng xu lên, và hiện 8 khi bạn thả nó xuống. Điều ấy nói gì về những lượng nhỏ?
5. Cái cân tốt cho việc nào trong hai việc?
:::

::: exercise exr:vad-ninety-nine {level=3 kind=context views=true}
Một cửa hàng trên mạng bán que thử cho biết nitrate trong nước giếng: "Trên 50 mg/L hay không. Đúng trong 99 phần trăm mọi trường hợp!" Giả sử điều đó đúng theo nghĩa sau: trong 100 giếng vượt giới hạn, que thử tìm ra 99, và trong 100 giếng dưới giới hạn, que thử gọi 99 giếng là tốt. Trong huyện của bạn, 10 trong 1000 giếng vượt giới hạn.

1. Lập một bảng hoặc vẽ một hình cho cả 1000 giếng. Bao nhiêu que thử báo "vượt"?
2. Trong số các giếng ấy, bao nhiêu giếng thật sự vượt giới hạn?
3. Câu "đúng trong 99 phần trăm" bỏ qua ít nhất ba điều mà một danh sách yêu cầu phải hỏi. Hãy nêu chúng.
4. Một người có que thử báo "vượt" hỏi bạn phải làm gì. Phép thử thứ hai nào là tốt, và vì sao một que thứ hai lấy từ cùng hộp không phải là cách tốt nhất?
:::
