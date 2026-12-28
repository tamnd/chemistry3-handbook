---
title: Bài tập
source: content/P10-nuclear-and-radiochemistry/12-the-edge-of-the-table/exercises.md
source_hash: 92b50f5b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình vẽ, hoặc những con số của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý trong phần lời giải. Mọi việc ở đây đều diễn ra trên giấy. Chỗ nào bài không nêu nguồn thì các con số là tự nghĩ ra.

Các con số hay dùng: $R$ là 8,314 J/(mol K). $RT$ là 2,446 kJ/mol ở 21 °C và 2,479 ở 25 °C. Một lần rung của nguyên tử trên thành mất $10^{-13}$ s, nếu không nói gì khác. Thời gian ở trong khí giữa hai lần chạm là $1{,}4 \times 10^{-5}$ s trong con kênh của chúng ta ở 21 °C.

## Những bước đầu tiên

::: exercise exr:edg-five-seconds {level=1 kind=computation}
Flerovium-289 có chu kì bán rã 2,4 s.

1. Xác suất để một nguyên tử sống được 5 s là bao nhiêu?
2. Trong 20 nguyên tử, bạn chờ bao nhiêu nguyên tử còn đó sau 5 s?
3. Cũng các câu ấy với flerovium-288, có chu kì bán rã 0,64 s.
4. Một nguyên tử flerovium-289 đã ở trong kênh 5 s và vẫn còn đó. Xác suất nó sống thêm 5 s nữa là bao nhiêu?
:::

::: exercise exr:edg-lead-factor {level=1 kind=computation}
Hãy dùng @eq:edg-first-guess.

1. Tính $v/c$ và hệ số cho chì (82), rồi kiểm tra kết quả trong @fig:edg-speed.
2. Đám mây trong cùng co lại bao nhiêu phần trăm? Hãy so với flerovium.
3. Với nguyên tố nào thì electron đầu tiên nhanh bằng một nửa tốc độ ánh sáng?
4. Với những electron nào của chì bạn *không* được dùng công thức này?
:::

::: exercise exr:edg-none-or-one {level=1 kind=computation}
Từ các đợt chạy trước, một nhóm chờ ba nguyên tử trong đợt tới.

1. Xác suất không thấy nguyên tử nào là bao nhiêu? Thấy một? Không hoặc một?
2. Xác suất thấy ít nhất một nguyên tử là bao nhiêu?
3. Họ phải chờ bao nhiêu nguyên tử để một đợt chạy không có nguyên tử nào chỉ xảy ra trong một trên 100 trường hợp?
:::

::: exercise exr:edg-four-in-a-channel {level=1 kind=context views=true}
**Bốn dấu trong một con kênh.** @fig:edg-problem-channels cho thấy hai con kênh. Kênh trên bắt đầu bằng thuỷ tinh thạch anh rồi tiếp đến vàng. Kênh dưới là vàng ngay từ đầu. Cả hai đều lạnh dần ở cuối. Bốn dấu thay cho chì, thuỷ ngân, radon (rađon) và flerovium.

1. Dấu nào là nguyên tố nào? Hãy nêu một lí do cho mỗi dấu.
2. Trong kênh dưới có hai dấu không phân biệt được. Đó là hai dấu nào, và thạch anh cho thêm điều gì?
3. Hãy nói điều đó theo ba cách, cho một nguyên tử thuỷ ngân: ta *thấy* gì trong thí nghiệm, *nguyên tử* làm gì trên thành, và *con số* nào nói điều ấy.
:::

::: figure fig:edg-problem-channels {fig=p10-12-problem-two-channels width=1}
Dùng cho bài có bốn dấu. Hai con kênh và vài nguyên tử của bốn nguyên tố. Các chỗ là tự nghĩ ra, theo kiểu của các chỗ thật.
:::

## Hai ý cùng một lúc

::: exercise exr:edg-one-second {level=2 kind=computation}
Một nguyên tử trung bình ngồi ở một chỗ một giây.

1. Ở 25 °C, sức bám của nó mạnh bao nhiêu?
2. Còn nếu một lần rung mất $10^{-12}$ s?
3. Cùng sức bám như ở câu 1, nhưng ở 100 °C: bây giờ nguyên tử ngồi ở đó bao lâu?
4. Ở nhiệt độ nào thì một nguyên tử có sức bám 35 kJ/mol ngồi được một giây?
:::

::: exercise exr:edg-a-wrong-energy {level=2 kind=data}
**Bốn cặp tiếng lách tách.** Một máy đếm dành cho flerovium báo bốn cặp. Năng lượng của tiếng thứ nhất phải nằm giữa 9,4 và 10,4 MeV. Tiếng thứ hai có thể đến từ cùng máy đếm hoặc từ một máy ở phía sau.

