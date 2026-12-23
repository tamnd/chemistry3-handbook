---
title: Những đồng xu đổi bên
source: content/A2-structure-determination-by-spectroscopy/09-vanishing-signal/06-coins-that-change-sides.md
source_hash: 6a6a6d30
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Chúng tôi lập kế hoạch cho bài thực hành này trên giấy và để máy tính tung các đồng xu. Chưa có người nào làm bài này trên bàn bếp. Các thời gian là phỏng đoán của chúng tôi.

Bạn có làm được hai đống nhập thành một, chỉ với đồng xu và bút chì không? Trong @sec:exh-slow-middle-fast, một máy tính đã làm việc đó. Bây giờ bạn vừa là phân tử *vừa* là máy ảnh.

*Dự đoán của bạn.* Một phân tử có hai chỗ, trái và phải. Bạn nhìn nó ở tám thời điểm và ghi lại nó đang ở đâu. Rồi bạn đếm các thời điểm nó ở bên phải. Bạn làm như vậy cho hai mươi phân tử. Số đếm nào hay gặp nhất khi phân tử hầu như không bao giờ đổi chỗ: 0 hoặc 8, hay là 4? Còn khi nó có thể đổi chỗ ở mọi thời điểm? ______

::: lab lab:exh-two-heaps (Hai đống thành một) {kind=home kit=kitchen adult=true materials="coin 4 pieces, paper 3 pieces"}

Bạn cần khoảng 40 phút nếu làm một mình, và ít hơn nếu có hai người. Bạn cần bốn đồng xu, ba tờ giấy và một cây bút chì. Giấy kẻ ô là tốt nhất.

::: safety
- **Trẻ nhỏ:** một đồng xu bị nuốt có thể mắc lại trong họng. Trong phòng không có trẻ dưới sáu tuổi, kể cả để đứng xem. Không cho đồng xu nào vào miệng.
- **Đếm:** có 4 đồng xu. Đếm chúng trước khi bắt đầu và sau lần tung cuối cùng. Đồng nào rơi xuống sàn thì nhặt lên ngay.
- **Ai làm:** bạn đọc dưới 14 tuổi làm bài này khi có một người lớn ở bên cạnh.
- **Tung thế nào:** lắc các đồng xu trong hai bàn tay khép kín rồi thả xuống một chiếc khăn, từ độ cao bằng một bàn tay. Không ai ném đồng xu vào người khác, nên bạn không cần kính bảo hộ.
- **Sau đó:** rửa tay bằng xà phòng. Nhiều người đã chạm vào các đồng xu.
- **Vứt bỏ:** chỉ có giấy, bỏ vào thùng rác giấy. Các đồng xu trở lại ví.
- **Nếu có chuyện không ổn:** nếu có người từng ngậm đồng xu mà không thở được, hoặc thở khó, hãy gọi ngay số cấp cứu của nước bạn. Cũng gọi ngay nếu có người đã nuốt một đồng xu, hoặc có thể đã nuốt. Đừng chờ đến khi có dấu hiệu không ổn, và không gây nôn cho người ấy. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ______
:::

1. Kẻ ba bảng, mỗi bảng 20 hàng và 8 cột. Ghi *chậm*, *vừa* và *nhanh* lên trên các bảng.
2. Mỗi hàng là một phân tử. Cho cột đầu tiên, tung một đồng xu: mặt ngửa là R (bên phải), mặt sấp là L (bên trái).
3. Ở mỗi cột tiếp theo, phân tử có thể đổi bên hoặc ở lại. Trong bảng *chậm*, tung bốn đồng xu. Chỉ khi cả bốn đều ngửa, nó mới đổi bên. Nếu không, viết lại đúng chữ cái cũ.
4. Trong bảng *vừa*, tung hai đồng xu. Nó đổi bên nếu cả hai đều ngửa.
5. Trong bảng *nhanh*, tung một đồng xu. Nó đổi bên nếu đồng xu ngửa.
6. Đếm các chữ R trong mỗi hàng. Bạn được một số từ 0 đến 8.
7. Cho mỗi bảng, vẽ một hàng ô từ 0 đến 8, và đánh một dấu chéo cho mỗi phân tử phía trên con số của nó.

:::

::: figure fig:exh-lab-setup {fig=a2-09-lab-coins-setup width=1}
Bảng với những hàng đầu, các đồng xu cho ba tốc độ, và hàng ô cho các dấu chéo. Phân tử đầu tiên ở bên phải trong ba trên tám thời điểm, nên dấu chéo của nó đứng phía trên số 3.
:::

## So sánh {#sec:exh-two-heaps-compare}

Chúng tôi để máy tính cộng hết mọi lần tung có thể xảy ra. @fig:exh-lab-heaps cho thấy 20 phân tử cho gì, tính trung bình.

::: figure fig:exh-lab-heaps {fig=a2-09-lab-heaps width=1}
Trong 20 phân tử, có bao nhiêu phân tử có số đếm từ 0 đến 8, tính trung bình. Chậm: hai đống ở hai đầu. Vừa: một ngọn đồi phẳng. Nhanh: một đống ở giữa. Số tính.
:::

| Số chữ R | 0, 1, 2 | 3, 4, 5 | 6, 7, 8 |
| --- | --- | --- | --- |
| chậm, đổi bên 1 trong 16 lần | 8,4 | 3,2 | 8,4 |
| vừa, đổi bên 1 trong 4 lần | 5,6 | 8,9 | 5,6 |
| nhanh, đổi bên 1 trong 2 lần | 2,9 | 14,2 | 2,9 |

Table: Kết quả trung bình của 20 phân tử. {#tbl:exh-heaps}

Chỉ với 20 phân tử, các con số của bạn sẽ khác những số này, và lệch ba hay bốn trong một ô của bảng thì không có gì đặc biệt. Muốn có một hình mượt hơn, hãy gộp dấu chéo của nhiều người lại.

Những phân tử *chậm* ở lại một bên suốt thời gian bạn nhìn. Mỗi phân tử là một L rõ ràng hoặc một R rõ ràng, và bạn thấy hai đống. Những phân tử *nhanh* đã ở cả hai bên, và gần như phân tử nào cũng có số đếm gần 4. Không có phân tử nào có chỗ là "4". Chỗ 4 là trung bình, giống như vạch sắc nét duy nhất ở giữa của @fig:exh-five.

*Máy đo có làm việc như thế không?* Ở một điểm thì có: điều đáng kể là số lần đổi chỗ trong thời gian nhìn. Ở một điểm khác thì không. Máy không đếm chữ cái. Nó nghe các sóng, và những sóng đã lệch nhịp nhau cũng có thể xoá nhau đi. Vì vậy hai đống không có đúng hình dạng của các vạch, và bạn không tìm được con số 2,22 bằng đồng xu.

## Thay đổi một điều {#sec:exh-two-heaps-change}

Hãy giữ bốn đồng xu của *chậm*, và nhìn lâu hơn: 24 cột thay cho 8. Hai đống có còn không? Phân tử vẫn chậm như trước, chỉ thời gian chụp của bạn dài hơn. Trên một máy đo thật, điều này giống với thay đổi nào: một nam châm mạnh hơn hay yếu hơn?
