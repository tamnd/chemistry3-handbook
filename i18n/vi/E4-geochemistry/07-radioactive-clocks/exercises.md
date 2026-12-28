---
title: Bài tập
source: content/E4-geochemistry/07-radioactive-clocks/exercises.md
source_hash: "fc269ef1"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một hình, hoặc số liệu của người khác. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao có một gợi ý trong phần lời giải. Đá ở đây là những con số và những hình vẽ. Không bài nào bảo bạn đi nhặt, đập, nung hay thử một hòn đá.

Các con số cần dùng: hằng số phân rã là $1{,}395 \times 10^{-11}$ cho rubidium-87, $1{,}551 \times 10^{-10}$ cho uranium-238 và $9{,}846 \times 10^{-10}$ cho uranium-235, tất cả tính cho một năm. Carbon-14 có chu kì bán rã 5700 năm. Một năm có $3{,}156 \times 10^{7}$ s. Độ phân tán của các thiên thạch cho độ dốc một độ không đảm bảo 0,0042.

## Những bước đầu tiên

::: exercise exr:wcl-from-the-slope {level=1 kind=computation}
Ba đường đẳng thời có độ dốc 0,0042; 0,0283 và 0,0574.

1. Đọc ba tuổi từ @fig:wcl-slope-to-age.
2. Tính chúng từ @eq:wcl-age.
3. Có người đi đường tắt $t = s/\lambda$. Với độ dốc đầu tiên, cách này lệch bao nhiêu, và với độ dốc cuối cùng thì bao nhiêu?
:::

::: exercise exr:wcl-carbon-left {level=1 kind=computation}
Một gam carbon của một cái cây đang sống có khoảng $6 \times 10^{10}$ nguyên tử carbon-14.

1. 50 000 năm là bao nhiêu chu kì bán rã?
2. Khi ấy còn lại phần nào của carbon-14?
3. Trong gam ấy còn bao nhiêu nguyên tử?
:::

::: exercise exr:wcl-which-event {level=1 kind=context}
Một khối đá gneiss có ba nhãn: "zircon, lõi: 2500 Ma", "zircon, vành: 1850 Ma" và "biotite, argon: 1700 Ma". Khối đá này là tự nghĩ ra.

1. Viết cho mỗi tuổi sự kiện mà nó thuộc về.
2. Khối đá nằm trong một lớp sỏi cổ dưới dạng một hòn cuội. Ba tuổi ấy nói gì về tuổi của lớp sỏi?
3. Một khách tham quan hỏi: "Vậy rốt cuộc hòn đá này bao nhiêu tuổi?" Hãy trả lời trong hai câu.
:::

::: exercise exr:wcl-ratio-to-come {level=1 kind=computation}
Một khoáng vật bắt đầu với $y_0 = 0{,}7050$. Một nghìn triệu năm sau nó có $x = 2{,}00$.

1. Khi ấy $y$ của nó là bao nhiêu?
2. Lúc ban đầu $x$ của nó là bao nhiêu?
3. Một khoáng vật khác của cùng hòn đá có $x = 0{,}02$. $y$ của nó là bao nhiêu? Nó giúp được việc gì?
:::

## Đi xa hơn một chút

::: exercise exr:wcl-two-chondrules {level=2 kind=data}
Lấy các giọt tròn của thiên thạch Peace River từ @fig:wcl-fourteen: I (0,787; 0,7478), III (0,478; 0,7267) và IV (0,656; 0,7471).

1. @ex:wcl-two-points đã dùng I và III. Hãy tính tuổi từ III và IV, rồi từ I và IV.
2. Hai đường thẳng ấy có tỉ số ban đầu nào? So với tỉ số ban đầu của mười bốn mẫu.
3. Vì sao ba cặp của cùng một hòn đá lại khác nhau nhiều đến thế?
4. Một đồng nghiệp chỉ có III và IV mà công bố tuổi ấy. Bạn sẽ nói gì với chị?
:::

::: exercise exr:wcl-cost-of-a-guess {level=2 kind=derivation views=true}
@fig:wcl-one-number cho thấy một hòn đá với hai cách đoán tỉ số ban đầu.

1. Hãy suy ra @eq:wcl-cost từ phương trình tính tuổi. Hỏi xem $t$ thay đổi thế nào khi $y_0$ thay đổi một chút.
2. Thay các số của @ex:wcl-one-point vào, với 0,0053 là bước thay đổi của số đoán. So với hai tuổi ở đó.
3. Đoán số lớn hơn thì hòn đá trẻ hơn. Hãy giải thích điều này trước hết bằng đường thẳng trong hình, rồi bằng nguyên tử.
4. $x$ phải lớn đến đâu để bước ấy chỉ làm lệch 10 triệu năm ở một hòn đá 4,6 Ga?
:::

