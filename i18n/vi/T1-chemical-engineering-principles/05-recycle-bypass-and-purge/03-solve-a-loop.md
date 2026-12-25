---
title: Giải một vòng tuần hoàn
source: content/T1-chemical-engineering-principles/05-recycle-bypass-and-purge/03-solve-a-loop.md
source_hash: 50027b15
translator: agent:vi-2026-12
reviewed_by: ""
---

Một vòng tuần hoàn trông như không có chỗ bắt đầu. Muốn biết lượng vào thiết bị phản ứng, bạn cần dòng tuần hoàn. Muốn biết dòng tuần hoàn, bạn cần lượng ra khỏi thiết bị phản ứng. Mà muốn biết lượng ấy, bạn lại cần lượng đi vào. Vậy bắt đầu từ đâu?

Hãy bắt đầu ở đường bao mà vòng tuần hoàn không cắt qua.

## Đường bao mở được trước tiên {#sec:rec-line-that-opens}

::: figure fig:rec-line-that-the-loop-does-not-cross {fig=t1-05-line-that-the-loop-does-not-cross width=1}
Đường bao quanh cả nhà máy. Khí mới, ammonia và dòng mảnh đi ra đều cắt nó. Dòng tuần hoàn thì không, tuy nó là dòng lớn nhất.
:::

Trong @fig:rec-line-that-the-loop-does-not-cross có ba dòng cắt đường bao: khí mới đi vào, ammonia và dòng 6 đi ra. Dòng tuần hoàn cứ chạy vòng bên trong mà không chạm đến đường bao. Vì thế, với cuốn sổ này thì nó không tồn tại. Bạn có thể tính được mỗi ngày nhà máy làm ra bao nhiêu mà chẳng cần biết gì về lượng khí đi vòng.

Ta hãy đếm như ở Chương 3. Khí mới đã biết. Ammonia là một số chưa biết. Dòng 6 có ba chất. Nếu có người cho biết phần argon trong đó, và nếu nitơ với hydrogen trong đó theo tỉ lệ một trên ba, thì chỉ còn độ lớn của dòng là chưa biết. Vậy có hai số chưa biết: ammonia và dòng 6. Các phép cân bằng là của argon và của nguyên tử nitơ. Hai với hai, nên không còn gì tự do.

Thế còn nguyên tử hydrogen thì cho biết gì? Không có gì mới. Trong nguyên liệu, cứ một phân tử nitơ có ba phân tử hydrogen, và trong ammonia cũng đúng như vậy. Nên phép cân bằng hydrogen chỉ là phép cân bằng nitơ nhân với một con số. Nó là một bản sao.

::: figure fig:rec-free-count-of-the-loop {fig=t1-05-free-count-of-the-loop width=1}
Ở mỗi đường bao còn bao nhiêu số tự do. Số trong vòng tròn cho biết ở đó thiếu mấy con số. Chỉ có đường bao quanh toàn bộ là mở được ngay.
:::

@fig:rec-free-count-of-the-loop ghi kết quả đếm ở từng điểm. Quanh thiết bị phản ứng, bạn cần biết dòng đi vào nó. Ở điểm trộn, bạn cần biết dòng tuần hoàn. Chỉ có đường bao lớn mang số 0. Mở được nó rồi thì mở được thiết bị phản ứng, sau đó đến hộp tách, rồi đến chỗ chia.

## Chín bước tính {#sec:rec-nine-lines}

::: figure fig:rec-loop-table {fig=t1-05-loop-table width=1 interactive=rec-nine-lines}
Đủ bảy dòng của vòng, tính bằng mol cho 100 mol khí mới. Trong hình động, trang tính được điền dần từng bước.
:::

::: example ex:rec-loop (Vòng ammonia trong chín bước)
*Câu hỏi.* Khí mới có 24,75 phần trăm nitơ, 74,25 phần trăm hydrogen và 1,00 phần trăm argon. Mỗi lượt có 20 phần trăm nitơ và 20 phần trăm hydrogen phản ứng. Ammonia được lấy ra hết. Trong khí rời khỏi vòng được phép có 10 phần trăm argon. Nhà máy làm ra bao nhiêu ammonia, và bao nhiêu khí đi vòng? Thành phần khí lấy từ @ex:ucf-loop-gas. Mọi con số đều do chúng tôi chọn.

*Cơ sở tính toán:* 100 mol khí mới. Ta gọi chung nitơ và hydrogen, theo tỉ lệ một trên ba, là "chất phản ứng". Phương trình là N₂ + 3 H₂ → 2 NH₃, nên 4 mol chất phản ứng cho 2 mol ammonia.

*Quanh toàn bộ nhà máy.*

1. Argon vào: 1,00 mol. Nó chỉ ra theo dòng 6, và ở đó nó chiếm 10 phần trăm. Vậy dòng 6 là $1{,}00/0{,}10 = 10{,}0$ mol.
2. Trong 10,0 mol ấy có 9,0 mol chất phản ứng.
3. Nguyên liệu có 99,0 mol chất phản ứng. Đã dùng: $99{,}0 - 9{,}0 = 90{,}0$ mol.
4. Ammonia: một nửa số ấy, 45,0 mol.

*Quanh thiết bị phản ứng.*

5. 90,0 mol này là 20 phần trăm của lượng đi vào: trước thiết bị phản ứng có $90{,}0/0{,}20 = 450$ mol chất phản ứng.
6. Sau thiết bị phản ứng còn $450 - 90 = 360$ mol.

*Ở chỗ tách sản phẩm và ở chỗ chia.*

7. 360 mol này là 90 phần trăm của dòng 5, vì chỗ chia không làm đổi thành phần. Vậy dòng 5 là $360/0{,}90 = 400$ mol, trong đó có 40 mol argon.
8. Dòng tuần hoàn: $400 - 10 = 390$ mol.

