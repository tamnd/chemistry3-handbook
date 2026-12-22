---
title: Mol
source: content/P1-general-chemistry-the-structure-of-matter/02-counting-by-weighing/02-the-mole.md
source_hash: 19c63f44
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta đang có một dãy đống nhỏ: 1,008 g hydrogen, 12,011 g carbon, 15,999 g oxygen, 55,845 g sắt. Đống nào cũng có cùng số nguyên tử. Số ấy là bao nhiêu?

Hãy làm như với túi xu: chia khối lượng của cả đống cho khối lượng của một cái. Với carbon, cả đống là 12,011 g, còn một nguyên tử trung bình là 12,011 u. Vậy ta cần thêm một dữ kiện: 1 u nặng bao nhiêu gam? Người ta đã đo được. Một u bằng $\const[4]{m_u}$, và một kilôgam có 1000 g, nên

$$ \qty{1}{u} = \qty{1.661e-24}{}\ \unit{g}. $$

Con số này khó hình dung, và bạn cũng không cần cố. Viết đầy đủ thì sau dấu phẩy có 23 số không rồi mới đến chữ số khác không đầu tiên. Lúc này bạn cứ tạm tin nó, như tin khối lượng in trên gói bột mì. Ở mục cuối chương, bạn sẽ tự đo chính con số ấy bằng một viên pin và một ống tiêm.