| Cặp | Tiếng thứ nhất | Ở máy đếm | Tiếng thứ hai | Ở máy đếm | Sau |
| --- | ---: | ---: | --- | ---: | ---: |
| A | 9,75 MeV | 11 | vỡ đôi | 11 | 0,3 s |
| B | 8,10 MeV | 40 | vỡ đôi | 40 | 0,2 s |
| C | 9,80 MeV | 30 | vỡ đôi | 6 | 0,4 s |
| D | 9,90 MeV | 5 | alpha, 9,2 MeV | 19 | 45 s |

1. Bạn chấp nhận những cặp nào? Hãy nêu lí do cho mỗi cặp bạn từ chối.
2. Trong các cặp được chấp nhận, đó là đồng vị nào? (Nuclit con của 288 sống 0,11 s và vỡ đôi, nuclit con của 289 có 33 s.)
3. Có người muốn chấp nhận cặp B, "vì chúng ta có quá ít nguyên tử". Bạn trả lời thế nào?
4. Trong máy đếm này, cứ 1000 s lại có một tiếng lạc có đúng năng lượng. Khoảng 10 000 s thì tình cờ thấy một lần vỡ. Xác suất để sau một tiếng lạc thứ nhất có một lần vỡ lạc trong vòng một giây là bao nhiêu?
:::

::: exercise exr:edg-seen-and-there {level=2 kind=estimation}
**Cuốn sổ của các hạt nhân.** Một nhóm thấy 8 nguyên tử flerovium-288. Bao nhiêu nguyên tử đã đến cửa?

Các lời đoán của chúng tôi: từ cửa đến con kênh, một nguyên tử cần 0,4 s. Trong số nguyên tử phân rã ở trong kênh, 80 phần trăm gửi hạt alpha của mình vào một máy đếm chứ không vào một khe. Trong số này, 70 phần trăm có thêm một bước tiếp theo cũng được nhìn thấy.

1. Tỉ lệ nào còn sống khi đến con kênh?
2. Ở cửa có bao nhiêu nguyên tử?
3. Hãy viết cuốn sổ: số nguyên tử ở cửa, số phân rã dọc đường, số phân rã mà không ai thấy, số được thấy mà không có bước tiếp theo, số được thấy có bước ấy. Tổng phải đúng.
4. Bạn sẽ thử nâng tỉ lệ nào trong ba tỉ lệ lên trước, và bằng cách nào?
:::

::: exercise exr:edg-hold-and-life {level=2 kind=derivation}
**Suốt cả đời nó.** Với một sức bám nào đó, nguyên tử ở lại chỗ đầu tiên của nó lâu chừng bằng đời nó.

1. Cho $\tau_\mathrm{w}$ bằng thời gian sống trung bình $\tau$ của nguyên tử và giải @eq:edg-time-on-a-wall để tìm sức bám.
2. Tính nó ở 21 °C cho flerovium-288 và cho flerovium-289.
3. Hãy so với @fig:edg-time-on-wall: bạn tìm thấy hai giá trị của mình ở đâu?
4. Con kênh cho bạn biết gì về hai nguyên tố mà cả hai có sức bám mạnh hơn mức này?
5. Khí trong kênh có thể được làm ấm lên. Giới hạn của bạn dịch về phía nào?
:::

::: exercise exr:edg-metal-or-gas {level=2 kind=data views=true}
**Xin một câu thôi.** Một tờ báo xin bạn một câu về flerovium, "kim loại hay khí hiếm?"

1. Hãy viết ra ba chỗ của chì, thuỷ ngân và radon nói gì, mỗi nguyên tố một dòng.
2. Thêm dòng cho flerovium, lấy từ @fig:edg-five-and-three.
3. Viết câu ấy. Nó phải đúng với tám nguyên tử, không được dài quá 30 chữ, và không được có chữ "chắc chắn".
4. Biên tập viên biến nó thành dòng tít: "Nguyên tố mới là một khí hiếm". Bạn đề nghị ông ấy đổi gì?
5. Phần nào trong câu của bạn nói về điều đã *thấy*, phần nào nói về các *nguyên tử*, và phần nào nói về một *con số*?
:::

::: exercise exr:edg-can-one-buy-it {level=2 kind=context}
"Các nhà khoa học đã tạo ra nguyên tố 114, vậy sớm muộn gì cũng mua được nó."

1. Ở đây "tạo ra" nghĩa là gì, tính bằng nguyên tử và bằng giây?
2. Một cửa hàng sẽ cần một mẩu một miligam. Đó là bao nhiêu nguyên tử? Với một nguyên tử mỗi tuần thì mất bao lâu?
3. Giả sử bây giờ có người có miligam ấy. Sau một phút còn lại bao nhiêu, với chu kì bán rã 2,4 s?
4. Hãy viết một câu tốt hơn.
:::

## Cho một buổi tối dài

::: exercise exr:edg-how-many-atoms {level=3 kind=derivation}
**Bao nhiêu thì đủ?** Một lí thuyết nói rằng một nửa số nguyên tử flerovium ở lại nửa ấm. Một lí thuyết khác nói 80 phần trăm.