::: exercise exr:wcl-five-minerals {level=2 kind=computation views=true}
*Hỏi hòn đá.* Một khối đá gneiss cho năm khoáng vật, vẽ trong @fig:wcl-five-minerals. Các con số là tự nghĩ ra.

| Khoáng vật | $x$ | $y$ |
|:--|--:|--:|
| apatite | 0,02 | 0,7029 |
| plagioclase | 0,15 | 0,7076 |
| feldspar có kali | 1,60 | 0,7638 |
| muscovite | 4,00 | 0,8552 |
| biotite | 8,00 | 0,9073 |

1. Đặt một đường thẳng qua cả năm điểm, bằng thước hoặc bằng phép tính. Nó cho tuổi nào, và các điểm nằm sát nó đến đâu?
2. Bỏ một khoáng vật ra, sao cho các khoáng vật còn lại nằm sát một đường thẳng. Khoáng vật nào? Bây giờ bạn được tuổi nào và tỉ số ban đầu nào?
3. Khoáng vật lẻ loi ấy sẽ nằm ở đâu nếu nó vẫn kín? Nó đã mất hay đã nhận thêm strontium-87?
4. Tính một tuổi chỉ từ khoáng vật này và plagioclase. Nó có thể là tuổi của điều gì?
5. Kể câu chuyện của hòn đá trong ba câu.
:::

::: figure fig:wcl-five-minerals {fig=e4-07-problem-five-minerals width=1}
Dùng cho @exr:wcl-five-minerals. Các điểm là tự nghĩ ra.
:::

::: exercise exr:wcl-ten-percent {level=2 kind=derivation}
Giữ độ không đảm bảo của độ dốc ở 0,0042, như với mười bốn mẫu.

1. Từ @eq:wcl-doubt, hãy chỉ ra rằng độ không đảm bảo của tuổi, tính theo phần của tuổi, là $\dfrac{u(t)}{t} = \dfrac{u(s)}{(1+s)\ln(1+s)}$.
2. Ở độ dốc nào thì nó là mười phần trăm? Đó là tuổi bao nhiêu?
3. Cùng độ phân tán ấy sẽ làm gì với một khối granite 300 Ma?
4. Nêu hai cách để có độ không đảm bảo nhỏ hơn mà không cần máy tốt hơn.
:::

::: exercise exr:wcl-clicks-in-a-stone {level=2 kind=estimation}
Trong vỏ Trái Đất trung bình, 90 gam của một tấn là rubidium [@parker1967]. Trong số nguyên tử ấy, 27,8 phần trăm là rubidium-87. Khối lượng mol của hỗn hợp tự nhiên gần 85,5 g/mol.

1. Trong một kilôgam vỏ có bao nhiêu nguyên tử rubidium-87?
2. Bao nhiêu nguyên tử trong đó phân rã trong một giây?
3. Trong một năm, kilôgam ấy có thêm bao nhiêu nguyên tử strontium-87 mới?
4. Nghe thì nhiều. Đó là phần nào của rubidium-87?
:::

::: exercise exr:wcl-any-age {level=2 kind=context}
*Kiểm tra một câu nói.* "Các nhà khoa học tự giả định lúc ban đầu có bao nhiêu nguyên tử con. Vì thế muốn ra tuổi nào cũng được." Câu này do chúng tôi nghĩ ra, nhưng người ta có thể nghe thấy những lời như vậy.

1. Với loại định tuổi nào thì nửa đầu của câu là công bằng?
2. Đường đẳng thời làm gì thay cho một giả định?
3. Còn lại ba giả định. Đó là những giả định nào, và khi một giả định không đúng thì làm sao nhận ra?
4. Viết một câu tốt hơn mà không dài quá hai dòng.
:::

## Có gợi ý

::: exercise exr:wcl-a-fifth-is-gone {level=3 kind=derivation views=true}
Một hạt zircon 2,00 Ga tuổi. Cách đây ít lâu nó mất một phần năm số chì. @fig:wcl-lead-that-left cho thấy hai lần mất khác.

1. Ngày nay nó có hai tỉ số nào, và chúng cho hai tuổi nào?
2. Gọi phần còn lại là $f$. Viết cả hai tỉ số với $f$, và chỉ ra rằng $f$ biến mất khi bạn chia tỉ số này cho tỉ số kia.
3. Thương của hai tỉ số là 16,95. Tìm tuổi ứng với nó bằng cách thử 1,9; 2,0 và 2,1 Ga.
4. Vậy là ra được tuổi thật dù đã mất chì. Điều này đúng với điều kiện nào?
:::

::: exercise exr:wcl-mixing {level=3 kind=data views=true}
Hai khối nóng chảy gặp nhau và trộn vào nhau theo sáu tỉ lệ. Từ đó đến nay chưa hòn đá nào trong sáu hòn có thêm tuổi. @fig:wcl-two-melts-mix cho thấy chúng theo hai cách. Các con số là tự nghĩ ra.

