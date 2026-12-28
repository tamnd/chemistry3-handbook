---
title: Dòng điện của một lá kim loại
source: content/P7-electrochemistry/09-the-way-to-the-electrode/07-current-of-a-foil.md
source_hash: b54c0f8d
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành với số liệu.** Bạn cần bảng dưới đây và một máy tính bỏ túi, hoặc tệp số liệu và một bảng tính. Chất lỏng của phép đo này là một base mạnh, và hydrogen đi ra khỏi kim loại. Hãy đọc và tính với nó; đừng dựng lại nó.

## Câu hỏi

@sec:way-power đã nhìn một lá kim loại và một chiều. Không có cuốn sách này, bạn có tìm ra điều ấy không? Và một lá chỉ mỏng bằng một nửa thì làm gì?

::: lab lab:way-when-the-law-comes-late (Khi định luật đến muộn) {kind=data data=P7/palladium-step materials=none}

Hai lá palladium được nạp hydrogen, rồi điện áp nhảy xa đến mức hydrogen lại đi ra. Đây là độ lớn của dòng điện, tính bằng miliampe [@guardi2025].

| thời gian, s | 55 µm, ra | 55 µm, vào |
| --- | --- | --- |
| 0,5 | | 2,20 |
| 0,6 | 8,79 | |
| 1,0 | 7,39 | |
| 1,1 | | 1,79 |
| 2,0 | 5,45 | |
| 2,1 | | 1,51 |
| 5,0 | 3,54 | |
| 5,1 | | 1,19 |
| 10 | 2,57 | 0,975 |
| 20 | 1,84 | 0,787 |
| 50 | 0,907 | 0,581 |
| 100 | 0,351 | 0,446 |
| 200 | 0,101 | 0,329 |
| 500 | 0,0166 | 0,214 |

Và lá mỏng hơn, 25 µm, trên đường ra:

| thời gian, s | 0,6 | 1 | 2 | 5 | 10 | 20 | 50 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dòng điện, mA | 5,28 | 4,54 | 3,64 | 2,59 | 1,72 | 0,865 | 0,211 | 0,0461 |

**Việc của bạn.**

1. **Dự đoán.** Lá mỏng có bề dày bằng 25/55 lá dày. So với lá dày, mặt sau của nó được cảm thấy sớm hơn 2,2 lần hay 4,8 lần?
2. Vẽ cả ba hàng số lên giấy có hai trục chia theo luỹ thừa của mười. Bên cạnh chúng, kẻ một đường có độ dốc −0,5.
3. Tính số mũ của thời gian @eq:way-power cho mỗi cặp điểm kề nhau trong mỗi hàng.
4. Trong khoảng nào thì số mũ nằm giữa −0,45 và −0,55? Cuối khoảng ấy muộn hơn đầu khoảng bao nhiêu lần?
5. Tính $I\sqrt t$ cho lá dày trên đường ra. Từ phần phẳng của nó và $Q = \qty{166}{mC}$, tìm $D$ như trong @ex:way-foil-of-55.
6. Số mũ đi qua −1 giữa những lúc nào, với lá dày và với lá mỏng? So sánh với dự đoán của bạn.
7. Nhìn cột "vào". Một người bạn nói: "Cuối cùng nó là −0,47, vậy rốt cuộc việc tự đi quyết định." Hãy trả lời bạn ấy bằng một con số.

:::

Bạn hãy tự làm trước đã. Phần còn lại của trang có kết quả của chúng tôi.

## So sánh

**Các số mũ.**

| từ | 0,6 | 1 | 2 | 5 | 10 | 20 | 50 | 100 | 200 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| đến | 1 | 2 | 5 | 10 | 20 | 50 | 100 | 200 | 500 |
| 55 µm, ra | −0,34 | −0,44 | −0,47 | −0,46 | −0,48 | −0,77 | −1,38 | −1,80 | −1,96 |
| 25 µm, ra | −0,30 | −0,32 | −0,37 | −0,59 | −0,99 | −1,53 | −2,20 | | |
| 55 µm, vào | −0,26 | −0,26 | −0,27 | −0,29 | −0,31 | −0,33 | −0,38 | −0,44 | −0,47 |

