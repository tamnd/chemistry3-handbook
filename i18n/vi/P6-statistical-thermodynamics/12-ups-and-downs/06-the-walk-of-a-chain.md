---
title: Đường đi của một chuỗi
source: content/P6-statistical-thermodynamics/12-ups-and-downs/06-the-walk-of-a-chain.md
source_hash: 63b1b67b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Các con số dưới đây lấy từ một phép đếm và từ các chữ số ngẫu nhiên của một chương trình. Nếu bạn làm bài này, hãy cho chúng tôi biết bảng của bạn ra sao.

Bạn đã đọc rằng 16 mắt xích chỉ đi xa được 4 mắt xích. Bây giờ hãy tự làm ra những chuỗi như thế. Bài thực hành này tốn hai tờ giấy và khoảng 40 phút, theo ước tính của chúng tôi.

::: lab lab:ups-walk-of-a-chain (Ba mươi chuỗi, mỗi chuỗi mười sáu mắt xích) {kind=home kit=kitchen materials="paper 2 piece, coin 1 piece"}

Bạn cần giấy kẻ ô, một cây bút chì và một đồng xu. Bạn làm được cả bài mà không cần đồng xu, với các chữ số in sẵn ở @sec:ups-lab-digits.

::: safety {}

- **Trẻ nhỏ và vật nuôi:** chỉ làm bài này khi trong phòng không có trẻ dưới sáu tuổi và không có con vật nào. Trẻ nhỏ có thể bị hóc vì một đồng xu. Làm xong thì cất đồng xu đi.
- **Cái bàn:** tung đồng xu thấp thôi, ở phía trên bàn, đừng tung phía trên người khác hay đồ thuỷ tinh. Nếu nó rơi xuống sàn thì nhặt lên ngay.
- **Tay sạch:** một đồng xu đã qua tay nhiều người. Hãy rửa tay trước khi ăn.
- **Mắt:** ở đây không cần kính bảo hộ, vì không có gì bắn hay văng nhanh.
- **Bỏ đi:** bỏ giấy vào thùng rác, hoặc vào chỗ gom giấy vụn.
- **Khi cần giúp đỡ:** có người bị hóc hoặc không thở được thì gọi số cấp cứu ngay. **Nếu có chuyện không ổn, hãy gọi trung tâm chống độc hoặc số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Ghi số vào đây trước khi bắt đầu: ____________.

:::

1. Hãy viết ra hai dự đoán. Trong 30 chuỗi, bao nhiêu chuỗi kết thúc đúng ở chỗ bắt đầu? Bao nhiêu chuỗi kết thúc cách đó 8 mắt xích hoặc xa hơn?
2. Đánh dấu điểm đầu ở giữa tờ giấy. Mỗi ô là một mắt xích. Tung đồng xu: mặt ngửa là một ô sang phải, mặt sấp là một ô sang trái. Sau mỗi lần tung, xuống một dòng, như trong @fig:ups-lab-sheet.
3. Sau 16 lần tung, ghi lại vị trí của đầu cuối, ví dụ −2 hoặc +6. Nó luôn là một số chẵn.
4. Làm mười chuỗi bằng đồng xu. Đó là 160 lần tung. Lấy 20 chuỗi còn lại từ các chữ số in sẵn, dòng 11 đến dòng 30.
5. Bình phương từng vị trí trong 30 vị trí, rồi lấy trung bình của các bình phương.
6. Vẽ cho mỗi chuỗi một dấu chéo ở phía trên vị trí của nó.

:::

::: figure fig:ups-lab-sheet {fig=p6-12-lab-sheet-chain width=1}
Tờ ghi cho bài thực hành, với chuỗi thứ nhất của các chữ số in sẵn. Đầu cuối của nó nằm cách điểm đầu hai ô về bên trái.
:::

## Không cần đồng xu {#sec:ups-lab-digits}

