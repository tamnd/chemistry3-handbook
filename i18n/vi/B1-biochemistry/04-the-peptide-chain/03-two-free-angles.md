---
title: Hai góc tự do
source: content/B1-biochemistry/04-the-peptide-chain/03-two-free-angles.md
source_hash: 8a2b187d
translator: agent:vi-2026-12
reviewed_by: ""
---

Cứ ba liên kết thì một không xoay. Với một chuỗi phải cuộn gấp, điều này nghe như tin xấu. Thật ra nó làm cho chuỗi đơn giản đi, và một cỗ bài sẽ cho bạn thấy vì sao.

## Những tấm thẻ xâu thành chuỗi {#sec:pep-cards}

Mỗi mối nối là một tấm thẻ cứng. Hai carbon α của nó nằm ở hai góc đối nhau của thẻ, cách nhau 3,8 Å. Tấm thẻ sau bắt đầu ngay tại góc mà tấm trước kết thúc. Chỗ hai góc thẻ gặp nhau, ta gọi là *khớp*. Vậy chuỗi là một hàng thẻ móc vào nhau ở các khớp (@fig:pep-cards), và ở mỗi khớp là một carbon α với mạch bên và H của nó.

::: figure fig:pep-cards {fig=b1-04-stiff-cards-chain width=1}
Chuỗi là một hàng thẻ cứng. Mỗi thẻ là một mối nối có sáu nguyên tử. Ở mỗi khớp có một carbon α, và tại đó hai liên kết xoay được, một liên kết đi vào thẻ trước, một liên kết đi vào thẻ sau.
:::

Ở mỗi khớp, hai liên kết xoay được, và chỉ hai. Một liên kết đi từ N đến carbon α và nằm trên thẻ trước. Liên kết kia đi từ carbon α đến C và nằm trên thẻ sau. Hãy cho tôi biết hai góc ở mỗi khớp, và tôi dựng được cả mạch chính.

::: definition def:pep-backbone-angles (Hai góc φ và ψ) {lean="none: một định nghĩa"}
Với một gốc, *φ* là góc nhị diện của bốn nguyên tử C (của gốc trước), N, carbon α, C. Nó thuộc về liên kết N đến carbon α. *ψ* là góc nhị diện của N, carbon α, C, N (của gốc sau). Nó thuộc về liên kết carbon α đến C. Cả hai chạy từ $-180°$ đến $+180°$, với dấu như ở @def:vec-dihedral: nhìn dọc theo liên kết ở giữa, theo chiều kim đồng hồ là dương.
:::

Một chuỗi 76 gốc có 227 liên kết trong mạch chính, vậy mà để biết hình dạng của nó bạn chỉ cần khoảng 150 góc. Loại liên kết thứ ba thì luôn ở gần 180°.

Điều gì xảy ra nếu ở đâu cũng có $\varphi = \psi = 180°$? Khi đó chuỗi duỗi ra hết mức. Mỗi gốc thêm khoảng 3,6 Å. Con số này kém 3,8 Å của một tấm thẻ một chút, vì các thẻ xếp thành đường gấp khúc.

::: example ex:pep-stretch (Từ đầu này đến đầu kia)
Trong tinh thể, carbon α đầu tiên và carbon α cuối cùng của ubiquitin cách nhau 37 Å. Nếu có ai kéo thẳng chuỗi ra thì nó dài bao nhiêu?

*Lời giải.* Từ carbon α đầu tiên đến carbon α cuối cùng có 75 bước, mỗi bước 3,64 Å. Đó là $75 \times 3{,}64 = 273$ Å, khoảng 27 nm.

*Kiểm tra.* Đường đi dọc theo các thẻ, từ khớp này sang khớp kia, là $75 \times 3{,}81 = 286$ Å. Đường thẳng phải ngắn hơn một chút, và đúng như vậy. Protein đã cuộn gấp ngắn hơn chuỗi duỗi thẳng bảy lần. Trong tế bào, chuỗi không đứng thẳng như một cái que. Có gì đó giữ nó lại, và phần đầu của câu trả lời nằm ở mục sau.
:::

