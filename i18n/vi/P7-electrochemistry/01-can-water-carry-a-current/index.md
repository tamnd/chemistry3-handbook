---
title: Nước có dẫn được dòng điện không?
source: content/P7-electrochemistry/01-can-water-carry-a-current/index.md
source_hash: 31d2c791
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:mob-opening-three-boxes {fig=p7-01-opening-three-boxes width=1}
Ba cái hộp không nắp, cùng hai lá kim loại và cùng một điện trở. Chỉ có chất lỏng là khác nhau. Các con số là độ dẫn điện của từng chất lỏng: của nước lấy từ một bảng [@wikipediaelectrolytic2026], của hai chất kia được tính trong chương này.
:::

Nước tinh khiết nhất mà một phòng thí nghiệm làm ra được thì dẫn điện rất kém. Nó chở được ít đến mức người ta dùng dòng điện để thử độ tinh khiết: càng ít điện qua, nước càng sạch. Hãy khuấy một gam muối ăn vào một lít nước ấy. Trông nó vẫn thế, rót ra cũng vẫn thế. Nhưng bây giờ nó chở được nhiều gấp hơn ba mươi nghìn lần.

Thay đổi ấy từ đâu ra? Muối không mang theo mẩu kim loại nào. Không có electron tự do nào đi cùng nó, mà có thì cũng chẳng sống lâu trong nước được. Vậy thứ đi ngang qua cái hộp trong @fig:mob-opening-three-boxes không phải là thứ đi trong sợi dây ở bên ngoài.

Bạn đã biết một phần câu trả lời từ Tập P2. Muối tách ra thành ion, và ion có điện tích (P2, Chương 2). Điện tích chuyển động là dòng điện. Điều đó đúng, nhưng những câu hỏi hay thì vẫn còn nguyên. Một ion đi nhanh đến đâu? Đèn sáng ngay khi bạn đóng công tắc, vậy ion có nhanh bằng đèn không? Ion nhỏ có nhanh hơn ion lớn không? Hai loại ion có chia nhau mỗi bên một nửa công việc không? Và vì sao phần chua của giấm lại chạy nhanh gần gấp năm lần hầu hết các ion khác, dù nó có rất ít?

Tất cả những điều ấy nằm trong một con số mà bạn đo được bằng hai mảnh kim loại và một đồng hồ: điện trở của chất lỏng. Trong chương này bạn sẽ tháo con số ấy ra từng phần. Trước hết bạn chia bỏ kích thước của cái hộp, rồi lượng muối, rồi ion đi cùng cặp. Cái còn lại cuối cùng thuộc về một loại ion và không của ai khác. Nó cho bạn biết tốc độ của ion ấy, kích thước của ion cùng với phần nước mà nó kéo theo, và nó lan ra nhanh đến đâu khi chẳng có dòng điện nào.

Phần còn lại của tập này đứng trên nền đó. Mỗi pin, mỗi bình điện và mỗi vết gỉ đều có một chất lỏng bên trong, và cái gì chất lỏng không chở nổi thì không kim loại nào dùng được.

::: figure fig:mob-two-relays {fig=p7-01-two-relays width=1}
Một mạch kín, ba cách nhìn. Bạn thấy một cái hộp, một sợi dây và một đồng hồ. Trong dây chỉ có electron đi, trong chất lỏng chỉ có ion đi. Các kí hiệu đếm được cùng một điện tích ở cả hai vạch.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói cái gì mang điện tích ở mỗi chỗ của một mạch kín, và chuyện gì xảy ra ở chỗ đổi thứ mang điện;
- đổi điện trở của một chất lỏng thành độ dẫn điện của nó, rồi thành phần của một mol;
- dự đoán một acid yếu sẽ thế nào ở độ loãng mà không ai đạt tới được;
- tính một ion đi nhanh bao nhiêu, nó lớn bao nhiêu khi mang theo nước, và nó lan ra nhanh bao nhiêu;
- nói mỗi ion chở phần nào của dòng điện, và điều đó làm gì với chất lỏng ở hai đầu;
- giải thích bằng một phép cộng vì sao giấm dẫn điện kém còn hydrochloric acid dẫn điện tốt.

## Bạn đã sẵn sàng chưa?

1. Giữa hai đầu một sợi dây có điện áp 0,50 V, và 2,0 mA đi qua nó. Điện trở của dây là bao nhiêu? Tập E1 của Physics 3.0 có định luật này.
2. Acetic acid (ethanoic acid) có hằng số acid $1{,}74\times10^{-5}$. Trong dung dịch 0,10 mol/L có bao nhiêu $\ce{H+}$? Tập P2 tính điều này ở @sec:pro-one-root.
3. Một mol điện tích, chẳng hạn của $\ce{K+}$, được đưa lên cao thêm 0,10 V. Việc ấy tốn bao nhiêu năng lượng?
4. Một viên bi nhỏ rơi trong mật ong với tốc độ không đổi. Những lực nào cân bằng nhau?

Trả lời: 250 ôm; $1{,}3\times10^{-3}$ mol/L; $96{\,}485 \times 0{,}10 = \qty{9.65}{kJ}$; trọng lượng của nó, trừ đi lực đẩy lên của mật ong, và lực cản của mật ong. Ở câu 4, điều đáng nhớ là tốc độ không đổi. Các ion cũng làm đúng như vậy.

## Dự đoán

Bạn có một hộp giấm và đo xem nó dẫn điện tốt đến đâu. Rồi bạn lấy một phần giấm ấy pha với chín phần nước tinh khiết. Trong mỗi lít chất lỏng mới chỉ có một phần mười lượng acid. Nó dẫn điện tốt đến đâu?

- **A.** Bằng một phần mười lúc trước.
- **B.** Bằng khoảng một phần ba lúc trước.
- **C.** Vẫn như trước.

Hãy viết ra chữ cái bạn chọn và một lí do. @ex:mob-vinegar có câu trả lời, và với @lab:mob-far-and-thin bạn có thể hỏi một cái hộp thật.