Hai thời điểm đầu của hàng "vào" là 0,5 và 1,1 s. Số của bạn có thể lệch 0,01 hay 0,02, vì bảng đã làm tròn.

**Khoảng của căn bậc hai.** Với lá dày, nó đi từ 2 đến 20 s, tức là dài gấp mười. Ít nhất cũng nên đòi chừng ấy. Lá mỏng *không* có khoảng nào như thế. Khúc đầu của nó chưa xong thì khúc cuối đã bắt đầu.

**Hệ số khuếch tán.** Đến 20 s, $I\sqrt t$ lần lượt là 6,8; 7,4; 7,7; 7,9; 8,1 và 8,2, sau đó là 6,4. Với 8,1, ta được $D = \qty{2.3e-11}{m^2/s}$. Với 7,7 thì sẽ là 2,0. Vậy riêng việc chọn khoảng đã làm lệch hơn mười phần trăm, và mọi chữ số sau chữ số đầu đều yếu.

**Mỏng và dày.** Số mũ đi qua −1 ở khoảng 43 s với lá dày và ở khoảng 14 s với lá mỏng. Đó là một thừa số 3. Nếu chỉ có việc tự đi, thời gian đi theo bình phương bề dày và đòi 4,8. Một bề mặt phát các nguyên tử ra với mức dễ dàng không đổi thì chỉ đòi 2,2: nửa kho thì cạn trong nửa thời gian. Hai lá này nằm ở giữa. Điều đó phù hợp với việc tự đi có thêm một lần đợi ở cửa. Nó không chứng minh điều ấy, vì hai lá không được nạp đến cùng một mức.

**Đường vào.** Với lá dày, $L^2/D$ khoảng 130 s. Nếu chỉ là tự đi vào, thì đến 200 s mọi việc đã xong, và dòng điện sẽ giảm nhanh hơn bất cứ căn nào. Người bạn có độ dốc đúng, nhưng sai thời điểm (@rem:way-right-slope).

## Ta chắc đến đâu?

- Tệp số liệu cứ 0,2 s có một hàng, và khoảnh khắc của bước nhảy nằm đâu đó giữa hai hàng. Ở 0,6 s, điều này có thể làm số mũ đầu tiên lệch vài phần trăm đơn vị. Sau 5 s thì nó không còn đáng kể.
- Từ 6 đến 10 phần trăm điện tích đã đi vào không đi ra. Một phần của nó rơi vào 0,2 s đầu, chỗ không có hàng nào. Một phần có thể đã tạo khí, hoặc đã sang cho oxygen từ không khí.
- Thư mục còn có thêm các lần đo khác: hai lần cho lá dày và ba lần cho lá mỏng. Ở lần thứ hai của lá dày, số mũ từ 2 đến 20 s là −0,41 đến −0,45. Một lần đo không ai chọn trước là vị trọng tài tốt hơn. Chúng tôi trình bày lần đầu, như các tác giả, và nói rõ với bạn như thế.
- Chúng tôi đọc tệp bằng một chương trình. Chưa có người nào so bảng của chúng tôi với tệp.

## Thay đổi một điều

- Lấy lần đo thứ hai của lá dày trong thư mục và làm các bước 3 đến 5 với nó. $D$ dịch đi bao xa?
- Dời mọi thời điểm của lá dày đi −0,2 s, rồi +0,2 s. Những số mũ nào cảm thấy điều đó?
- Vẽ điện tích đã đi ra theo căn bậc hai của thời gian. Phần thẳng của nó có dài hơn phần thẳng của dòng điện không?

**Đáp án của chúng tôi cho câu đầu.** $I\sqrt t$ leo từ 8,3 ở 2 s lên 9,8 ở 20 s, và 202 mC đã đi ra. Từ đó $D$ nằm giữa 1,6 và 2,2 × 10⁻¹¹ m²/s. Ở lần này khoảng của căn bậc hai tệ hơn, và con số cũng vậy.