Mỗi dòng có 16 chữ số ngẫu nhiên. Chữ số chẵn (0, 2, 4, 6, 8) là một mắt xích sang phải, chữ số lẻ là một mắt xích sang trái. Các chữ số do một chương trình làm ra, với số khởi đầu cố định là 12.

| Chuỗi | Các chữ số | Chuỗi | Các chữ số | Chuỗi | Các chữ số |
| --: | :------------- | --: | :------------- | --: | :------------- |
| 1 | 62990111 53429661 | 11 | 10466346 70681627 | 21 | 50368523 24908408 |
| 2 | 18387045 41723424 | 12 | 26247119 71554141 | 22 | 10963642 02114503 |
| 3 | 84792251 66694998 | 13 | 66487497 28452772 | 23 | 81827269 56847445 |
| 4 | 30893618 84729786 | 14 | 41113030 67391017 | 24 | 99230081 50829612 |
| 5 | 07728137 70295136 | 15 | 67269414 06528751 | 25 | 48194158 36196117 |
| 6 | 04236197 69078657 | 16 | 20194071 60705149 | 26 | 53817299 54542808 |
| 7 | 75557982 82699974 | 17 | 66942088 54287560 | 27 | 58800936 29183858 |
| 8 | 18875930 98659496 | 18 | 90175231 74425237 | 28 | 36317670 93520208 |
| 9 | 96346219 78419417 | 19 | 24392072 18742734 | 29 | 68994677 51630704 |
| 10 | 38691298 96908201 | 20 | 84583355 25802082 | 30 | 84975218 87607479 |

## So sánh {#sec:ups-lab-compare}

Phép đếm nói trước phải dự đoán điều gì. Trung bình của các bình phương với 16 mắt xích là 16, và với 30 chuỗi thì nó lệch chừng 4. Trong 100 lần làm, 96 lần nó nằm từ 8 đến 24.

| 30 chuỗi | Dự đoán | Các chữ số | Của bạn |
| ------------------------------ | ---------- | ---------- | ---------- |
| kết thúc ở chỗ bắt đầu | 6 trong 30 | 6 | |
| kết thúc trong vòng 4 mắt xích | 24 trong 30 | 26 | |
| kết thúc cách 8 mắt xích hoặc xa hơn | 2 trong 30 | 1 | |
| trung bình của các bình phương | 16 ± 4 | 11,6 | |
| căn bậc hai của nó, tính bằng mắt xích | 4 | 3,4 | |

Các chữ số cho 11,6, thấp hơn một lần độ phân tán. Chúng tôi không đi tìm những chữ số đẹp hơn. Một danh sách khớp quá đẹp mới là danh sách đáng ngờ.

Nếu con số của bạn trên 28 hoặc dưới 4 thì trước hết hãy xem lại đồng xu. Một đồng xu ưa mặt ngửa sẽ đẩy mọi đầu cuối về một phía. Khi ấy trung bình của các *vị trí* không gần số không, và bạn nhìn thấy điều đó ở các dấu chéo của mình.

## Thay đổi một điều {#sec:ups-lab-change}

Hãy làm theo hai hướng. Với mỗi mắt xích, tung đồng xu hai lần, hoặc lấy hai dòng chữ số. Lần thứ nhất nói sang phải hay sang trái, lần thứ hai nói lên hay xuống. Vậy một mắt xích đi theo đường chéo của một ô. Lấy chuỗi 1 với chuỗi 16, chuỗi 2 với chuỗi 17, và cứ thế tiếp cho đến chuỗi 15 với chuỗi 30. Bạn dự đoán trung bình của bình phương khoảng cách là bao nhiêu? Hãy viết ra trước đã.

Hai hướng không biết đến nhau, và các bình phương cộng lại: 16 + 16 = 32. Các chữ số cho 23,2 với 15 chuỗi, và ở đây con số lệch chừng 8. Bây giờ một mắt xích dài $\sqrt2$, và $Nb^2 = 16\times2$ cũng là 32. Định luật không bận tâm các mắt xích chỉ được về bao nhiêu hướng.
