---
title: Hai con đường đến một vạch
source: content/Q1-quantum-chemistry/07-the-variational-principle/07-two-roads-to-one-line.md
source_hash: 075d2de2
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần hai bảng của trang này, giấy kẻ ô vuông và một máy tính có phím logarit. Chưa có người nào làm thử. Một chương trình đã tính các con số, và một chương trình thứ hai đã tính lại chúng.

## Câu hỏi

Bạn đã thấy hai dãy năng lượng ngày càng tốt, các hình chuông cho hydrogen và các hàm sin cho cái hộp có bậc. Cả hai đều đi xuống một vạch mà chúng không bao giờ vượt qua. Chúng có đi xuống theo cùng một kiểu không? Và từ những con số đang có, bạn có nói được cần bao nhiêu hàm cho một sai số cho trước không?

::: lab lab:gue-bells-for-hydrogen (Hai con đường đến một vạch) {kind=data data=trial-energies}

| Số hình chuông | $E$ của hydrogen, $E_\mathrm{h}$ | Số hàm sin | $E$ của cái hộp có bậc, $E_1$ |
| --- | --- | --- | --- |
| 1 | −0,424413 | 1 | 2,000000 |
| 2 | −0,485813 | 2 | 1,776484 |
| 3 | −0,496979 | 3 | 1,774422 |
| 4 | −0,499278 | 4 | 1,767814 |
| 5 | −0,499810 | 5 | 1,767738 |
| 6 | −0,499946 | 6 | 1,766536 |
| | | 8 | 1,766156 |
| | | 10 | 1,766005 |

Các giá trị đúng là −0,5 $E_\mathrm{h}$ và 1,765821 $E_1$.

*Việc của bạn.*

1. *Thử nguyên lí.* Trong bảng có con số nào thấp hơn giá trị đúng không? Có bước nào đi lên không?
2. *Các sai số.* Lấy mỗi năng lượng trừ đi giá trị đúng. Với hydrogen, hãy ghi thêm sai số tính bằng eV.
3. *Đồ thị thứ nhất.* Vẽ logarit của sai số theo số hàm, cả hai dãy trên một tờ giấy.
4. *Đồ thị thứ hai.* Vẽ logarit của sai số của cái hộp theo *logarit* của số hàm sin. Chỉ dùng 2, 4, 6, 8 và 10. Tìm độ dốc.
5. *Từng cặp.* Trong dãy của cái hộp, hãy so phần được lợi khi đi từ 2 đến 3 với phần được lợi khi đi từ 3 đến 4. Làm như thế với 4 đến 5 và 5 đến 6. Bạn nhận ra điều gì, và @ex:gue-zero-elements nói gì về nó?
6. *Dự đoán.* Bạn cần bao nhiêu hình chuông để sai số nhỏ hơn 1 kJ/mol, tức là 0,0104 eV? Bao nhiêu hàm sin để sai số nhỏ hơn 0,0001 $E_1$?

:::

## So sánh

Hãy tự làm phần của bạn trước đã.

- *Nguyên lí* đúng với cả 14 con số, và không có bước nào đi lên.
- *Các sai số.* Các hình chuông lệch 2,057; 0,386; 0,082; 0,020; 0,0052 và 0,0015 eV. Các hàm sin lệch 0,2342; 0,0107; 0,0086; 0,00199; 0,00192; 0,00071; 0,00033 và 0,00018 $E_1$.
- *Đồ thị thứ nhất* (@fig:gue-two-roads). Các hình chuông nằm gần như trên một đường thẳng, nên mỗi hình chuông mới chia sai số cho gần như cùng một số. Số này nhỏ dần chậm chạp, từ 5,3 xuống 3,5. Đường của các hàm sin cong đi và nằm ngang dần.
- *Đồ thị thứ hai.* Bây giờ các hàm sin gần như thẳng hàng. Độ dốc vào khoảng −2,5. Nếu bạn đi tiếp bằng một chương trình, nó tiến gần đến −3. Vậy số hàm sin gấp đôi thì sai số chia cho 6 đến 8.
- *Từng cặp.* Từ 2 đến 3 được lợi 0,002, và từ 3 đến 4 được 0,0066. Từ 4 đến 5 được 0,0001, và từ 5 đến 6 được 0,0012. Qua cái bậc này, trạng thái 1 chỉ ghép với các trạng thái số chẵn. Các trạng thái số lẻ chỉ giúp được qua một trạng thái số chẵn, và như thế chẳng được bao nhiêu.
- *Dự đoán.* Năm hình chuông là đủ, với 0,0052 eV. Với các hàm sin, đồ thị đòi khoảng 13, còn một chương trình thì cần 14.

::: figure fig:gue-two-roads {fig=q1-07-two-roads width=1}
Sai số của hai dãy trên thang logarit. Bên trái: theo số hàm. Bên phải: lại các hàm sin, theo logarit của số hàm. Đường nét đứt có độ dốc −3.
:::

*Điều gì làm một con đường nhanh?* Các hình chuông đã được chỉnh, ở mỗi hàng của bảng mọi bề rộng đều được chỉnh lại từ đầu. Các hàm sin thì có sao lấy vậy. Nhưng đó chưa phải là toàn bộ lí do. Cái bậc trên sàn làm *độ cong* của hàm đúng thay đổi đột ngột. Các hàm sin trơn chỉ bắt chước được một chỗ như thế một cách chậm chạp. Ở hydrogen, đỉnh nhọn là chỗ khó, và các hình chuông dồn vào đó hết hình chuông hẹp này đến hình chuông hẹp khác. Nếu bạn muốn được giúp nhanh, hãy chọn những viên gạch đã có sẵn chỗ khó ở trong.

## Điều mà các con số không nói

Bạn đã dùng giá trị đúng để tìm các sai số. Với một phân tử thì không ai có nó. Khi ấy bạn chỉ thấy các bước từ hàng này sang hàng kia. Hãy che các giá trị đúng của cái hộp đi, và nhìn hàng 4 và hàng 5. Năng lượng đã dời 0,0001, và có người sẽ nói "nó đứng yên rồi, ta xong việc". Sai số ở chỗ này vẫn còn 0,0019, gấp hai mươi lăm lần bước ấy. Bạn sẽ tự bảo vệ mình bằng cách nào?
