---
title: Ba vòng trên giấy
source: content/T1-chemical-engineering-principles/05-recycle-bypass-and-purge/08-three-rounds-on-paper.md
source_hash: b666b82f
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở Mục 5.3, vòng tuần hoàn đã ở trạng thái dừng. Nhưng phải có người bật nó lên. Phút đầu tiên trông thế nào?

**Chưa có người nào làm thử.** Chúng tôi đã làm các phép tính, nhưng chưa có bạn đọc nào làm hết trang này giúp chúng tôi.

## Vòng tuần hoàn khởi động {#sec:rec-three-rounds}

**Câu hỏi.** Vòng ammonia bắt đầu từ lúc còn rỗng. Ở vòng đầu, nó làm ra bao nhiêu ammonia, và sau vòng thứ ba nó còn cách 45 mol bao xa? Hãy đoán trước: ______ mol và ______ mol.

::: lab lab:rec-three-rounds (Ba vòng đầu tiên) {kind=activity materials=none}

Bạn cần giấy, bút chì và một thứ để tính. Việc này mất khoảng 40 phút.

Quy tắc như sau. Mỗi vòng có 100 mol khí mới đi vào: 24,75 mol nitơ, 74,25 mol hydrogen, 1,00 mol argon. Chúng gặp phần quay lại từ vòng trước. Một phần năm nitơ và một phần năm hydrogen phản ứng. Ammonia đi ra hết. Trong phần khí còn lại, cứ 40 phần thì 1 phần rời khỏi nhà máy. Số còn lại là dòng tuần hoàn cho vòng sau.

::: figure fig:rec-paper-lab-loop {fig=t1-05-paper-lab-loop width=1}
Ba bảng trống, mỗi vòng một bảng. Các mũi tên cho biết hàng nào của bảng này đi vào bảng sau.
:::

1. Chép lại ba bảng của @fig:rec-paper-lab-loop.
2. Vòng 1: chưa có gì quay lại. Vậy khí trước thiết bị phản ứng chính là khí mới. Điền vào bảng.
3. Kiểm tra: 4 mol chất phản ứng phải cho 2 mol ammonia.
4. Chuyển hàng cuối sang vòng 2, cộng thêm khí mới, rồi làm tiếp.
5. Làm tương tự cho vòng 3.
6. Lập một bảng nhỏ ghi lượng ammonia và lượng argon trước thiết bị phản ứng của ba vòng. Thứ nào tăng nhanh, thứ nào tăng chậm?
7. Ở trạng thái dừng có 45 mol ammonia, và 40 mol argon trước thiết bị phản ứng. Sau ba vòng, mỗi thứ đã đi được bao nhiêu phần quãng đường của mình?
8. Hãy đoán: thứ nào cần nhiều vòng hơn mới đến trạng thái dừng?

:::

## Xử lí số liệu

Đây là các con số để bạn đối chiếu. Hãy tự làm trước đã.

| Vòng | N₂ trước thiết bị phản ứng, mol | H₂, mol | Ar, mol | NH₃ làm ra, mol |
| --- | ---: | ---: | ---: | ---: |
| 1 | 24,75 | 74,25 | 1,00 | 9,90 |
| 2 | 44,06 | 132,17 | 1,98 | 17,62 |
| 3 | 59,11 | 177,34 | 2,93 | 23,65 |

Sau ba vòng, ammonia đã đi được hơn nửa quãng đường: 23,65 trong 45 mol. Argon mới đi được 7 phần trăm quãng đường: 2,93 trong 40 mol. Sao lại khác nhau đến thế? Hãy xem từ vòng này sang vòng sau, mỗi thứ còn lại bao nhiêu. Với nitơ, $0{,}8 \times 0{,}975 = 0{,}78$ quay lại, nên quá khứ phai đi nhanh. Với argon, 0,975 quay lại, nên nó nhớ rất lâu.

Sau 20 vòng, ammonia đã đi được 99 phần trăm quãng đường, còn argon 40 phần trăm. Sau 100 vòng, argon được 92 phần trăm.

Trong phòng điều khiển, biết điều này rất có ích. Giờ đầu tiên nhà máy chạy tốt, và ai cũng mừng. Argon đến muộn hơn nhiều. Nếu chỉ nhìn giờ đầu, bạn sẽ tưởng dòng xả của mình lớn quá.

Nếu bạn không muốn làm một trăm vòng bằng bút chì thì chẳng ai trách bạn. Ở Chương 11, một chương trình sẽ làm việc ấy.

## Thay đổi một điều

- Bắt đầu bằng một vòng đã đầy nitơ và hydrogen, 450 mol trước thiết bị phản ứng và không có argon. Vòng 1 làm ra bao nhiêu ammonia? Còn thiếu điều gì?
- Mỗi vòng cho 1 phần trong 20 đi ra. Argon dừng ở đâu?