1. Một số đếm gồm $n$ nguyên tử với tỉ lệ thật $p$ có độ phân tán $\sqrt{p(1-p)/n}$ ở tỉ lệ. Hãy tính nó cho cả hai lí thuyết với $n = 8$.
2. Hãy vẽ mỗi lí thuyết thành một chấm có một thanh dài hai độ phân tán về mỗi phía. Hai thanh có chồng lên nhau không?
3. Tìm số $n$ mà từ đó trở đi chúng không còn chồng lên nhau.
4. Hãy so với @fig:edg-what-eight-allow. Với hai nguyên tử mỗi tuần thì mất bao lâu?
5. Hai lí thuyết nói 0,5 và 0,6 thay cho 0,5 và 0,8. Điều gì xảy ra với $n$?
:::

::: exercise exr:edg-who-was-first {level=3 kind=context}
**Ai là người đầu tiên?** @fig:edg-new-elements có một năm cho các nguyên tử và một năm cho cái tên.

1. Với nguyên tố nào khoảng cách ấy lớn nhất, và trong các nguyên tố sau 109 thì với nguyên tố nào nó nhỏ nhất?
2. Nguyên tố 113 được một nhóm công bố năm 2003 và một nhóm khác công bố năm 2004. Năm 2015, hội đồng trao nó cho nhóm thứ hai [@wikipedianihonium2026]. Hãy nêu hai điều mà một hội đồng phải cân nhắc, ngoài ngày tháng.
3. Một chuỗi phân rã có thể kết thúc ở một hạt nhân mà ai cũng biết, hoặc ở một hạt nhân chưa ai từng thấy. Vì sao loại thứ nhất giúp cho một lời công bố nhiều đến thế?
4. Với nguyên tố 104, đã có hai lời công bố và hai cái tên trong gần 30 năm. Ai được lợi từ cuộc cãi vã, và ai bị thiệt?
5. Hãy viết ba quy tắc cho một hội đồng mà bạn thấy là công bằng với một phòng thí nghiệm nhỏ.
:::

::: exercise exr:edg-where-the-guess-fails {level=3 kind=derivation}
**Chỗ kết thúc của một công thức.** Lời đoán đầu tiên nói $v/c = Z/137$.

1. Tính hệ số cho $Z$ = 120, 130 và 136.
2. Hãy chứng tỏ rằng gần 137 hệ số vào khoảng $\sqrt{137/(2d)}$, với $d = 137 - Z$. Thử nó với $d = 1$.
3. Một người bạn nói: "Ở 137, electron sẽ phải nhanh hơn ánh sáng. Vậy không thể có nguyên tố 138." Hãy tìm giả định bị giấu đi.
4. Hạt nhân không phải là một điểm. Bán kính của nó vào khoảng $1{,}2\ \mathrm{fm} \times M^{1/3}$. Hãy tính nó cho $M = 350$. Một electron cảm thấy gì khi nó ở bên trong?
5. Theo tất cả những gì bạn đã đọc trong mục đầu tiên, điều gì làm bảng kết thúc sớm hơn công thức này?
:::

::: exercise exr:edg-all-of-it {level=3 kind=estimation}
**Tất cả flerovium mà con người từng thấy.** Tám nguyên tử của @fig:edg-opening không phải là tất cả: các nhóm khác cũng đã thấy flerovium, thường là nuclit con của một nguyên tố nặng hơn.

1. Hãy đoán xem từ năm 1998 đến nay người ta đã thấy bao nhiêu nguyên tử. Viết ra bạn đi đến con số ấy như thế nào, cùng một giới hạn dưới và một giới hạn trên.
2. Tính khối lượng của chúng bằng gam, với 289 g/mol.
3. Một vi khuẩn nặng khoảng $10^{-12}$ g. Hãy so sánh.
4. Phần lớn thời gian, ở cùng một lúc có bao nhiêu nguyên tử?
5. Con số nào trong ba con số của bạn ở câu 1 làm câu trả lời cho câu 3 thay đổi đến mức đáng kể?
:::

::: exercise exr:edg-two-theories {level=3 kind=data}
**Hai lí thuyết và tám nguyên tử.** Lí thuyết K nói: một nửa số nguyên tử ở lại nửa ấm. Lí thuyết L nói: 90 phần trăm.

1. Theo lí thuyết K và theo lí thuyết L, xác suất của năm trên tám là bao nhiêu?
2. K khớp tốt hơn bao nhiêu lần? L đã chết chưa?
3. Hai nguyên tử nữa đến, và cả hai ở lại nửa ấm. Bây giờ tỉ số là bao nhiêu?
4. Nếu lí thuyết K đúng, bao nhiêu lần trên 100 nó cho ra một kết quả khớp với L hơn? Hãy thử mọi số đếm từ 0 đến 8.
5. Trước đợt chạy, bạn nghĩ L có xác suất đúng gấp bốn lần K. Sau tám nguyên tử, bạn nghĩ gì?
:::