::: derivation der:mol-gram-bridge (Vì sao các chữ số trùng nhau) {lean="none: một phép chia, trong đó một thừa số giản ước"}
Cho một nguyên tử có khối lượng $a \times \qty{1}{u}$. Với carbon, $a$ là 12,011. Lấy một đống có đúng những chữ số ấy nhưng tính bằng gam, $a \times \qty{1}{g}$. Số nguyên tử trong đống là
$$ N = \frac{a \times \qty{1}{g}}{a \times \qty{1}{u}} = \frac{\qty{1}{g}}{\qty{1}{u}} = \frac{1}{\qty{1.66054e-24}{}} = \qty{6.022e23}{}. $$ {#eq:mol-gram-bridge}
Thừa số $a$ giản ước. Vậy số này không phụ thuộc vào loại nguyên tử.
:::

Đó là số đếm của cả dãy: 602 200 000 000 000 000 000 000. Nó không phải bí mật của tự nhiên. Nó cho biết 1 g gồm bao nhiêu lần 1 u, cũng như số 1000 cho biết một kilôgam gồm bao nhiêu gam. Nếu các nhà hoá học đã quen cân bằng ounce (aoxơ) thì họ sẽ có một con số khác, còn nguyên tử thì vẫn thế.

Hãy nhìn nó trên một cây thước trong @fig:mol-gram-bridge. Mỗi nấc sang phải là khối lượng tăng gấp mười. Mũi tên là số lần trong @eq:mol-gram-bridge. Nó dài như nhau với nguyên tử nhẹ cũng như nguyên tử nặng. Nó bắt đầu ở những khối lượng không ai cảm nhận được, và kết thúc ở chỗ cân nhà bếp làm việc được.

::: figure fig:mol-gram-bridge {fig=p1-02-gram-bridge width=1 interactive=gram-bridge}
Từ một nguyên tử đến một đống cân được. Thước trên tính bằng u, thước dưới tính bằng g. Hai đường nét đứt là 1 u và 1 g. Từ 0,0001 g trở lên, trong phần tô màu, cân phòng thí nghiệm cảm nhận được khối lượng.
:::

## Một từ cho con số ấy

Người bán hàng không nói "mười hai quả trứng, mười hai cái bánh, mười hai cây nến". Họ nói mỗi thứ một tá. Nhà hoá học cũng có một từ như vậy cho một con số lớn hơn nhiều.

::: definition def:mol-mole (Mol) {lean="none: một định nghĩa, không có gì phải chứng minh"}
Một **mol** của một thứ là đúng $6{,}022\,140\,76\times10^{23}$ cái của thứ ấy. Đơn vị này viết là \unit{mol}. Số mol mà bạn có là **lượng chất** $n$. **Hằng số Avogadro** $N_\mathrm{A} = \const[4]{N_A}$ là số cái trong mỗi mol. Vậy số cái $N$ và lượng chất $n$ của chúng liên hệ với nhau bằng
$$ N = n\,N_\mathrm{A}. $$ {#eq:mol-count}
:::

Hãy đọc @eq:mol-count với trứng: 3 tá nhân 12 quả mỗi tá là 36 quả. Với nguyên tử: $\qty{3}{mol} \times \const[4]{N_A} = 1{,}8\times10^{24}$ nguyên tử. Vẫn bước tính ấy, chỉ có con số lớn hơn.

Mà lớn đến đâu? Hãy cho tất cả mọi người trên Trái Đất, 8,2 tỉ người [@un2024], cùng đếm. Mỗi người mỗi giây đếm một cái, cả ngày lẫn đêm. Ngay giây đầu tiên họ đã đếm được hơn tám tỉ. Trong @fig:mol-how-long-to-count bạn có thể theo dõi họ. Sau 2026 năm, họ có chưa đến một phần nghìn mol. Phải 2,3 triệu năm họ mới đếm xong.

::: figure fig:mol-how-long-to-count {fig=p1-02-how-long-to-count width=1}
Cả nhân loại cùng đếm, mỗi người mỗi giây một cái. Mỗi vạch trên thước gấp một trăm lần vạch trước. Tính cho 8,2 tỉ người.
:::

Bây giờ đặt con số ấy lên bàn bếp. Trong @fig:mol-one-mole-of-six-things, mỗi khối có một mol. Một mol nước chỉ là một ngụm nhỏ, 18 g. Một mol đường nặng một phần ba kilôgam. Số phân tử bằng nhau, còn khối lượng gấp 19 lần.

::: figure fig:mol-one-mole-of-six-things {fig=p1-02-one-mole-of-six-things width=1}
Một mol của sáu thứ, mỗi thứ ép thành khối lập phương không có kẽ hở, đặt cạnh một đồng xu một euro. Tất cả vẽ theo cùng một tỉ lệ. Khối lượng lấy từ bảng nguyên tử khối, cạnh tính từ khối lượng riêng của PubChem [@pubchem2026].
:::

Các khối lượng ấy ở đâu ra? Một phân tử nước có hai nguyên tử hydrogen và một nguyên tử oxygen, nên nó nặng $2 \times 1{,}008 + 15{,}999 = 18{,}015$ u. Theo @eq:mol-gram-bridge, một mol nước nặng 18,015 g. Với đường, $\ce{C12H22O11}$, tổng là 342,30 u, và một mol nặng 342,30 g. Chiếc cầu nối u với gam dùng được cho phân tử cũng như cho nguyên tử, vì thừa số $a$ có là bao nhiêu thì cũng giản ước.

::: pitfall pit:mol-mole-of-what (Một mol của cái gì?)
"Một mol oxygen" có thể là hai thứ khác nhau. Một mol *nguyên tử* oxygen nặng 16,00 g. Một mol *phân tử* oxygen, $\ce{O2}$, nặng 32,00 g, vì mỗi phân tử có hai nguyên tử. Một tá chiếc găng và một tá đôi găng cũng dễ lẫn như thế. Vậy lúc nào cũng phải nói rõ bạn đếm cái gì, hoặc viết công thức: \qty{1}{mol} $\ce{O2}$. @fig:mol-atom-molecule-mole cho ba câu trả lời.
:::

::: figure fig:mol-atom-molecule-mole {fig=p1-02-atom-molecule-mole width=1}
Mỗi ô có sáu đơn vị, và có ba loại đơn vị. Muối ăn không có phân tử. Với muối, ta đếm từng cặp, một ion sodium nhỏ với một ion chloride (clorua) to. Kích thước không theo tỉ lệ.
:::

## Từ gam đến mol đến số hạt

Bây giờ bạn có hai bước, bước nào cũng là một phép chia hay phép nhân đã quen từ chuyện đồng xu.

1. Từ gam đến mol: chia khối lượng cho khối lượng của một mol.
2. Từ mol đến số hạt: nhân với $N_\mathrm{A}$.

Muốn đi ngược lại thì đảo từng bước. Hãy thử với thìa muối ở đầu chương.

::: example ex:mol-salt-spoon (Trong một thìa cà phê muối có bao nhiêu ion?)
Thìa đựng $m = \qty{5.00}{g}$ $\ce{NaCl}$. Một cặp ion nặng $22{,}990 + 35{,}45 = 58{,}44$ u, nên một mol cặp nặng 58,44 g. Lượng chất là
$$ n = \frac{\qty{5.00}{g}}{\qty{58.44}{g/mol}} = \qty{0.0856}{mol}. $$
Số cặp là
$$ N = n\,N_\mathrm{A} = \frac{\qty{5.00}{g}}{\qty{58.44}{g/mol}} \times \const[4]{N_A} = \qty{5.15e22}{}. $$
Mỗi cặp có hai ion, vậy trong thìa có $1{,}03\times10^{23}$ ion.
:::

Lúc nãy bạn chọn câu nào? Một nghìn tỉ cho mỗi người thì tất cả là $8\times10^{21}$. Thìa muối có hơn mười lần số ấy, vậy câu thứ ba đúng. @fig:mol-three-views-mole vẽ thìa muối theo ba cách nhìn của nhà hoá học.

::: figure fig:mol-three-views-mole {fig=p1-02-three-views-mole width=1}
Năm gam muối theo ba cách nhìn. Mol nối chúng lại: bạn cân ở hình bên trái và đếm ở hình giữa. Các ion ở hình giữa không vẽ theo tỉ lệ.
:::

Một lượng nhỏ như \qty{0.0856}{mol} chẳng có gì lạ. Nó là một phần của mol, như bốn quả trứng là một phần ba tá.

::: example ex:mol-sugar-cube (Một viên đường)
Một viên đường nặng $m = \qty{4.00}{g}$, và một mol $\ce{C12H22O11}$ nặng 342,30 g. Vậy
$$ n = \frac{\qty{4.00}{g}}{\qty{342.30}{g/mol}} = \qty{0.01169}{mol}, \qquad N = \frac{\qty{4.00}{g}}{\qty{342.30}{g/mol}} \times \const[4]{N_A} = \qty{7.04e21}{}. $$
Viên đường nặng gần bằng thìa muối, nhưng có ít đơn vị hơn nhiều, vì mỗi đơn vị của nó nặng.
:::

::: example ex:mol-nail (Một cái đinh sắt)
Một cái đinh nặng $m = \qty{5.0}{g}$. Ta coi nó là sắt nguyên chất, 55,845 g mỗi mol. Khi đó
$$ n = \frac{\qty{5.0}{g}}{\qty{55.845}{g/mol}} = \qty{0.090}{mol}, \qquad N = \frac{\qty{5.0}{g}}{\qty{55.845}{g/mol}} \times \const[4]{N_A} = \qty{5.4e22}{}. $$
Khối lượng có hai chữ số nên kết quả cũng có hai chữ số.
:::

Hãy trở lại ba dự đoán của bạn. Một mol nước và một mol đường có số phân tử bằng nhau, vì từ mol có nghĩa là thế. Đường có khối lượng lớn hơn, 342,30 g so với 18,015 g. Đường cũng có nhiều nguyên tử hơn: mỗi phân tử có 45, còn nước có 3. Nếu bạn đã viết rằng đường có nhiều phân tử hơn thì bạn đã coi mol là một khối lượng. Mol là một số đếm.

## Năm 2019 người ta đã ấn định điều gì

Vì sao định nghĩa có đúng những chữ số 6,022 140 76 rồi dừng? Vì người ta đã chọn như thế. Từ năm 1971, con số gắn với carbon. Một mol có số đơn vị bằng số nguyên tử trong 12 g carbon-12, một trong các loại carbon [@cgpm1971]. Số ấy phải đo mới biết, và mỗi lần đo tốt hơn lại làm nó nhích đi một chút. Từ ngày 20 tháng 5 năm 2019 thì ngược lại. Con số đã được ấn định, và không ai có thể đo nó chính xác hơn nữa [@cgpm2018].

Cái còn phải đo bây giờ là khối lượng nguyên tử tính bằng gam. Vậy các chữ số tính bằng u và tính bằng gam trùng nhau, nhưng không phải mãi mãi, cũng không phải vì một định luật nào. Ngày nay một mol carbon-12 nặng 12,000 000 0126 g, còn một nguyên tử nặng đúng 12 u [@codata2022]. Hai con số lệch nhau một phần tỉ. Không cái cân nào trong sách này nhận ra được.

::: check chk:the-mole
1. Trong \qty{0.50}{mol} nước có bao nhiêu phân tử? Bao nhiêu nguyên tử?
2. \qty{0.10}{mol} đồng nặng bao nhiêu?
3. Một cốc có 180 g nước. Lượng chất của nước trong cốc là bao nhiêu?
4. Bên nào nhiều nguyên tử hơn: 10 g sắt hay 10 g đồng? Hãy trả lời trước khi bấm máy.
5. Có người nói: "Tôi có một mol hydrogen." Bạn hỏi lại điều gì trước khi ghi khối lượng của nó?
:::
