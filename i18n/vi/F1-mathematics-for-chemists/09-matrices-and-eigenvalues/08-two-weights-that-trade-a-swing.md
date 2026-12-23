---
title: Hai vật nặng trao dao động cho nhau
source: content/F1-mathematics-for-chemists/09-matrices-and-eigenvalues/08-two-weights-that-trade-a-swing.md
source_hash: d5f4d184
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Mọi con số dưới đây là số tính ra. Chưa ai làm thí nghiệm này cho chúng tôi.

## Câu hỏi

Trong @sec:eig-beats, một con lắc trao hết chuyển động của mình cho con kia rồi nhận lại. Ta đã nói rằng đó là tổng của hai dao động đều đặn. Nếu đúng thế, bạn có thể đo hai dao động đều đặn ấy trước, từng dao động một. Rồi bạn nói được sự trao đổi kéo dài bao lâu, *trước khi* nhìn thấy nó. Bạn làm được không?

::: lab lab:eig-pendulums (Hai vật nặng trao dao động cho nhau) {kind=home kit=kitchen materials="coin 20 pieces, paper-bag 2 pieces"}

Hãy dành sáu mươi phút. Bạn cần hai cái ghế có lưng thẳng, bốn cuốn sách nặng, 3,5 m dây mềm và một cái kéo. Để làm vật nặng, bạn cần hai mươi đồng xu giống nhau, hai túi giấy nhỏ và băng dính. Dụng cụ đo là một cây thước, một cây bút, giấy và một chiếc điện thoại làm đồng hồ.

::: safety

- **Vấp ngã:** sợi dây căng giữa hai cái ghế, và trong phòng tối thì không ai thấy nó. Hãy chọn chỗ không có người đi qua, và vắt một miếng vải sáng màu lên dây ở cạnh mỗi ghế. Khi dây còn treo thì không ai rời khỏi phòng. Nếu phải đi, hãy tháo dây xuống trước. Làm xong thì tháo hết xuống.
- **Ghế:** hai cuốn sách ở giữa mỗi mặt ghế giữ cho ghế không đổ. Trong lúc làm thí nghiệm, không ai ngồi, đứng hay trèo lên ghế. Chỉ buộc dây vào ghế, không buộc vào đèn, kệ hay cửa.
- **Vật nặng:** mỗi túi mười đồng xu là đủ. Dán kín miệng túi bằng băng dính. Túi phải là túi giấy, vì túi nhựa trùm lên mặt thì làm ngạt thở. Đừng dùng thuỷ tinh, cũng đừng dùng vật gì cứng hay nặng, và chỉ cho túi dao động ra mỗi phía 8 cm, không hơn. Giữ mặt bạn ở phía trên sợi dây và xa hai cái túi.
- **Trẻ em và động vật:** dây, túi nhỏ và đồng xu đều nguy hiểm cho trẻ nhỏ, vì các em có thể bị hóc hoặc bị dây quấn vào cổ. Trẻ dưới sáu tuổi và thú nuôi phải ở ngoài phòng, và làm xong thì cất ngay mọi thứ về chỗ cũ.
- **Đồng xu:** đếm trước và sau khi làm. Phải có lại đủ cả 20 đồng. Không ai cho đồng xu vào miệng. Làm xong thì rửa tay, vì nhiều người đã cầm những đồng xu ấy.
- **Kéo:** ngồi xuống khi cắt, và giữ mũi kéo xa mình, xa người khác. Trẻ nhỏ hơn chỉ cắt khi có người lớn ngồi bên cạnh.
- **Mắt:** dây mềm treo một cái túi nhẹ thì không đứt bật ra, nên bài này không cần kính bảo hộ. Dây chun hay dây kim loại có thể bật vào mắt. Đừng dùng thứ nào trong hai thứ ấy.
- **Đổ bỏ:** dây bỏ vào thùng rác, còn túi giấy cho vào thùng giấy loại.
- **Nếu có chuyện không ổn:** nếu có người nuốt phải đồng xu hoặc không thở được, hãy gọi ngay số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Đừng làm cho người ấy nôn ra. Ghi số của nước bạn vào đây trước khi bắt đầu: ______.

:::

**Việc của bạn.**

