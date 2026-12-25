---
title: Tóm tắt
source: content/T1-chemical-engineering-principles/05-recycle-bypass-and-purge/summary.md
source_hash: 661dd4a1
translator: agent:vi-2026-12
reviewed_by: ""
---

Vòng tuần hoàn cho mỗi phân tử thêm một cơ hội, và nó giữ lại thứ gì không có lối ra. @fig:rec-summary-loop có cả hai nửa ấy trên một trang.

::: figure fig:rec-summary-loop {fig=t1-05-summary-loop width=1}
Cả chương trong một vòng tuần hoàn: bắt đầu ở đường bao lớn, kiểm tra ở điểm trộn, hỏi xem thứ gì tích lại, và mở cho nó một lối ra nhỏ.
:::

- *Dòng tuần hoàn* quay về một điểm nằm trước cái hộp mà nó vừa đi ra (@def:rec-recycle). Gần như vòng nào cũng có trộn, phản ứng, tách và chia (@sec:rec-way-back).
- *Tách* cần một cái hộp phải làm việc. *Chia* là một chỗ rẽ nhánh, và hai dòng phía sau có cùng thành phần (@sec:rec-way-back).
- *Hai đường bao, hai con số.* Quanh thiết bị phản ứng thì độ chuyển hoá nhỏ, quanh nhà máy thì lớn, còn lượng đã dùng thì như nhau (@def:rec-single-pass-conversion).
- *Hãy đếm phần còn lại,* đừng đếm phần đã phản ứng: sau $n$ vòng, phần còn lại là $(1 - X)^n$, nếu không mất gì (@ex:rec-follow-one).
- *Bắt đầu ở đường bao mà vòng không cắt qua.* Sau đó đến thiết bị phản ứng, rồi hộp tách, rồi chỗ chia. Để dành điểm trộn cho việc kiểm tra (@ex:rec-loop).
- *Vòng tuần hoàn không tạo ra thứ gì.* Nó dùng được nhiều hơn từ cùng một lượng nguyên liệu, và mọi ống trong vòng phải to ra (@ex:rec-no-recycle).
- *Ba lần không thì tích lại:* không phản ứng, không đi ra cùng sản phẩm, không có lối ra nào khác (@sec:rec-no-way-out).
- *Dòng xả* mở lối cho nó ra. Dòng xả bằng lượng đi vào, chia cho phần của nó trong dòng xả (@thm:rec-inert).
- *Cái giá* của dòng xả là khí tốt đi ra cùng nó, còn cái giá của một dòng xả nhỏ là một vòng thật to (@sec:rec-six-plants).
- *Dòng đi tắt* đi vòng qua bên cạnh hộp và gặp lại dòng chính ở phía sau. Phần của nó là một cánh tay đòn, và hỗn hợp nằm giữa hai đầu (@def:rec-bypass, @ex:rec-air-side-road).

## Kí hiệu và công thức

| Kí hiệu hoặc công thức | Ý nghĩa | Ở đâu |
| --------------------------------- | ---------------------------------- | ---------------- |
| $X$ | phần chất phản ứng dùng được trong một lượt | @def:rec-single-pass-conversion |
| $r$ | phần quay lại của lượng khí chưa dùng | @thm:rec-rounds |
| $X_\mathrm{plant} = X/(1 - (1 - X)\,r)$ | phần nguyên liệu mới mà nhà máy dùng được | @eq:rec-rounds |
| $1/X$ | số lượt trung bình, nếu không mất gì | @sec:rec-five-rounds |
| dòng xả = khí trơ trong nguyên liệu / phần của nó | cho vòng ở trạng thái dừng | @eq:rec-inert |
| $b = (w - w_\mathrm{box})/(w_\mathrm{feed} - w_\mathrm{box})$ | phần đi vòng qua hộp | @ex:rec-air-side-road |

Ở hàng cuối, $w$ là đích, $w_\mathrm{feed}$ là giá trị trước hộp, và $w_\mathrm{box}$ là giá trị sau hộp.

## Năm câu hỏi cho ngày mai

Hãy gấp sách lại và trả lời, sau đây một ngày. Câu nào không nhớ ra thì mở lại mục ghi trong ngoặc.

1. Một nhà máy dùng được một phần năm ở mỗi lượt và chín phần mười tính chung. Sao cả hai lại cùng đúng được? (@sec:rec-two-shares)
2. Vì sao bạn không bắt đầu từ dòng tuần hoàn, tuy nó là dòng lớn nhất? (@sec:rec-line-that-opens)
3. Ba câu hỏi nào cho biết một thứ có tích lại hay không? (@sec:rec-no-way-out)
4. Có người giảm dòng xả. Điều gì tốt lên, điều gì xấu đi? (@sec:rec-six-plants)
5. Một mũi tên rẽ ra từ một đường ống. Làm sao bạn biết đó là dòng tuần hoàn, dòng đi tắt hay dòng xả? (@sec:rec-three-roads)
