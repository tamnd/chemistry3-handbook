---
title: Ai lấy được electron?
source: content/P2-general-chemistry-reactions-and-energy/11-who-takes-the-electron/index.md
source_hash: 51a27134
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:ele-opening {fig=p2-11-opening width=1}
Năm đồng xu, bốn miếng bìa ướt và một chiếc đèn đỏ đang sáng. Mỗi đồng xu bằng kẽm có phủ một lớp đồng, và ở bốn đồng bên dưới, giấy nhám đã mài mất lớp đồng của một mặt. Đây là hình vẽ, không phải ảnh chụp, vẽ theo [@exploratorium2026].
:::

Đây là một trò của một bảo tàng khoa học ở San Francisco [@exploratorium2026]. Cô hướng dẫn lấy năm đồng xu một xu của Mỹ. Bên trong chúng là kẽm, bên ngoài là đồng. Cô đã mài hết lớp đồng ở một mặt của bốn đồng. Bốn miếng bìa vuông nhỏ được vớt ra từ nước muối có pha chút giấm. Cô xếp chồng lên nhau: xu, bìa, xu, bìa, như trong @fig:ele-opening. Rồi hai sợi dây của một chiếc đèn nhỏ màu đỏ chạm vào đỉnh và đáy của chồng xu. Đèn sáng.

Hãy tìm cục pin trong chồng ấy. Những đồng xu đã nằm trong ví bao nhiêu năm và chưa bao giờ thắp sáng thứ gì. Muối và giấm ở trong bếp, còn bìa thì chỉ là bìa. Cô đặt cạnh nhau những thứ chẳng làm gì cả, và giờ có một thứ đang đẩy dòng điện qua đèn.

Bảo tàng cho vài manh mối. Mỗi lớp kẽm, bìa ướt và đồng cho hơn 0,6 vôn một chút. Đèn đỏ cần khoảng 1,7 vôn, nên một hay hai lớp thì đèn vẫn tối. Chồng xu có thể sáng cả ngày, và nó mờ dần khi bìa khô đi. Làm ướt bìa thì nó sáng lại.

Vậy nước có vai trò, và hai kim loại cũng có vai trò. Nhưng mỗi thứ làm việc gì? Cái gì rời khỏi kẽm, và đi đâu? Và vì sao lại là 0,6 vôn? Bạn sẽ không tìm được ở đâu một pin kẽm 600 vôn, dù có làm nó to đến mấy. Có một thứ định ra con số này, và đó không phải là cỡ của đồng xu.

Câu chuyện của chương này có một nhân vật chính, là electron. Có những nguyên tử dễ dàng buông nó ra, có những nguyên tử giữ chặt nó. Khi bạn bắt nó đi đường vòng, qua một sợi dây, thì dọc đường nó làm việc cho bạn. Bạn sẽ học cách đếm những electron mà không ai thấy chúng di chuyển, cách tính sức điện động của một pin từ một cái bảng, và nói được khi nào thì đèn tắt.

## Mục tiêu

Sau chương này bạn có thể:

- cho biết số oxi hoá của mỗi nguyên tử trong một công thức, và nói ai mất electron, ai được electron;
- cân bằng phương trình của một phản ứng như thế từ hai nửa của nó;
- vẽ một pin với mọi thứ di chuyển trong đó, trong dây dẫn và trong chất lỏng;
- tính sức điện động của một pin, và nói nó giảm thế nào trong lúc pin làm việc;
- đổi một sức điện động thành năng lượng Gibbs và thành hằng số cân bằng.

## Bạn đã sẵn sàng chưa?

1. Nguyên tử nào kéo cặp electron chung mạnh hơn, oxygen hay hydrogen? Độ âm điện có trong tập P1, Chương 8.
2. Một phản ứng có $\Delta G = \qty{-212}{kJ/mol}$. Nó có tự xảy ra được không? Dấu này đã có ở Chương 4 của tập này.
3. Trong $\ce{Zn + Cu^2+ -> Zn^2+ + Cu}$, dung dịch có 0,010 mol/L $\ce{Cu^2+}$ và 1,0 mol/L $\ce{Zn^2+}$. Thương số phản ứng $Q_\mathrm{r}$ bằng bao nhiêu? Hai kim loại không có mặt trong đó. Chương 5 cho biết vì sao.
4. Một dòng điện \qty{10}{mA} chạy trong một giờ. Bao nhiêu điện tích đã đi qua?

Các câu trả lời là: oxygen; có; $Q_\mathrm{r} = 1{,}0/0{,}010 = 100$; 36 C.

Nếu câu cuối làm bạn lúng túng thì đây là tất cả kiến thức về điện mà bạn cần. Điện tích đo bằng culông, kí hiệu C. Dòng điện một ampe đưa qua trước mặt bạn một culông mỗi giây, vậy điện tích là cường độ dòng điện nhân với thời gian. Điện áp là năng lượng cho mỗi đơn vị điện tích: khi một culông đi qua đèn ở một vôn, đèn nhận được một jun.

## Dự đoán

Trong chồng xu, giữa kẽm và đồng có miếng bìa ướt. Dòng điện chạy qua đèn, và nó cũng phải chạy qua miếng bìa, nếu không thì điện tích sẽ dồn lại. Cái gì mang điện qua miếng bìa ướt: electron, ion, hay cả hai? Hãy viết câu trả lời cùng một lí do. Cứ nghĩ cho kĩ. Các nhà nghiên cứu đã gặp một câu trả lời sai cho câu hỏi này ở những học sinh cuối cấp [@garnett1992], sau khi các em đã học xong bài về pin. Câu trả lời đúng nằm trong @sec:the-cell.