| Phần của khối nóng chảy A, phần trăm | Strontium, g/t | $x$ | $y$ |
|--:|--:|--:|--:|
| 100 | 600 | 0,200 | 0,7040 |
| 80 | 500 | 0,352 | 0,7054 |
| 60 | 400 | 0,580 | 0,7076 |
| 40 | 300 | 0,960 | 0,7112 |
| 20 | 200 | 1,720 | 0,7184 |
| 0 | 100 | 4,000 | 0,7400 |

1. Tính độ dốc của đường thẳng trong hình bên trái, và "tuổi" ứng với nó.
2. Tính $x$ và $y$ khi hai khối nóng chảy góp phần bằng nhau. Điểm ấy có nằm trên đường thẳng không?
3. Chỉ ra rằng mọi hỗn hợp phải nằm trên đường thẳng nối hai khối nóng chảy.
4. Trong hình bên phải, $y$ được vẽ theo một chia cho lượng strontium. Vì sao với một hỗn hợp đó là một đường thẳng? Với các khoáng vật của một khối granite, có buộc phải như thế không?
5. Bạn có sáu hòn đá, một đường thẳng đẹp, và không biết gì thêm. Bạn sẽ làm gì trước khi công bố tuổi?
:::

::: figure fig:wcl-two-melts-mix {fig=e4-07-problem-two-melts-mix width=1}
Dùng cho @exr:wcl-mixing. Bên trái: sáu hòn đá như trong một đường đẳng thời. Bên phải: cũng sáu hòn ấy theo một chia cho lượng strontium. Tính từ hai khối nóng chảy tự nghĩ ra.
:::

::: exercise exr:wcl-new-half-life {level=3 kind=derivation}
Một phòng thí nghiệm đo lại chu kì bán rã của rubidium-87, và nó dài hơn một phần trăm so với bảng của chúng ta.

1. Các tuổi đã tính từ độ dốc thay đổi thế nào? Chỉ ra rằng tất cả đều thay đổi cùng một phần.
2. Con số 4,57 Ga thành bao nhiêu? Thay đổi ấy lớn hơn hay nhỏ hơn độ không đảm bảo do độ phân tán?
3. Điều gì *không* thay đổi?
4. Bạn có một hòn đá định tuổi được bằng cả rubidium lẫn uranium. Với nhiều hòn đá như thế, làm sao kiểm tra một chu kì bán rã?
5. Với đồng hồ argon, có một lần hiệu chỉnh là 0,65 phần trăm. Nó dời lúc khủng long tuyệt chủng từ khoảng 65,5 sang khoảng 66,0 triệu năm trước [@wikipediaargonargon2026]. Hãy kiểm tra độ lớn của bước ấy.
:::

::: exercise exr:wcl-grains-without-a-rock {level=3 kind=context}
Khối đá già nhất đã được định tuổi có 4031 Ma, còn hạt già nhất có 4404 Ma [@wikipediaoldestrocks2026; @wikipediajackhills2026]. Với thời gian trước 4031 Ma, chúng ta có hạt mà không có đá.

1. Riêng một hạt như thế đủ để nói câu nào trong bốn câu này? (a) Đã có một khối nóng chảy chứa zirconium. (b) Đã có một lục địa. (c) Ở chỗ ấy đã có đá rắn. (d) Trái Đất già hơn 4404 triệu năm.
2. Nêu hai lí do khiến một hạt có thể còn lại lâu hơn khối đá của nó.
3. Từ một hạt, ngoài tuổi ra còn đọc được gì? Nêu hai điều, và nói mỗi điều cho biết gì.
4. Có người viết: "Trước 4031 Ma không có đá." Hãy sửa lại câu ấy.
:::

::: exercise exr:wcl-youngest-grain {level=3 kind=estimation}
Người ta định tuổi sáu mươi hạt zircon của một khối cát kết. Các tuổi là tự nghĩ ra: 31 hạt gần 2650 Ma, 22 hạt gần 1200 Ma, bốn hạt gần 540 Ma, hai hạt gần 430 Ma, và một hạt 210 Ma có hai đồng hồ không hợp nhau.

1. Câu nào về tuổi của khối cát kết là chắc chắn?
2. Một vỉa dung nham cắt qua khối cát kết. Zircon của nó cho 180 Ma. Bây giờ bạn biết gì?
3. Một nhóm hạt chiếm 5 phần trăm của cát. Phải định tuổi bao nhiêu hạt để có ít nhất một hạt của nhóm này trong đó với xác suất 95 phần trăm?
4. "Trong hai mươi hạt, chúng tôi không thấy hạt nào trẻ hơn 430 Ma" nói lên điều gì, và không nói lên điều gì?
:::