## Hầu hết các cặp góc không vừa {#sec:pep-bumps}

Hai góc tự do, mỗi góc 360°: có phải cặp nào cũng được không? Hãy thử (@fig:pep-turn). Lấy một gốc ở giữa chuỗi và xoay φ và ψ từng bước. Ở hầu hết các vị trí, một O đâm vào một O khác, hoặc một H đâm vào một carbon. Hai nguyên tử không liên kết với nhau thì không thể lại gần nhau tuỳ thích. Với mỗi cặp nguyên tố có một khoảng cách mà ở đó chúng đẩy nhau ra.

::: figure fig:pep-turn {fig=b1-04-turn-phi-psi interactive=turn-phi-psi width=0.97}
Một alanine giữa hai mối nối. Hãy đi từng bước qua hai góc. Chỗ nào các nguyên tử lại quá gần nhau thì có một nét nối chúng. Tính với các giới hạn trong bảng ở @sec:pep-bumps.
:::

Năm 1963, ở Madras, nay là Chennai, Ramachandran, Ramakrishnan và Sasisekharan lập danh sách những khoảng cách nhỏ nhất họ tìm được trong tinh thể của các phân tử nhỏ [@ramachandran1963]. Danh sách có hai cột. Cột thứ nhất là khoảng cách mà các nguyên tử giữ trong hầu hết các tinh thể. Cột thứ hai là chỗ gần nhất thỉnh thoảng mới gặp.

| Cặp | Giới hạn thường gặp | Giới hạn ngoài |
| ------------ | ------------ | ------------ |
| C và C | 3,20 | 3,00 |
| C và O | 2,80 | 2,70 |
| C và N | 2,90 | 2,80 |
| C và H | 2,40 | 2,20 |
| O và O | 2,80 | 2,70 |
| O và N | 2,70 | 2,60 |
| O và H | 2,40 | 2,20 |
| N và N | 2,70 | 2,60 |
| N và H | 2,40 | 2,20 |
| H và H | 2,00 | 1,90 |

Table: Các khoảng cách nhỏ nhất giữa những nguyên tử không liên kết với nhau, tính bằng Å [@ramachandran1963].

Bây giờ bạn làm được điều họ đã làm, và máy tính làm việc đó trong một giây. Dựng hai mối nối với một carbon α ở giữa. Đặt φ và ψ. Đo mọi khoảng cách giữa các nguyên tử cách nhau từ bốn liên kết trở lên. Nếu có một khoảng cách nhỏ hơn giới hạn ngoài, cặp góc ấy bị loại. Rồi lấy cặp tiếp theo. Kết quả là @fig:pep-bump-map.

::: figure fig:pep-bump-map {fig=b1-04-bump-map width=1}
Những cặp góc nào thì vừa. *Trái:* một gốc có mạch bên là một carbon. *Phải:* glycine. Vùng đậm vừa với giới hạn thường gặp, vùng nhạt chỉ vừa với giới hạn ngoài. Phần trắng còn lại là vùng đóng. Tính từng bước 2° với bảng khoảng cách nhỏ nhất.
:::

Với một gốc có mạch bên, 31 % số cặp là vừa, và theo giới hạn thường gặp thì chỉ có 12 %. Các vùng mở nằm ở những chỗ mà hai tấm thẻ quay cạnh ra xa nhau, *và* cũng ra xa mạch bên. Đó là bản đồ của một xứ sở mà phần lớn đất đai nằm dưới nước.

Đồ thị của φ và ψ có tên là **giản đồ Ramachandran** [@wikipediaramachandran2026]. Mép trái và mép phải của nó là cùng một đường, vì $-180°$ và $+180°$ là cùng một góc. Mép trên và mép dưới cũng là một đường. Vì thế một vùng mở ở phía trên bên trái có thể đi tiếp ở phía dưới bên trái.

## Những góc đo được {#sec:pep-measured}

