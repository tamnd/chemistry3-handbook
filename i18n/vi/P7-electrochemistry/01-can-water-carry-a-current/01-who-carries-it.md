---
title: Ai mang điện?
source: content/P7-electrochemistry/01-can-water-carry-a-current/01-who-carries-it.md
source_hash: 2aa3ef57
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy làm một mạch kín từ một lá kẽm, một lá đồng, một sợi dây và một hộp giấm. Có một dòng điện chạy, chừng 1 mA. Hãy lấy ngón tay đi dọc theo mạch, như trong @fig:mob-two-relays, và ở mỗi chỗ lại hỏi: ở đây cái gì đang đi?

Trong dây, câu trả lời là một người quen cũ. Electron trôi từ kẽm sang đồng. Các nguyên tử kim loại thì ở yên tại chỗ (S14, Chương 8). Đến lá đồng thì hết dây, và cũng hết luôn thế giới của electron tự do. Trong chất lỏng có phân tử nước, phân tử acid và vài ion. Một electron muốn đi tiếp sẽ không tìm thấy đường.

Vậy mà dòng điện vẫn đi tiếp. Nếu không, electron sẽ dồn lại trong đồng, và điện tích của chúng sẽ chặn mọi electron khác chỉ trong một thoáng. Tập P2 đã tính cái thoáng ấy ngắn đến đâu, cho một pin không có cầu muối (@ex:ele-no-bridge). Vậy trong chất lỏng phải có một thứ nhận việc thay. Có hai thứ làm được: ion mang dấu cộng và ion mang dấu trừ.

## Vạch nào cũng đếm được như nhau {#sec:mob-one-count}

Hãy vạch một vạch cắt ngang mạch, ở chỗ nào cũng được, và đếm những gì đi qua nó trong một giây. Làm một lần ở dây và một lần ở chất lỏng. @fig:mob-count-at-a-line làm cả hai lần đếm ấy.

::: figure fig:mob-count-at-a-line {fig=p7-01-count-at-a-line width=1}
Hai vạch cắt cùng một mạch kín, và những gì đi qua mỗi vạch trong cùng một khoảng thời gian ngắn. Trong dây, mười electron đi về phía đồng. Trong chất lỏng, sáu điện tích dương đi một chiều và bốn điện tích âm đi chiều kia. Các số đếm là tự nghĩ ra.
:::

Ở dây thì dễ. Dòng 1 mA là $0{,}001/(1{,}602\times10^{-19}) = 6{,}2\times10^{15}$ electron mỗi giây. Tất cả có cùng điện tích và đi cùng chiều.

Trong chất lỏng có hai dòng cắt ngang vạch. Ion dương đi về phía đồng, ion âm đi về phía kẽm. Hai dòng ấy có triệt tiêu nhau không? Đây là một cái bẫy. Hãy nghĩ đến một cái ví. Ví dày lên khi có người bỏ tiền vào, và người giữ ví cũng giàu lên y như thế khi có người lấy đi một món nợ. Một dấu cộng đi sang phải và một dấu trừ đi sang trái làm cho phía bên phải thay đổi giống hệt nhau. Vậy hai dòng *cộng lại*. Sáu dấu cộng sang phải và bốn dấu trừ sang trái là mười điện tích, đúng bằng ở trong dây.

Vì sao hai lần đếm phải bằng nhau? Giả sử ở một đoạn của mạch, điện tích đi vào đầu này nhiều hơn đi ra ở đầu kia. Đoạn ấy sẽ đầy dần điện tích. Điện áp sinh ra từ đó cứ tăng cho đến khi hai số đếm lại bằng nhau. Với một mạch cỡ này, việc ấy mất chưa đến một phần nghìn giây rất nhiều. Sau đó cả mạch chỉ có một con số, và ta gọi nó là cường độ dòng điện $I$.

Bạn có để ý chiều của $I$ không? Theo một quy ước từ xưa, đó là chiều đi của điện tích dương. Vậy $I$ đi ngược chiều các electron trong dây và cùng chiều các ion dương trong chất lỏng. Trong tập này, mỗi mũi tên trong hình đều mang tên của thứ đang đi. Nó không bao giờ chỉ ghi "dòng điện", vì khi ấy một nửa số bạn đọc sẽ hiểu ngược chiều.

## Chỗ đổi thứ mang điện {#sec:mob-at-the-border}

Ở bề mặt mỗi lá kim loại, một đội tiếp sức dừng lại và đội kia bắt đầu chạy. Nhưng đây không thể chỉ là trao gậy, vì một electron không thể biến thành ion rồi đi tiếp. Phải có một phản ứng hoá học, một phản ứng lấy electron hoặc cho electron.

