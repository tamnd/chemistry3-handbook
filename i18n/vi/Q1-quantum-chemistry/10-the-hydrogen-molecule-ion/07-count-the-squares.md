---
title: Đếm ô vuông
source: content/Q1-quantum-chemistry/10-the-hydrogen-molecule-ion/07-count-the-squares.md
source_hash: 5305f4ab
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong bài thực hành này, bạn đo xem có bao nhiêu phần của một electron ở giữa hai proton, bằng một bản đồ và một cây bút chì. Bạn không cần hoá chất nào, và không cần vật gì sắc nhọn. Chưa có người nào làm thử các bước này, nên hãy cho chúng tôi biết nếu có bước nào không rõ.

## Câu hỏi

Hai bản đồ, một của tổng và một của một nửa nguyên tử ở mỗi proton. Trên bản đồ nào có nhiều electron hơn ở giữa hai mặt phẳng qua hai proton, và nhiều hơn bao nhiêu? Hãy viết ra một phỏng đoán bằng phần trăm trước khi bắt đầu.

::: figure fig:ion-lab-sheet {fig=q1-10-lab-contour-sheet width=1}
Hai tờ giấy của bài thực hành. Mỗi tờ cho thấy một phần tư của một đám mây: từ chính giữa đến mặt phẳng của proton B, và từ đường thẳng nối hai proton ra ngoài. Mỗi ô vuông có cạnh 0,625 bohr. Các con số ghi trên nét vẽ là mật độ, tính bằng phần nghìn electron trên một bohr khối.
:::

::: lab lab:ion-count-the-squares (Đếm ô vuông của một đám mây) {kind=home materials=none}

Bạn cần @fig:ion-lab-sheet, một cây bút chì, giấy và một máy tính bỏ túi. Bài này mất chừng 40 phút. Bạn có thể làm một mình.

::: safety {}

- **Mối nguy:** các bước không có mối nguy nào, vì bạn chỉ đọc, viết và tính.
- **Mắt và tay:** không cần kính bảo hộ và găng tay.
- **Vứt bỏ:** các tờ giấy bỏ vào chỗ gom giấy vụn.
- **Nếu dù vậy vẫn có người bị thương:** hãy gọi số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______

:::

1. Lấy tờ của hai nửa nguyên tử. Với mỗi ô vuông của hàng thứ nhất, hàng nằm sát vạch nối hai proton, hãy ước lượng mật độ ở giữa ô. Hãy nhìn hai nét gần nhất. Chính giữa nét 30 và nét 15 là chừng 21, chứ không phải 22,5, vì mỗi bước là một thừa số hai.
2. Làm như thế với sáu hàng còn lại. Mỗi hàng có hai ô, nên bạn được 14 con số. Viết chúng vào một bảng như @fig:ion-lab-table.
3. **Một ô vuông là một cái vành.** Hãy xoay tờ giấy quanh vạch nối hai proton, và mỗi ô vuông quét thành một cái vành. Vành của hàng thứ nhất có 0,767 bohr khối. Các hàng tiếp theo lớn gấp 3, 5, 7, 9, 11 và 13 lần. Viết các thể tích ấy bên cạnh bảng của bạn.
4. Với mỗi hàng, cộng hai mật độ lại rồi nhân với thể tích của vành.
5. Cộng bảy tích lại. Bạn mới có một nửa khoảng không gian giữa hai mặt phẳng, nên hãy nhân đôi tổng. Rồi chia cho 1000.
6. Bây giờ làm các bước 1 đến 5 với tờ của tổng.

:::

::: figure fig:ion-lab-table {fig=q1-10-lab-count-table width=0.95}
Bảng cho một tờ. Hàng thứ nhất đã được điền để làm ví dụ, với các con số của hai nửa nguyên tử.
:::

## So sánh

Hãy tự đếm trước. Một chương trình đã đọc mật độ ở giữa mỗi ô vuông và được:

| Hàng | Vành, bohr khối | Hai nửa nguyên tử, ô 1 và ô 2 | Tổng, ô 1 và ô 2 |
| --: | --: | --: | --: |
| 1 | 0,767 | 28,6 và 67,7 | 36,1 và 61,8 |
| 2 | 2,301 | 15,4 và 23,4 | 19,9 và 23,6 |
| 3 | 3,835 | 6,1 và 7,3 | 8,0 và 8,0 |
| 4 | 5,369 | 2,1 và 2,2 | 2,8 và 2,6 |
| 5 | 6,903 | 0,7 và 0,7 | 0,9 và 0,8 |
| 6 | 8,437 | 0,2 và 0,2 | 0,3 và 0,3 |
| 7 | 9,971 | 0,1 và 0,1 | 0,1 và 0,1 |
| tất cả | | 0,505 | 0,569 |

*Phép đếm nói gì.* Chừng 0,51 phần của electron ở giữa hai mặt phẳng với hai nửa nguyên tử, và chừng 0,57 với tổng.

*Nó tốt đến đâu?* Các giá trị đúng là 0,488 và 0,552 (@ex:ion-charge-between). Phép đếm quá cao 0,017 trong cả hai trường hợp. Mật độ cong đi ở bên trong một ô, và điểm giữa của ô không biết điều đó. Nhưng *hiệu số* là 0,064, và nó đúng đến chữ số cuối cùng. Khi hai phép đo có cùng một lỗi, hiệu số của chúng có thể tốt hơn từng phép đo. Khi bạn tự đọc các đường, sai số sẽ thêm vài phần trăm của một electron.

*Hãy nhìn hàng 1.* Ô ở proton (ô 2) có ít hơn trong tổng so với trong hai nửa nguyên tử, còn ô ở chính giữa thì có nhiều hơn. Và hàng nào góp nhiều nhất vào kết quả? Đó là hàng 2 trên cả hai tờ, chứ không phải hàng nằm sát đường thẳng nối hai proton, nơi mật độ cao nhất. Cái vành nằm xa hơn thì dài hơn.

**Làm tiếp.** Hai mặt phẳng cắt không gian thành trong và ngoài. Bạn sẽ đặt ranh giới của "chỗ giữa" ở đâu? Hãy thử một khoảng không gian chỉ rộng một ô ở mỗi bên, rồi so hai tờ lại lần nữa.
