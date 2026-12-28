---
title: Một sợi cứng trong nước
source: content/B3-molecular-biology-for-chemists/02-the-double-helix-as-a-material/05-a-stiff-thread-in-water.md
source_hash: 4a682b59
translator: agent:vi-2026-12
reviewed_by: ""
---

Có một vật liệu mới, kĩ sư bẻ cong nó, thả cho nó treo và kéo nó. Ta hãy làm như thế, trên giấy. Chuỗi xoắn dày 2 nm và có thể dài hàng milimét. Nếu nó dày như một sợi chỉ khâu, 0,2 mm, thì một milimét của nó sẽ dài một trăm mét. Một sợi như thế nằm thẳng, hay rối vào nhau?

## Nó nhớ hướng của mình được bao xa? {#sec:dhm-stiffness}

::: figure fig:dhm-stiff-then-soft {fig=b3-02-stiff-then-soft width=1}
Cùng một sợi ở ba tỉ lệ: một đoạn 10 nm, một đoạn 100 nm và một đoạn 1 µm. Đoạn thứ nhất là một cái que và đoạn cuối là một mớ uốn lượn. Vẽ bằng một chương trình xoay từng bậc nhỏ một cách ngẫu nhiên.
:::

Hãy đứng trên sợi và nhìn dọc theo nó. Ngay gần bạn, nó đi thẳng tiếp. Ở xa, nó có thể đi bất cứ đâu, vì ở chỗ nào nước cũng xô nó một chút, khi thì sang bên này, khi thì sang bên kia. Ở khoảng giữa có một độ dài mà trên đó hướng bị quên đi (@fig:dhm-stiff-then-soft).

::: remark rem:dhm-persistence (Độ dài giữ hướng)
Với một sợi cứng trong nước ấm, lấy $\theta$ là góc giữa hai hướng ở hai chỗ cách nhau $s$ dọc theo sợi, thì trung bình của $\cos\theta$ giảm như $\mathrm{e}^{-s/P}$. Độ dài $P$ ở đây gọi là *độ dài giữ hướng* (tiếng Anh: persistence length). Sợi cứng có độ dài này lớn. Sau một đoạn $P$, trung bình của cosin là $1/\mathrm{e} = 0{,}37$, bằng cosin của góc 68 độ.
:::

Với DNA trong nước muối ở 25 °C, $P$ vào khoảng 48 nm [@geggier2011]. Con số tròn là 50, và chúng ta dùng nó. Đó là 150 cặp, hay 14 vòng, hay 25 lần bề rộng. Một cặp nghiêng bao nhiêu so với cặp kế tiếp? Trung bình (lấy căn bậc hai của trung bình các bình phương) là khoảng 6,6 độ. Chuyển động nhiệt đủ làm việc này. Bạn thấy nó là một cái que ở cỡ của một protein và là một sợi mềm ở cỡ của một tế bào.

Điều gì làm nó cứng? Bạn đã biết cả hai câu trả lời. Khi chuỗi xoắn cong đi, các tấm hé ra một chút ở phía ngoài, và mất bớt sự xếp chồng. Còn các phosphate ở phía trong lại gần nhau hơn, ngược với ý muốn của điện tích. Các phép đo khớp với điều này. Trong nước ấm, sợi mềm đi: 53 nm ở 5 °C, 44 nm ở 42 °C và 36 nm ở 60 °C [@geggier2011]. Các ion mang nhiều điện tích cũng làm nó mềm đi, xuống đến 25 hoặc 30 nm [@baumann1997]. Một mạch *đơn* thì hầu như không cứng chút nào. $P$ của nó nhỏ hơn 1 nm [@smithcui1996]. Vậy hai mạch mềm làm nên một chuỗi xoắn cứng. Đó là công của các tấm xếp chồng.

## Từ một sợi đến một búi {#sec:dhm-coil}

Cho sợi dài hơn $P$ nhiều. Hãy coi nó là một chuỗi gồm những đoạn thẳng, mỗi đoạn dài $2P$ và có một hướng mới. Đó là một chuyến đi ngẫu nhiên (@def:stw-random-walk). Người đi bước $N = L/2P$ bước dài $2P$, và trung bình bình phương của quãng đường là $N(2P)^2$:

$$ \langle R^2 \rangle = \frac{L}{2P}(2P)^2 = 2PL , \qquad R \approx \sqrt{2PL} . $$ {#eq:dhm-coil}

$R$ là khoảng cách giữa hai đầu. Bản thân sợi lấp đầy một búi lỏng rộng chừng ấy. Vì sao là $2P$ chứ không phải $P$? Hãy cộng trung bình của cosin trên cả sợi, và thừa số ấy hiện ra [@wikipediawormlikechain2026]. Quy tắc này đúng khi $L$ dài hơn $P$ nhiều. Với gen insulin, dài 475 nm, nó cho 218 nm, và công thức đầy đủ cho 206.

::: example ex:dhm-ball (Quá lớn so với tế bào)
**DNA của *E. coli* có 4,64 triệu cặp. Trong nước muối, búi mà nó làm thành rộng bao nhiêu?** *Trước hết là độ dài, rồi đến quy tắc.*

*Độ dài:* $4{,}64\times10^6 \times 0{,}332$ nm = 1,54 mm.

*Búi:* $R = \sqrt{2 \times 50\ \text{nm} \times 1{,}54\times10^6\ \text{nm}} = \sqrt{1{,}54\times10^8}$ nm = 12 400 nm = 12 µm.

*So sánh.* Tế bào dài khoảng 2 µm [@wikipediaecoli2026]. Búi rộng gấp sáu lần chiều dài của tế bào, và sợi dài gấp 770 lần tế bào.

*Con số này tốt đến đâu?* Ta đã quên hai điều. DNA của *E. coli* là một vòng, và một vòng làm thành một búi nhỏ hơn. Và một sợi không thể đi xuyên qua chính nó, điều này làm búi lớn hơn. Vậy đây là một ước lượng: *khoảng mười micrômét*, chứ không phải hai.
:::

::: figure fig:dhm-ball-and-cell {fig=b3-02-ball-and-cell width=1}
Búi lỏng của DNA *E. coli* và tế bào mà nó từ đó ra, theo cùng một tỉ lệ. Đường đi được tính một cách ngẫu nhiên với 2000 bước và không phải đường đi của một phân tử thật.
:::

@fig:dhm-ball-and-cell cho thấy một câu đố mà chương này không giải được. DNA nằm trong tế bào, nên phải có thứ gì giữ nó gọn lại và trả giá cho việc ấy. Búi không tự co lại: số cách nằm lỏng nhiều hơn hẳn số cách nằm chặt, và phosphate nào cũng đẩy. Trên những trang này, bạn đã gặp hai thứ giúp được: các ion mang nhiều điện tích, và việc quấn. Chương 3 bắt đầu từ đây.

## Kéo {#sec:dhm-pull}

Hãy kéo hai đầu của búi. Lúc đầu, sợi nhường bước gần như không cần lực nào. Bạn không kéo dãn vật liệu. Bạn đang lấy bớt những cách nằm mà nó được chọn, như khi bạn kéo một sợi dây chun. Lực đáng kể là $kT/P$, năng lượng nhiệt chia cho độ dài giữ hướng:

$$ \frac{kT}{P} = \frac{\qty{4.1}{}\times10^{-21}\ \text{J}}{50\times10^{-9}\ \text{m}} = 8\times10^{-14}\ \text{N} = \qty{0.08}{}\ \text{pN} . $$

Lực này xấp xỉ trọng lượng của mười tế bào *E. coli*. Với vài piconiutơn, sợi đã gần thẳng. Rồi trong một quãng dài, không có gì nhiều xảy ra. Và ở 65 pN, nó nhường bước đột ngột, dài thêm 70 phần trăm [@smithcui1996].

Con số ấy có hợp với bảng của chúng ta không? Công là lực nhân với quãng đường. Với một cặp, quãng đường là $0{,}7 \times 0{,}332 = 0{,}23$ nm, và công là $65\times10^{-12} \times 0{,}23\times10^{-9} = 1{,}5\times10^{-20}$ J. Với một mol cặp, đó là 9,1 kJ. Mười loại bậc nằm giữa 2,5 và 9,4 kJ/mol. *Một con số đến từ nhiệt và con số kia đến từ một cú kéo, và chúng cùng cỡ với nhau.*

Vậy đây là phiếu dữ liệu của vật liệu. Các chồng tấm giữ nó lại. Muối giữ cho nó yên ổn. Nó mở ra ở những chỗ yếu, nó cứng trong phạm vi 150 cặp và mềm khi dài hơn thế, và một cặp sai làm nó tốn vài kilôjun. Không điều nào trong số ấy cần đến một người đọc. Nhưng điều nào cũng sẽ có một người đọc *dùng* đến.

::: check chk:dhm-thread
1. Một đoạn 30 cặp là một cái que hay một mớ uốn lượn?
2. Một sợi dài gấp bốn lần một sợi khác. Búi của nó rộng hơn bao nhiêu lần?
3. Một mạch đơn có $P$ dưới 1 nm, còn chuỗi xoắn có 50 nm. Một DNA dài sẽ trông ra sao nếu một đoạn ở giữa nó mở ra?
4. Một hình vẽ tế bào cho thấy DNA là một nút nhỏ và lỏng ở giữa, quanh nó còn rất nhiều chỗ trống. Hình này sai ở đâu?
:::