Ở kẽm, các nguyên tử rời kim loại:
$$ \ce{Zn -> Zn^2+ + 2e-} $$
Mỗi nguyên tử để lại hai electron cho dây dẫn và đưa hai điện tích dương vào chất lỏng. Ở đồng, các electron cần có ai đó nhận. Trong giấm, ứng viên đầu tiên là
$$ \ce{2H+ + 2e- -> H2} $$
Hai electron ra khỏi kim loại, và hai điện tích dương biến mất khỏi chất lỏng. @fig:mob-what-happens-at-the-border vẽ cả hai chỗ giáp ranh. Hãy nhìn chúng như một việc duy nhất. Điện tích dương vào chất lỏng ở bên này và ra khỏi chất lỏng ở bên kia. Không lúc nào có electron ở trong nước.

::: figure fig:mob-what-happens-at-the-border {fig=p7-01-what-happens-at-the-border width=1}
Hai chỗ giáp ranh của chất lỏng. Bên trái: một nguyên tử kẽm đi vào nước và để lại hai electron. Bên phải: hai electron gặp hai ion hydrogen ở mặt đồng. Các phân tử nước không được vẽ, và không có gì đúng tỉ lệ.
:::

Vì thế dòng điện có một cái giá hoá học. Bạn tính được giá ấy, vì mỗi electron phải được trả bằng một nguyên tử hoặc một ion.

::: example ex:mob-price-of-an-hour (Kẽm của một giờ)
Hệ là lá kẽm. Có dòng 1,0 mA rời nó trong một giờ. Bao nhiêu kẽm đi vào chất lỏng?

*Điện tích.* $Q = It = 0{,}0010 \times 3600 = \qty{3.6}{C}$.

*Số electron.* Một mol electron có 96 485 C, nên $3{,}6/96{\,}485 = 3{,}73\times10^{-5}$ mol.

*Lượng kẽm.* Mỗi nguyên tử cho hai electron, nên có $1{,}87\times10^{-5}$ mol, và với 65,38 g/mol thì đó là 1,2 mg.

*Nghe có lí không?* Với dòng này, một lá kẽm nặng vài gam dùng được hàng tháng. Trong một hộp giấm thật, kẽm mất nhiều hơn thế, vì acid ăn kẽm cả khi không có sợi dây nào. Chương 12 có lí do.
:::

Nếu không có phản ứng nào lấy electron, hoặc nếu phản ứng ấy chậm, thì dòng điện nhỏ, dù nước có mặn đến đâu. Một nửa tập này nói về chỗ giáp ranh ấy. Trong chương này ta nhìn sang hướng khác, vào giữa lòng chất lỏng, và chọn những thí nghiệm mà chỗ giáp ranh không làm hỏng được câu trả lời.

## Chất lỏng vẫn trung hoà {#sec:mob-stays-neutral}

Còn một điều phải lo. Nếu dấu cộng đi một chiều và dấu trừ đi chiều kia, chẳng lẽ chất lỏng không tách thành một nửa dương và một nửa âm?

Không, và lí do nằm ở hai chỗ giáp ranh. Cứ hai electron rời kẽm thì có một $\ce{Zn^2+}$ vào chất lỏng ngay cạnh đó. Ion âm từ phía kia đi đến, còn ion dương thì đi khỏi. Ba con số ấy khớp với nhau, sao cho mỗi thể tích nhỏ của chất lỏng lúc nào cũng có số điện tích dương bằng số điện tích âm. Nếu có lúc chúng không khớp, một đống điện tích bắt đầu lớn lên, và chính lực của nó đưa các ion về đúng chỗ. Cái thật sự thay đổi là ở đó có những ion *nào*. Gần kẽm, chất lỏng có thêm ion kẽm, còn gần đồng thì nó nghèo $\ce{H+}$ đi. @sec:mob-share sẽ trở lại chuyện này bằng những con số.

Vậy chất lỏng là một con đường có hai làn. Con đường ấy tốt đến đâu? Để trả lời, bạn chẳng cần hình dung ion nào cả. Bạn cần một cái hộp, một cây thước và một điện trở.

::: check chk:who-carries-it
1. Hãy nhìn @fig:mob-check-who-moves. Bốn người, mỗi người nói một câu về cùng một mạch. Ai nói đúng?
2. Trong một cái hộp, mỗi giây có $3\times10^{15}$ ion $\ce{Na+}$ đi sang phải qua một vạch, và $5\times10^{15}$ ion $\ce{Cl-}$ đi sang trái. Dòng điện lớn bao nhiêu?
3. Trong nước của một cái hộp chỉ có $\ce{Ca^2+}$ và $\ce{Cl-}$. Trong một giây, $1\times10^{15}$ ion calcium đi qua một vạch và chở một nửa dòng điện. Bao nhiêu ion chloride đi qua vạch ấy, và theo chiều nào?
:::

::: figure fig:mob-check-who-moves {fig=p7-01-check-who-moves width=0.9}
Cho câu hỏi 1. Mạch kín của mục này và bốn câu nói về nó.
:::
