---
title: Một đường cong, nhiều độ cao
source: content/P9-photochemistry/05-counting-the-photons/08-one-curve-many-heights.md
source_hash: 648e602e
translator: agent:vi-2026-12
reviewed_by: ""
---

Mười một số đo, một dải giấy, và một cuộc tranh cãi giữa những phòng thí nghiệm giỏi. Bạn cần giấy kẻ ô, một cây bút chì, một cái thước, một cái kéo và một máy tính bỏ túi có phím "log".

## Câu hỏi {#sec:qyd-heights-question}

*Bạn bảo vệ được những câu nào về acetone, nếu không ai nói được cho bạn thang đo nào đúng?*

Các con số là của chúng tôi, và những phép đo đằng sau chúng là thật. Với mỗi màu, chúng tôi khớp một đường thẳng qua các điểm của kho dữ liệu mở và lấy giá trị khi không có helium [@link2025]. Hàng thứ nhất cho biết ánh sáng này tốt gấp bao nhiêu lần ánh sáng 248 nm. Hàng thứ hai là logarit của hàng thứ nhất.

| Bước sóng, nm | 302 | 305,5 | 308 | 310,5 | 312,5 | 315 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| so với 248 nm, $r$ | 2,89 | 2,37 | 1,77 | 1,23 | 0,748 | 0,688 |
| $\log_{10} r$ | 0,461 | 0,375 | 0,249 | 0,091 | −0,126 | −0,162 |

Table: Hiệu suất của các gốc acetyl còn nguyên ở 295 K, nửa thứ nhất.

| Bước sóng, nm | 317,5 | 320 | 322,5 | 325 | 327,5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| so với 248 nm, $r$ | 0,489 | 0,299 | 0,255 | 0,211 | 0,133 |
| $\log_{10} r$ | −0,311 | −0,525 | −0,593 | −0,676 | −0,875 |

Table: Hiệu suất của các gốc acetyl còn nguyên ở 295 K, nửa thứ hai.

**Chưa có người nào làm thử bài này** khi có chương này trong tay. Một chương trình đã đếm các điểm nằm trên vạch cho cả ba thang đo.

::: lab lab:qyd-acetone-three-scales (Một đồ thị trượt trên một dải giấy) {kind=data data=acetone-helium}

1. *Đoán.* Đọc năm câu bên dưới. Trước khi tính bất cứ thứ gì, hãy ghi bên cạnh mỗi câu "đúng trên mọi thang đo", "đúng trên vài thang" hoặc "không thể nói được".
2. *Vẽ.* Đặt bước sóng trên trục ngang, từ 300 đến 330 nm. Đặt $\log_{10} r$ trên trục đứng, từ −1 đến 0,5, với 1 cm cho 0,1. Đánh dấu mười một điểm và nối chúng lại.
3. *Làm dải giấy.* Cắt một dải của cùng loại giấy này, dài bằng độ cao của trục đứng. Chia nó thành những bước như trên trục. Bây giờ một hiệu suất $\Phi = s \times r$ là một phép cộng trên giấy: $\log \Phi = \log s + \log r$. Một thang đo $s$ khác là một lần trượt dải giấy.
4. *Trượt.* Trên dải giấy, vẽ một vạch đậm ở $\log \Phi = 0$. Đó là hiệu suất 1. Đặt dải giấy cạnh trục và di chuyển nó, cho đến khi vạch cho biết đồ thị được phép cao đến đâu với $s = 0{,}37$, với 0,45 và với 0,535. (Logarit của ba số này là −0,432; −0,347 và −0,272.) Mỗi lần có những điểm nào nằm trên vạch đậm?
5. *Tìm ranh giới.* Di chuyển dải giấy cho đến khi điểm cao nhất vừa chạm vạch. Đó là $s$ nào?
6. *Phán xét.* Đi qua năm câu một lần nữa.

:::

Năm câu là:

- (a) "Acetone cho nhiều gốc acetyl nguyên hơn với ánh sáng 302 nm so với ánh sáng 320 nm."
- (b) "Mỗi photon 302 nm cho một gốc acetyl nguyên."
- (c) "Từ 310,5 đến 312,5 nm, hiệu suất giảm khoảng 40 phần trăm."
- (d) "Ở 325 nm, khoảng một trong mười photon cho một gốc acetyl."
- (e) "Ở 302 nm, hiệu suất cao hơn ở 248 nm."

## So sánh {#sec:qyd-heights-compare}

*Bước 4.* Với 0,37, một điểm nằm trên vạch, là 302 nm với 1,07. Với 0,45 có hai điểm, 302 và 305,5 nm. Với 0,535 vẫn là hai điểm ấy, và 308 nm ở ngay bên dưới với 0,95.

*Bước 5.* Ranh giới ở $s = 1/2{,}89 = 0{,}346$. Vẽ bằng tay thì một số từ 0,33 đến 0,36 là tốt. Đường thẳng của chúng tôi ở 302 nm có độ không đảm bảo 2 phần trăm, nên độ không đảm bảo của ranh giới cũng bằng thế: 0,346 ± 0,007.

*Bước 6.* Các câu (a), (c) và (e) đúng trên mọi thang đo, vì cả ba đều so sánh hai màu. (Bước trong câu (c) là $0{,}748/1{,}23 = 0{,}61$.) Câu (b) chỉ đúng ngay tại ranh giới. Trên ba thang đo đã công bố, hiệu suất ở 302 nm sẽ lớn hơn một, và điều đó không thể có. Trên một thang thấp hơn thì vài photon không làm gì cả. Câu (d) treo trên thang đo: 0,078; 0,095 và 0,113. "Khoảng một trong mười" mơ hồ đến nỗi nó vẫn sống sót. Hãy viết "9,5 phần trăm", và nó không sống nổi.

Vậy một cuộc tranh cãi về thang đo không làm cho một đường cong mất giá trị. Bạn phải biết những câu nào dựa vào độ cao.

## Thay đổi một điều {#sec:qyd-heights-change}

Chúng tôi đã nói với bạn rằng các đường thẳng lùi về một nơi chưa ai đo. Bao nhiêu điều treo trên chúng? Hãy lấy điểm đo có *ít* helium nhất thay cho đường thẳng. Với 302, 305,5 và 308 nm, cách này cho $r$ = 2,75; 2,15 và 2,52.

Hãy vẽ ba điểm này vào tờ giấy của bạn. Hai điểm đi xuống một chút, 5 và 9 phần trăm. Ở 308 nm, điểm nhảy lên 40 phần trăm, và đường cong trơn có một cái bướu. Hãy ngó vào thư mục dữ liệu và tự vẽ mười một điểm của 308 nm. Chúng có nằm trên một đường thẳng không? Điều này cho bạn biết gì về hai chữ "hình dạng"?
