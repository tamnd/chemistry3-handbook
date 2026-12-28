---
title: "Thực hành dữ liệu: đọc các loại nguy hại"
source: content/T3-green-chemistry/02-hazard-and-exposure/07-read-the-classes.md
source_hash: 7ea521bd
translator: agent:vi-2026-12
reviewed_by: ""
---

Liên minh châu Âu giữ một danh sách các chất với những loại nguy hại chính thức của chúng. Mỗi dòng trong đó do những người có dữ liệu trên bàn quyết định. Một dòng như thế cho bạn biết gì, và đến chỗ nào thì nó im lặng?

**Chưa có người nào làm thử.** Bài thực hành này cần giấy và bút chì, và không ai mở cái chai nào. Chưa có lớp học nào thử nó.

::: lab lab:hzx-read-the-classes (Bảy dung môi, từng dòng một) {kind=data data=F2/ghs-registry}
**Câu hỏi.** Các loại nguy hại chính thức có cho bạn biết dung môi nào chạm đến bạn trước không?

**Dữ liệu.** Bảng có bảy dung môi nằm trong danh sách của quy định châu Âu [@clp2026, Annex VI]. Bên cạnh chúng là nhiệt độ sôi và áp suất hơi ở 20 °C [@pubchem2026]. Chúng tôi đã chép tay cả hai cho F2, và chúng nằm trong các thư mục `data/F2/ghs-registry` và `data/F2/solvent-table`. Các câu đã được rút ngắn. Hai loại câu bổ sung, bắt đầu bằng EUH, thì được bỏ ra.

| Dung môi | Sôi ở, °C | kPa ở 20 °C | Các loại nguy hại chính thức nói gì |
| ----------- | ----: | ----: | --------------------------------------------- |
| diethyl ether | 35 | 58,6 | cực kì dễ cháy; có hại nếu nuốt phải; gây chóng mặt |
| dichloromethane | 40 | 47,4 | nghi ngờ gây ung thư |
| acetone | 56 | 24 | dễ cháy; gây kích ứng mắt; gây chóng mặt |
| methanol | 65 | 12,9 | dễ cháy; độc qua miệng, qua da và khi hít phải; gây tổn thương các cơ quan |
| hexane | 69 | 17 | dễ cháy; có thể gây chết người nếu nuốt phải và đi vào phổi; gây kích ứng da; gây chóng mặt; nghi ngờ ảnh hưởng đến khả năng sinh sản; gây tổn thương các cơ quan khi phơi nhiễm lâu dài; có hại cho sinh vật trong nước và để lại ảnh hưởng lâu dài |
| ethyl acetate | 77 | 10 | dễ cháy; gây kích ứng mắt; gây chóng mặt |
| ethanol | 78 | 5,8 | dễ cháy |

**An toàn.** Đây là công việc với một cái bảng. Những cái chai mang các tên này vẫn đóng kín và ở nguyên chỗ của chúng.

**Cách làm.**

1. Đọc cột cuối từng chữ một. Những chữ nào nói về một tính chất, và những chữ nào nói về một tình huống?
2. Với mỗi dung môi, đánh dấu cánh cửa mà các câu của nó gọi tên: hơi thở, da, miệng, mắt. Vài câu không gọi tên cánh cửa nào.
3. Tính xem ngay trên mặt mỗi chất lỏng, hơi chiếm bao nhiêu phần của không khí. Không khí có 101 kPa.
4. Xếp bảy chất theo kết quả của bước 3. Có giống thứ tự theo nhiệt độ sôi không?
5. Hai chất nào có dòng chữ ngắn nhất? Chúng đứng ở đâu trong thứ tự của bước 4?
6. Với mỗi chất trong hai chất ấy, viết một câu: nó đi lối nào trước, và bạn phải tra gì trước khi đưa nó vào một căn phòng?

**Bạn ghi lại gì.** Bảy tỉ lệ, một thứ tự, hai câu.
:::

## Danh sách nói gì {#sec:hzx-lab-classes}

Hãy che phần này cho đến khi bạn có hai câu của mình.

*Bước 1.* Tất cả đều là tính chất. "Khi phơi nhiễm lâu dài" nghe như một câu chuyện, nhưng nó vẫn có nghĩa là *bất cứ* sự phơi nhiễm lâu dài nào, của bất cứ ai. Danh sách chưa bao giờ nghe nói đến căn phòng của bạn.

*Bước 2.* Chóng mặt có nghĩa là qua hơi thở. "Độc qua miệng, qua da và khi hít phải" gọi tên ba cánh cửa cùng một lúc, và trong bảy chất chỉ methanol có câu ấy. "Nghi ngờ gây ung thư" thì trong danh sách này không gọi tên cánh cửa nào.

*Bước 3.* Các tỉ lệ là 58; 47; 24; 13; 17; 10 và 6 phần trăm.

*Bước 4.* Gần giống. Methanol sôi thấp hơn hexane bốn độ, vậy mà ở 20 °C nó bay lên ít hơn. Nhiệt độ sôi là một phỏng đoán đầu tiên tốt, và chỉ thế thôi.

*Bước 5.* Dichloromethane và ethanol mỗi chất chỉ có một câu. Ethanol đứng cuối thứ tự. Dichloromethane đứng thứ hai: gần một nửa không khí ngay trên mặt nó là hơi.

*Bước 6.* Ví dụ: "Dichloromethane bay ngay vào không khí, và nó làm thế mà không có hình ngọn lửa nào cảnh báo tôi. Tôi cần biết giới hạn của nó và số lần thay không khí trong phòng." Và: "Ethanol bay chậm hơn, và trong một căn phòng, mối nguy của nó trước hết là cháy."

Vậy dòng chữ ngắn không có nghĩa là mối nguy hiểm nhỏ, và càng không có nghĩa là sự phơi nhiễm nhỏ. Còn một điều dễ bỏ sót. Danh sách ghi những loại nguy hại mà nhà cung cấp phải in ra *ít nhất*. Một loại không có mặt ở đó có thể vì chất ấy đã được thử và thấy vô hại, hoặc vì chưa ai quyết định về nó. Danh sách không nói là trường hợp nào.

Với cái bảng này, bạn không xếp được bảy chất theo mức nguy hiểm. Còn thiếu các giới hạn. Chúng nằm trong những danh sách khác, mỗi danh sách có một nước và một năm, và bây giờ bạn biết cách dùng chúng.
