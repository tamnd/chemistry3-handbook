---
title: Hai pha trong một bồn
source: content/T1-chemical-engineering-principles/07-two-phases-in-one-tank/index.md
source_hash: 2ea43ed0
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:fls-opening-two-tents {fig=t1-07-opening-two-tents width=1}
Một cái bếp, hai chuyến đi. Bên trái là một buổi tối mùa hè, bên phải là một buổi sáng mùa đông. Bếp đặt ngoài trời, cách xa lều. Đây là hình vẽ.
:::

Tháng Tám, bạn nấu súp trước lều, và cái bếp cứ xì đều cho đến khi súp chín. Tháng Giêng, bạn mang theo đúng bình gas ấy. Nó còn đầy một nửa, cầm lên bạn thấy chất lỏng sóng sánh bên trong. Sáng đầu tiên trời −10 °C, và ngọn lửa nhỏ xíu, vàng vọt. Rồi nó tắt. Bình gas thứ hai trong ba lô cũng còn đầy một nửa. Nó nặng đúng bằng bình kia, vậy mà với nó thì bếp cháy (@fig:fls-opening-two-tents).

Gas trong bình thứ nhất làm sao vậy? Nó không đông lại. Nó không rò mất. Nó còn nhiều bằng gas trong bình kia. Thế mà nó không chịu ra.

"Vì trời lạnh quá." Đúng, nhưng cả hai bình đều nằm trong cùng một đám tuyết. Có cái gì đó bên trong *khác nhau*, và không cái cân nào cho thấy. Chương này giúp bạn tìm ra đó là cái gì. Bạn chỉ cần một phép cân bằng và hai con số trong bảng.

> **Đừng bao giờ làm ấm một bình gas.** Không dùng lửa, không dùng nước nóng, không dùng bếp thứ hai, không dùng máy sưởi trên ô tô. Áp suất bên trong tăng lên, và bình có thể nổ [@primussafety2015]. Cũng không được đặt bếp trong lều hay trong ô tô, vì bếp sinh ra carbon monoxide, một chất khí không ai nhìn thấy hay ngửi thấy được [@nhscarbonmonoxide2025]. Cách đối phó với buổi sáng lạnh là một hỗn hợp khác, chọn sẵn từ ở nhà.

Bình gas là một cái bồn nhỏ, dưới đáy là chất lỏng, phía trên là khí. Ở nhà máy lọc dầu, cái bồn ấy cao bằng một ngôi nhà. Ở nhà máy làm nước ngọt từ nước biển, nó dài bằng một đoàn tàu. Lần nào câu hỏi cũng thế: hai lớp nằm trong một bồn, vậy lớp nào chứa những gì?

::: figure fig:fls-three-views-cartridge {fig=t1-07-three-views-cartridge width=1}
Một bình gas nhìn theo ba cách: vật bạn cầm trên tay, việc các phân tử làm, và hình vẽ có một điểm mà đến cuối mục thứ ba bạn sẽ đọc được.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- nói trong hai chất, chất nào có nhiều hơn trong hơi và chất nào có nhiều hơn trong chất lỏng;
- tìm áp suất mà ở đó một hỗn hợp sinh ra bọt hơi đầu tiên, và áp suất mà ở đó giọt cuối cùng biến mất;
- tách một dòng nguyên liệu thành hơi và chất lỏng bằng một phép cân bằng và hai tỉ số;
- nói điều gì xảy ra trong một bình gas được dùng dần giữa trời lạnh;
- dùng cùng một hình vẽ ấy cho nước muối đang sôi và cho nước biển đang đóng băng.

## Bạn đã sẵn sàng chưa?

1. Một cái hộp có một dòng nguyên liệu 100 mol/s và hai dòng đi ra. Một dòng là 40 mol/s. Dòng kia là bao nhiêu?
2. Nước tinh khiết đứng trong một chai kín ở 70 °C, phía trên không có gì ngoài hơi của chính nó. Áp kế chỉ bao nhiêu?
3. Một chất lỏng có 3 mol propane và 7 mol butane. Phần mol của propane là bao nhiêu?
4. Một chất khí có áp suất tổng cộng 4 bar, và ba phần tư số phân tử của nó là propane. Phần áp suất của propane là bao nhiêu?

Đây là các câu trả lời. Câu 1: 60 mol/s, nếu bên trong không có gì thay đổi và không có phản ứng nào (Chương 3). Câu 2: 31,2 kPa, tức là áp suất hơi của nước ở 70 °C, chai to hay nhỏ cũng vậy (Chương 6). Câu 3: 0,30 (Chương 2). Câu 4: 3 bar, vì trong một chất khí loãng, mỗi chất góp đúng phần của mình vào áp suất.

> **Áp suất hơi.** Ở mỗi nhiệt độ, một chất lỏng tinh khiết và hơi của nó cân bằng với nhau tại một áp suất. Kí hiệu của áp suất ấy là $p^*$. Khi áp suất đè lên chất lỏng thấp hơn $p^*$, chất lỏng sôi.

> **Ba chữ cái cho một ý.** Trong tất cả các phân tử, phần thuộc loại J được kí hiệu là $x_\mathrm{J}$ nếu ở trong chất lỏng và $y_\mathrm{J}$ nếu ở trong hơi. Chương này thêm một chữ thứ ba: $z_\mathrm{J}$ là phần của J trong *nguyên liệu*, trước khi ai đó hỏi bao nhiêu nguyên liệu là chất lỏng.

## Dự đoán

Chất lỏng trong một bình gas có 30 phần trăm propane và 70 phần trăm butane. Người ta lấy khí ra ở phía trên, thật chậm, cho đến khi chỉ còn một phần mười chất lỏng. Một phần mười cuối cùng này nhiều propane hơn chất lỏng ban đầu, bằng nó, hay ít hơn? Hãy viết câu trả lời của bạn và một lí do. Lời giải nằm ở @ex:fls-cold-cartridge.