1. *Dây ngang.* Đặt hai ghế quay lưng vào nhau, cách nhau 1,2 m, mỗi mặt ghế hai cuốn sách. Buộc một sợi dây từ lưng ghế này sang lưng ghế kia, hai đầu cao bằng nhau. Dây phải chùng.
2. *Hai cái túi.* Cho mười đồng xu vào mỗi túi rồi dán kín. Cắt hai dây treo từ cùng loại dây ấy, mỗi dây 70 cm, và buộc vào mỗi túi một dây.
3. *Hai dây treo.* Buộc hai dây treo vào dây ngang, ở khoảng giữa, cách nhau 20 cm. Từ nút buộc đến giữa túi là 50 cm (@fig:eig-lab-setup). Dùng thước so hai dây treo: chúng chỉ được khác nhau nhiều nhất là 2 mm. Rồi chỉnh dây ngang sao cho hai nút buộc thấp hơn hai đầu dây 10 cm.
4. *Cùng chiều* ((a) trong @fig:eig-lab-runs). Kéo cả hai túi 8 cm về phía bạn rồi thả ra cùng một lúc. Đo thời gian của 20 lần dao động. Một lần dao động là đi *và* về. Làm ba lần, và lấy trung bình $t_1$ của một lần dao động.
5. *Ngược chiều* (b). Kéo một túi 8 cm về phía bạn và đẩy túi kia ra xa 8 cm. Thả ra và đo 20 lần dao động, làm ba lần. Kết quả là $t_2$.
6. *Lời đoán của bạn.* Hai mode lại khớp nhịp khi một mode đi trước mode kia trọn một lần dao động. Việc này mất thời gian $t$ sao cho $t/t_2 - t/t_1 = 1$. Hãy tính nó từ hai con số của bạn và viết ra.
7. *Một túi* (c). Bây giờ giữ yên một túi, chỉ kéo túi kia 8 cm về phía bạn, rồi thả cả hai. Chờ đến khi túi được kéo đứng yên trong chốc lát, và bấm đồng hồ. Bấm dừng khi chính túi ấy đứng yên lần kế tiếp. Làm ba lần.

:::

::: figure fig:eig-lab-setup {fig=f1-09-lab-setup width=1}
Sợi dây nhìn từ phía trước và từ bên cạnh. Hai cái túi dao động ngang qua sợi dây, về phía bạn rồi ra xa bạn.
:::

::: figure fig:eig-lab-runs {fig=f1-09-lab-three-runs width=1}
Ba cách bắt đầu, nhìn từ trên xuống. Hai cách đầu giữ nguyên dạng, và cách thứ ba là một nửa của mỗi cách ấy.
:::

## So sánh

- *Cùng chiều.* Một con lắc 0,50 m cần 1,42 s cho một lần dao động. Bạn sẽ thấy thời gian dài hơn, vì sợi dây chùng cũng dao động theo. Hai cái túi dao động quanh đường thẳng nối hai cái ghế, và đường ấy ở phía trên chúng 0,60 m. Như thế là 1,55 s, nên 20 lần dao động mất 31,1 s.
- *Ngược chiều.* Bây giờ điểm giữa của sợi dây đứng yên, và hai nút buộc ít di chuyển hơn. Từ các lực ở hai nút buộc, chúng tôi tính được 1,44 s, tức là 28,8 s cho 20 lần dao động.
- *Sự trao đổi.* Từ hai con số ấy, từ lần đứng yên này đến lần đứng yên kế tiếp là $1/(1/1{,}442 - 1/1{,}554) = 20$ s. Các con số của bạn sẽ hơi khác. Điều đáng kể là lời đoán *của bạn* có khớp với đồng hồ *của bạn* hay không.
- *Khớp đến mức nào thì được?* Lời đoán đến từ một hiệu nhỏ của hai số lớn. Nếu một trong hai chu kì sai 0,01 s thì 20 s thành 18 hoặc 22 s. @fig:eig-lab-expect cho thấy khoảng ấy. Vì thế bạn đo 20 lần dao động chứ không đo một lần. Lệch 3 s không phải là thất bại, còn lệch 10 s thì phải có lí do.
- *Nếu túi thứ nhất không bao giờ đứng yên,* thì hai con lắc không bằng nhau. Hãy đo lại hai dây treo. @exr:eig-unequal-pendulums cho thấy một chút khác nhau gây ra nhiều đến mức nào.
- *Dao động tắt dần.* Không khí và các nút buộc lấy bớt năng lượng. Thời gian của một lần trao đổi hầu như không đổi, nhưng các dao động nhỏ dần.

::: figure fig:eig-lab-expect {fig=f1-09-beat-data width=0.85}
Thời gian của một lần trao đổi theo độ chùng của sợi dây, tính cho các kích thước của bài thực hành. Dải màu cho thấy sai số 0,01 s ở một chu kì gây ra điều gì.
:::

## Thay đổi một điều

Các quy tắc an toàn của bài thực hành cũng đúng cho phần này. Nếu ghế xê dịch khi bạn kéo dây căng hơn, hãy dừng lại.

- Kéo dây căng hơn, để hai nút buộc chỉ thấp hơn 5 cm. Sự ghép yếu đi, và @fig:eig-lab-expect nói 37 s. Hãy nhìn dải màu trước khi tin vào lời đoán của chính mình.
- Lấy năm đồng xu ra khỏi mỗi túi. Trong ba thời gian của bạn, thời gian nào phải thay đổi? (Không thời gian nào. Một cái túi có khối lượng bằng một nửa thì bị kéo bằng một nửa lực, cả bởi Trái Đất lẫn bởi sợi dây.)
- Hai liên kết của carbon dioxide là một cặp như thế, và nguyên tử carbon là sợi dây của chúng. Nhưng ở đó hai mode khác nhau gần hai lần. Một lần trao đổi sẽ gồm bao nhiêu lần dao động? (Khoảng một. Mode chậm dao động $1333/(2349 - 1333) = 1{,}3$ lần thì mode nhanh đã đi trước trọn một lần dao động, nên không ai gọi đó là một sự trao đổi.)
