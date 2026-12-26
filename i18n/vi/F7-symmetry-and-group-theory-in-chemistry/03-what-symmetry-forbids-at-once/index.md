---
title: Những gì đối xứng cấm ngay lập tức
source: content/F7-symmetry-and-group-theory-in-chemistry/03-what-symmetry-forbids-at-once/index.md
source_hash: 54efd98d
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:fbd-click {fig=f7-03-opening-click-of-a-lighter width=1}
Một cái bật lửa bếp ga, còn nguyên, không tháo. Khi bấm nút, một cái búa nhỏ bên trong đập vào một mẩu gốm, và tia lửa nhảy ra ở đầu bật lửa. Bạn chỉ cần tấm ảnh này: bật lửa không phải là đồ chơi, vì tia lửa của nó đốt cháy khí ga, và chương này không cần ai bấm hay tháo một cái bật lửa nào.
:::

Bật lửa bếp ga kêu "tách" một tiếng, và một tia lửa nhảy ra ở đầu. Bên trong không có pin, cũng không có đá lửa. Ở đó chỉ có một mẩu gốm nhỏ nằm giữa hai miếng kim loại. Nút bấm kéo căng một lò xo rồi thả ra, và một cái búa đập vào mẩu gốm. Trong vài phần triệu giây, giữa hai đầu mẩu gốm có điện áp khoảng 5000 vôn [@jaenicke2020].

Không phải chất rắn nào cũng làm được như vậy. Nếu cú đập ấy rơi vào một tinh thể muối ăn thì không có tia lửa nào, dù đập mạnh đến đâu. Trong muối có điện tích, cả dương lẫn âm, muốn bao nhiêu cũng có. Muối cũng đủ cứng để truyền cú đập đi. Vậy thiếu cái gì? Có thể bạn nghĩ rằng phải có người đo điều này cho từng tinh thể. Hoặc phải có một máy tính lớn tính ra nó.

Không ai phải làm thế. Trong danh sách của muối có một phép nào đó, và một tinh thể có phép ấy thì không có chỗ cho điện áp. Bạn nhìn vào danh sách, nói "không", và bạn đúng với mọi tinh thể muối hoàn hảo, trên cái kệ này hay trên một hành tinh khác. Còn một tinh thể thật, có chỗ hỏng, thì làm gì, bạn sẽ đọc ở @sec:fbd-forbidden-says. Cách nói "không" ấy là món quà đầu tiên của những danh sách mà bạn đã lập ở Chương 2.

Chương này đặt ba câu hỏi cho một danh sách phép. Mỗi câu chỉ mất một phút.

- Hai chất khí ở trong một điện trường. Các phân tử $\ce{NF3}$ xếp hàng lại một chút, còn các phân tử $\ce{BF3}$ thì không. Ô nào cho phép phân tử có hai đầu, một đầu dương và một đầu âm?
- Một chiếc găng tay và ảnh của nó trong gương không khớp lên nhau. Một chiếc tất và ảnh của nó thì khớp. Những phân tử nào là găng tay?
- Thạch anh cho điện áp khi bị ép, còn muối thì không. Những tinh thể nào làm được việc ấy?

::: figure fig:fbd-three-views {fig=f7-03-three-views-quartz width=1}
Thạch anh trong ba góc nhìn. Một cụm tinh thể, một phần nhỏ của cấu trúc nhìn dọc theo trục chính, và danh sách sáu phép của nó. Trong danh sách không có phép nghịch đảo.
:::

Bạn sẽ chờ đến lúc phải tính một điều gì đó. Đấy chính là chỗ khó nhất ở đây, vì chẳng có gì để tính. Một thứ mà phép làm thay đổi thì không thể thuộc về một phân tử mà phép không làm thay đổi. Hãy đọc câu này hai lần. Cả chương được làm từ câu ấy.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhìn ô mà nói được một phân tử có thể có lưỡng cực hay không, và lưỡng cực ấy phải nằm trên đường nào;
- nhìn ô mà nói được một phân tử có khác ảnh của nó trong gương hay không;
- chỉ ra một vật không có gương nào mà vẫn khớp với ảnh của nó trong gương;
- nói những tinh thể nào có thể cho điện áp khi bị ép;
- nói chữ "có thể" không hứa hẹn điều gì.

## Bạn đã sẵn sàng chưa?

1. $\ce{NF3}$, $\ce{BF3}$ và $\ce{CH2Cl2}$ nằm trong những ô nào?
2. Ô $\mathrm{S_4}$ có những phép nào?
3. Moment lưỡng cực là gì, và mũi tên của nó chỉ về phía nào?
4. Phép nghịch đảo làm gì với điểm $(x, y, z)$?

Trả lời: Ở câu 1, đó là $\mathrm{C_{3v}}$, $\mathrm{D_{3h}}$ và $\mathrm{C_{2v}}$ (@sec:knd-path). Ở câu 2, đó là $E$, $S_4$, $C_2$ và $S_4$ làm ba lần (@sec:kal-s4). Ở câu 3, đó là tổng của mọi điện tích nhân với vị trí của chúng, vẽ thành một mũi tên đi từ đầu âm sang đầu dương (@def:sha-dipole). Ở câu 4, điểm ấy đi đến $(-x, -y, -z)$ (@eq:kal-inversion).

## Dự đoán

Một phân tử không có mặt phẳng gương nào. Bạn đã nhìn nó từ mọi phía, và không tìm thấy gương. Nó có bắt buộc phải khác ảnh của nó trong gương không? Hãy viết ra "có" hoặc "không", và bạn chắc chắn đến mức nào. Câu trả lời ở @sec:fbd-four-flaps, và có thể nó không giống câu bạn đã viết.