Bản đồ sinh ra từ những quả bóng và những khoảng cách. Một protein thật có theo nó không? @fig:pep-measured ghi các góc của ubiquitin. Gốc đầu tiên không có φ và gốc cuối cùng không có ψ, nên có 74 điểm.

::: figure fig:pep-measured {fig=b1-04-ramachandran-measured width=0.95}
74 cặp góc trong ubiquitin, tính từ 1UBQ, trên bản đồ dành cho gốc có mạch bên. Các vòng tròn rỗng là glycine. Có hai đám điểm nổi lên, một đám ở phía trên bên trái, một đám ở bên trái, thấp hơn giữa hình.
:::

Chúng không phủ đều các vùng mở. Có hai đám điểm. Một đám ở gần $\varphi = -110°$ và $\psi = +135°$, đám kia ở gần $-65°$ và $-40°$. Khi nhiều gốc *liền nhau* có cùng một cặp góc, chuỗi có một hình đều đặn, và mục sau nói về hai hình ấy.

Hãy nhìn cả những điểm không vừa. Nếu xét mỗi gốc theo bản đồ dành cho loại của nó, thì 65 trong 74 gốc nằm trong một vùng mở và chín gốc nằm ngoài. Cả chín đều chỉ thiếu chưa đến 0,1 Å, và phần lớn thiếu ở cùng một chỗ chạm, giữa H trên nitơ sau và nitơ trước. Protein sai, hay bản đồ sai? Bản đồ. Nguyên tử không phải bi thép. Có thể ép chúng lại một chút với một cái giá nhỏ, và một protein đã cuộn gấp trả nổi giá ấy. Bản đồ có đường viền sắc nét là một câu trả lời đầu tiên tốt, chứ không phải một định luật.

## Hai loại khác thường {#sec:pep-gly-pro}

Bảy trong 74 điểm có φ dương (@fig:pep-glycine). Bốn trong bảy điểm ấy là glycine, dù chỉ sáu trong 76 gốc của ubiquitin là glycine. Vì sao?

::: figure fig:pep-glycine {fig=b1-04-glycine-goes-anywhere width=0.95}
Bảy gốc của ubiquitin có φ dương, kèm tên, trên bản đồ dành cho glycine. Các vùng nhạt chỉ mở ra khi không có mạch bên.
:::

Ở chỗ các loại khác có một carbon, glycine có một H. Chính những va chạm của carbon ấy đóng gần hết nửa phải của bản đồ. Không có nó thì 56 % số cặp là vừa, nhiều gần gấp đôi. Và vì glycine không có tay, bản đồ của nó trông vẫn y như cũ khi bạn xoay trang giấy nửa vòng. Vì thế glycine đứng ở những chỗ mà chuỗi phải ngoặt gấp, và ở đó không gốc nào khác thay được nó mà không phải trả giá. Nếu bạn nhìn cùng một protein ở hai loài vật và thấy một glycine không bao giờ đổi, thì đây thường là lí do.

Proline thì ngược lại. Mạch bên của nó buộc ngược về chính N của mình, và chiếc vòng giữ φ ở gần $-60°$. Trong ubiquitin, ba proline có $-55°$, $-57°$ và $-57°$. N của nó cũng không có H. Glycine là khớp lỏng nhất trong một chuỗi, còn proline là khớp cứng nhất.

::: check chk:two-free-angles
1. Liên kết nào thuộc về φ, liên kết nào thuộc về ψ? Hãy nói bằng tên các nguyên tử.
2. @fig:pep-check-place có bốn điểm không ghi tên. Bạn chờ đợi điểm nào là glycine, điểm nào là proline?
3. Vì sao gốc đầu tiên của một chuỗi không có φ?
4. Một gốc có $\varphi = -178°$ và một gốc khác có $+179°$, với cùng một ψ. Chúng cách nhau bao nhiêu?
:::

::: figure fig:pep-check-place {fig=b1-04-check-place-a-residue width=0.85}
Cho câu kiểm tra 2. Bốn gốc, từ *a* đến *d*, trên bản đồ dành cho gốc có mạch bên.
:::
