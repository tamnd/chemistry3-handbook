---
title: β là gì?
source: content/Q1-quantum-chemistry/12-huckel-theory/08-what-is-beta.md
source_hash: 9662a01b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần một máy tính bỏ túi. Một chương trình đã lấy các con số từ những trang của WebBook và làm các phép tính. Chưa có người nào làm bài thực hành này cho chúng tôi.

## Câu hỏi

Ba phân tử có đám mây thấp hơn các liên kết đôi riêng rẽ. Nếu mô hình tốt, cả ba phải cho cùng một $\beta$. Chúng có làm thế không?

::: lab lab:huc-what-is-beta (Một chữ cái từ ba nhiệt) {kind=data data=heats-of-hydrogenation}

**Các con số.** Nhiệt tạo thành của các chất khí ở 25 °C, tính bằng kJ/mol [@linstrom2026]. Sai số là sai số mà WebBook in ra.

| Phân tử | Nhiệt tạo thành | Sai số |
| ------------------------ | --------- | ------ |
| benzene, $\ce{C6H6}$ | 82,9 | 0,9 |
| cyclohexa-1,3-diene, $\ce{C6H8}$ | 104,58 | 0,63 |
| cyclohexene, $\ce{C6H10}$ | −4,32 | 0,98 |
| cyclohexane, $\ce{C6H12}$ | −123,1 | 0,79 |
| buta-1,3-diene, $\ce{C4H6}$ | 108,8 | 0,79 |
| but-1-ene, $\ce{C4H8}$ | −0,63 | 0,79 |
| butane, $\ce{C4H10}$ | −127,1 | 0,67 |

**Việc của bạn.**

1. **Đoán trước đã.** Trong ba phân tử benzene, cyclohexadiene và butadiene, phân tử nào được lợi nhiều nhất? Hãy xếp chúng theo thứ tự.
2. **Các chặng.** Bản thân hydrogen có nhiệt tạo thành bằng không. Vậy nhiệt toả ra khi thêm hydrogen bằng nhiệt tạo thành của chất đầu trừ đi nhiệt tạo thành của chất cuối. Hãy tính nhiệt ấy cho đường đi của benzene, của cyclohexadiene và của cyclohexene đến cyclohexane, và cho đường đi của butadiene và của but-1-ene đến butane.
3. **Các phần lợi.** Bạn sẽ chờ đợi bao nhiêu với ba hoặc hai liên kết đôi không để ý gì đến nhau? Hãy lấy số ấy trừ đi nhiệt mà bạn tìm được.
4. **Chữ cái.** Mô hình cho $2\beta$ với benzene và $0{,}472\beta$ với mỗi phân tử có hai liên kết đôi. Hãy tính ba giá trị của $\beta$.
5. **Các sai số.** Hãy cộng các sai số trên đường đến phần lợi của butadiene, như thể lần nào điều xấu nhất cũng xảy ra. Các sai số có giải thích được chỗ khác nhau giữa các giá trị của bạn không?
6. **Lời phán xét của bạn.** Hãy viết ba câu. Chữ cái ấy đang giấu điều gì? Tiếp theo bạn sẽ hỏi phân tử nào?

:::

## So sánh

Hãy làm phần của bạn trước. @fig:huc-data-lab-steps có các chặng.

::: figure fig:huc-data-lab-steps {fig=q1-12-data-lab-steps width=1}
Năm nhiệt hydrogen hoá, mỗi nhiệt đứng cạnh nhiệt mà các liên kết đôi riêng rẽ sẽ cho. Khoảng trống ở trên cùng là phần lợi.
:::

- **Các chặng.** Benzene 206,0; cyclohexadiene 227,7; cyclohexene 118,8; butadiene 235,9 và but-1-ene 126,5 kJ/mol. Bạn có thấy không? Benzene với *ba* liên kết đôi cho ít nhiệt hơn cyclohexadiene với *hai*. Đưa phân tử hydrogen đầu tiên vào benzene thì tốn năng lượng.
- **Các phần lợi.** Benzene 150,3; cyclohexadiene 9,9; butadiene 17,0 kJ/mol.
- **Chữ cái.** 75, 21 và 36 kJ/mol.
- **Các sai số.** Với butadiene, phần lợi là $2 \cdot H(\text{but-1-ene}) - H(\text{butadiene}) - H(\text{butane})$, trong đó $H$ là nhiệt tạo thành. Trường hợp xấu nhất là $2 \cdot 0{,}79 + 0{,}79 + 0{,}67 = 3{,}0$ kJ/mol. Như thế $\beta$ xê dịch giữa 30 và 43 kJ/mol. Nó không lên đến 75.

**Các số liệu loại trừ điều gì.** Rằng có một $\beta$ duy nhất cho nhiệt của mọi phân tử, với các quy tắc đơn giản của chương này.

**Các số liệu không nói được gì.** Chúng không nói thứ *nào* trong những thứ đã bỏ đi là có lỗi. Có thể nêu tên hai kẻ bị tình nghi. Trong benzene mọi liên kết dài bằng nhau, còn trong chất đem ra so sánh thì không. Và bốn nguyên tử carbon mang các liên kết đôi của cyclohexadiene không phẳng mà vặn đi 18 độ [@nistgeometry2022], nên các hàm của chúng không đứng cạnh nhau được tốt như có thể. Như vậy đã đủ chưa thì bảy con số này không nói.

Bạn sẽ đo gì tiếp theo? Một phân tử có nhiều vòng hơn. Naphthalene có nhiệt tạo thành $150 \pm 10$ kJ/mol, và trans-decalin, cũng là cái khung ấy với đầy đủ hydrogen, có −182,2 kJ/mol. Mô hình cho naphthalene $3{,}683\beta$. Hãy thử làm trước khi đọc tiếp.

Kết quả là 262 kJ/mol và $\beta$ = 71 kJ/mol, với sai số chừng 3. Con số này gần với 75 của benzene. Vậy chữ cái ấy không vô dụng. Nó tốt *bên trong* một họ phân tử.