*Của cả nhà máy.*

9. Nhà máy đã dùng $90{,}0/99{,}0 = 90{,}9$ phần trăm chất phản ứng của mình.

*Kiểm tra ở điểm trộn,* nơi ta chưa dùng đến. Dòng tuần hoàn có 351 mol chất phản ứng và 39 mol argon. Khí mới mang vào 99 và 1. Cộng lại là 450 và 40, tất cả 490 mol. Bước 5 cũng đã cho 450. Khớp.
:::

Mất chín bước, và chẳng bước nào khó. Bạn có để ý là dòng tuần hoàn đến gần cuối cùng không? Người mới học thường đặt ngay một chữ cho dòng tuần hoàn ở bước đầu rồi mang nó theo suốt cả trang. Cứ chờ đi, nó sẽ tự đến.

Còn một phép kiểm tra nữa không mất công. Trong @eq:rec-rounds, phần quay lại là $r = 390/400 = 0{,}975$. Ta đã tính trường hợp này ở Mục 5.2, và được 0,909. Hai kết quả như nhau.

::: figure fig:rec-mixing-point {fig=t1-05-mixing-point width=1}
Điểm trộn, từng hàng một. Ở mỗi hàng, khí mới cộng với dòng tuần hoàn bằng lượng đi vào thiết bị phản ứng.
:::

Nên dành một phút cho @fig:rec-mixing-point. Khí mới có 1 phần trăm argon, dòng tuần hoàn có 10. Hỗn hợp có 8,2 phần trăm. Vậy là thiết bị phản ứng chẳng bao giờ gặp thứ khí mà bạn mua về. Nó gặp thứ khí mà vòng tuần hoàn đã làm cho khác đi.

## Vẫn khí ấy, chỉ một lần {#sec:rec-same-gas-once}

::: example ex:rec-no-recycle (Nếu không có gì quay lại thì sao?)
*Câu hỏi.* Vẫn 100 mol ấy đi qua thiết bị phản ứng ấy một lần rồi đi ra luôn. Được bao nhiêu ammonia?

*Quanh thiết bị phản ứng.* 20 phần trăm của 99,0 mol phản ứng, tức là 19,8 mol. Chúng cho 9,9 mol ammonia.

*So sánh.* Khi có vòng tuần hoàn thì được 45,0 mol. Cùng một lượng khí, cùng độ chuyển hoá một lượt, vòng tuần hoàn cho gấp $45{,}0/9{,}9 = 4{,}5$ lần.

*Phải trả giá gì.* Đi vào thiết bị phản ứng là 490 mol chứ không phải 100. Vì thế thiết bị phản ứng, ống và bơm phải lớn gần gấp năm.
:::

Vòng tuần hoàn không tạo ra chút khí nào. Nhà máy có vòng dùng 90,0 trong 99,0 mol, còn nhà máy không có vòng dùng 19,8 và để 79,2 mol đi mất. Vòng tuần hoàn cho các phân tử thêm cơ hội, ngoài ra không cho gì khác.

::: example ex:rec-luck (Khi đường đi không thẳng như vậy)
*Câu hỏi.* Nhà máy vẫn dùng nguyên liệu ấy. Lần này bạn không biết phần argon trong dòng 6. Bạn chỉ biết cứ 40 phần của dòng 5 thì 1 phần đi ra. Bạn có còn tính lần lượt từng bước được không?

*Thử xem.* Quanh toàn bộ nhà máy, bạn không biết độ lớn của dòng 6, cũng không biết phần argon của nó. Còn một số tự do. Quanh thiết bị phản ứng thì chưa biết gì. Không đường bao nào mở được ngay.

*Một lối thoát.* Hãy xét riêng từng chất. Với argon, mỗi vòng mang vào 1 mol, và 1 phần trong 40 đi ra. Khi không còn thay đổi thì $n/40 = 1$, nên có 40 mol argon vào thiết bị phản ứng. Với chất phản ứng, @eq:rec-rounds cho 90,0 mol. Đó vẫn là nhà máy cũ, và ta tìm ra nó nhờ một mẹo.

*Nhìn lại.* Mẹo này dùng được vì mỗi chất đi đường riêng của mình: một phần cố định phản ứng, và một phần cố định đi ra. Nếu độ chuyển hoá trong thiết bị phản ứng lại phụ thuộc vào argon thì mẹo ấy hỏng. Khi đó bạn đoán lượng quay lại, tính hết một vòng, rồi đoán lại cho đúng hơn. Chương 11 làm việc này bằng một chương trình.
:::

Gặp một vòng tuần hoàn mở ra được từng bước là nhờ may mắn, hoặc nhờ người ra đề đã khéo sắp đặt. Gặp thì cứ mừng, nhưng hãy đếm trước khi tin.

::: figure fig:rec-check-start-where {fig=t1-05-check-start-where width=1}
Câu hỏi tự kiểm tra. Ba vòng tuần hoàn cùng các con số đã biết. Với mỗi vòng, bạn bắt đầu ở đường bao nào?
:::

::: check chk:rec-solve
1. Trả lời câu hỏi của @fig:rec-check-start-where.
2. Trong @ex:rec-loop, có người tính ra dòng tuần hoàn là 440 mol và bảo: "Lượng đi vòng nhiều hơn lượng đi vào. Không thể thế được." Phần nào đúng, phần nào sai?
3. Cộng theo mol tất cả các dòng cắt đường bao lớn của @ex:rec-loop. Đi vào là 100 mol. Đi ra bao nhiêu, và vì sao đó không phải là lỗi?
4. Trong chín bước, bước nào thay đổi nếu mỗi lượt thiết bị phản ứng dùng 25 phần trăm, và bước nào giữ nguyên?
:::
