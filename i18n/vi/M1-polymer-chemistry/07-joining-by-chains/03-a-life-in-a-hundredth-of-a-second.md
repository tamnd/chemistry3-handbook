---
title: Một đời trong vài phần trăm giây
source: content/M1-polymer-chemistry/07-joining-by-chains/03-a-life-in-a-hundredth-of-a-second.md
source_hash: d23590aa
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng ta biết có bao nhiêu mạch đang sống, và biết mỗi giây có bao nhiêu mạch chết. Vậy ta cũng biết một mạch sống bao lâu. Bạn đã làm phép tính này với cái bồn: lượng tồn là dòng nhân với thời gian ở lại (@sec:nev-stock).

## Nó sống bao lâu? {#sec:rdc-life}

Lượng tồn là $[\mathrm{M}\bullet]$, và dòng đi qua nó là tốc độ của các cái chết, $2k_\mathrm{t}[\mathrm{M}\bullet]^2$. Vậy thời gian sống trung bình là

$$ \tau = \frac{[\mathrm{M}\bullet]}{2k_\mathrm{t}[\mathrm{M}\bullet]^2} = \frac{1}{2k_\mathrm{t}[\mathrm{M}\bullet]} . $$ {#eq:rdc-life}

::: example ex:rdc-one-life (Một đời)
*Styrene.* $\tau = 1/(2 \times 3{,}95 \times 10^{8} \times 2{,}98 \times 10^{-8}) = \qty{0.042}{s}$.

*Methyl methacrylate.* 0,086 s. *Dodecyl methacrylate.* 0,19 s.

*Trong thời gian ấy nó làm gì?* Quanh một gốc của styrene có 0,67 mol/L monomer. Mỗi giây nó nhận $k_\mathrm{p}[\mathrm{M}] = 341 \times 0{,}67 = 228$ đơn vị, tức là cứ 4,4 phần nghìn giây một đơn vị. Trong cả đời nó, đó là $228 \times 0{,}0424 = 9{,}7$ đơn vị.

*Nhìn lại.* Một mạch styrene ra đời, nhận mười đơn vị rồi chết, tất cả trong vòng một phần hai mươi giây. Còn phản ứng thì chạy hàng giờ.
:::

::: figure fig:rdc-one-hour {fig=m1-07-one-hour-of-short-lives width=1}
Bốn mươi đời trong một giờ, mỗi hàng một đời, chọn ngẫu nhiên. Mỗi đời được vẽ bằng một chấm rộng hơn thật khoảng 600 lần. Nếu vẽ đúng bề rộng thì không máy in nào in ra được.
:::

Hãy dành một phút cho @fig:rdc-one-hour. Một giờ chứa được 85 000 đời như thế, đời này nối tiếp đời kia. Một mạch ra đời trong phút đầu tiên đã chết được 59 phút. Nó không lớn thêm nữa, và nó sẽ không thức dậy. Các mạch bạn tìm thấy trong bình sau một giờ gần như đều đã chết, và chúng được làm ra từng mạch một, suốt cả giờ. *Đây* là bức tranh cần giữ lại. Các mạch không cùng nhau lớn lên. Chúng được làm ra mạch này sau mạch kia, mỗi mạch trong một khoảnh khắc.

::: figure fig:rdc-life-steps {fig=m1-07-life-of-one-radical interactive=life-of-one-radical width=1}
**Đi từng bước qua một đời.** Một gốc tự do khởi đầu, nhận hết đơn vị này đến đơn vị khác, và gặp một mạch thứ hai. Hãy đọc đồng hồ ở dưới hình. Các con số là giá trị trung bình của mô hình cho styrene ở 60 °C. Trong một cái bình thật, các khoảng cách không đều nhau.
:::

## Số đơn vị cho mỗi lần khởi đầu {#sec:rdc-units}

::: derivation der:rdc-units-per-start (Số đơn vị cho mỗi lần khởi đầu) {lean="none: tỉ số của hai tốc độ"}
Chừng nào còn sống, một gốc tự do nhận đơn vị với tốc độ $k_\mathrm{p}[\mathrm{M}]$. Vậy một lần khởi đầu cho trung bình
$$ \nu = k_\mathrm{p}[\mathrm{M}] \, \tau = \frac{k_\mathrm{p}[\mathrm{M}]}{2k_\mathrm{t}[\mathrm{M}\bullet]} $$ {#eq:rdc-units}
đơn vị. Đó cũng là tốc độ của sự lớn lên chia cho tốc độ của các cái chết.
:::

Tập P4 cũng có một độ dài dây chuyền, và ở đó các vòng quay được đếm cho một lần khởi đầu có *hai* gốc tự do (@def:whl-chain-length). $\nu$ của chúng ta đếm chúng cho một gốc. Vậy con số của P4 là $2\nu$.

::: figure fig:rdc-three-lives {fig=m1-07-three-monomers-three-lives width=1}
Ba monomer trong cùng một dung dịch, ở 60 °C: thời gian sống của một mạch, số đơn vị nó nhận mỗi giây, và tích của hai số ấy. Tính từ các hằng số của bài báo.
:::

Vì sao dodecyl methacrylate cho những mạch dài đến thế (@fig:rdc-three-lives)? Gốc của nó lớn nhanh gần gấp bốn gốc của styrene. Nhưng nó cũng sống lâu hơn gấp bốn lần, và đó là phần lớn hơn. Lí do mà các nhà hoá học thường nêu là những cái đuôi dài cồng kềnh: hai đầu mạch như thế tiến lại gần nhau rất chậm trong chất lỏng. Ai không gặp ai thì sống lâu.

## Từng đôi hay một mình? {#sec:rdc-pairs}

$\nu$ chưa phải là độ dài của một mạch mà bạn lấy ra khỏi bình. Độ dài ấy còn tuỳ vào khoảnh khắc cuối cùng.

::: law law:rdc-pairs-or-single (Từng đôi hay một mình) {lean="none: một phép đếm các mạch"}
Nếu mọi mạch kết thúc bằng cách nối với nhau thì một mạch chết có các đơn vị của hai lần khởi đầu, $X_\mathrm{n} = 2\nu$. Nếu mọi mạch kết thúc bằng cách trao một nguyên tử hydrogen thì nó có các đơn vị của một lần, $X_\mathrm{n} = \nu$. Nếu phần $\lambda$ của các cái chết có trao một nguyên tử hydrogen thì
$$ X_\mathrm{n} = \frac{2\nu}{1 + \lambda} . $$ {#eq:rdc-pairs}
:::

Quy tắc này là một phép đếm. Một cái chết lấy hai gốc tự do, cả hai có tổng cộng $2\nu$ đơn vị. Từ đó đi ra một mạch chết, hoặc hai. Tính trung bình là $1 + \lambda$ mạch.

::: example ex:rdc-pairs (Chúng dài bao nhiêu?)
*Styrene.* $\nu = 9{,}7$ và $\lambda = 0{,}1$ cho $X_\mathrm{n} = 2 \times 9{,}7/1{,}1 = 17{,}6$ đơn vị.

*Methyl methacrylate.* $\nu = 48$ và $\lambda = 0{,}63$ cho $X_\mathrm{n} = 96/1{,}63 = 59$ đơn vị.

*Dodecyl methacrylate.* $\nu = 163$, và với cùng $\lambda$ ấy ta được 199 đơn vị. Bài báo cũng lấy 0,63 cho chất này, và nói rằng đó là một giả thiết.

*Nhìn lại.* Bài báo có 18, 59 và 199 trong bảng của nó [@alghamdi2024]. Điều đó không chứng minh rằng chúng ta đúng. Các tác giả không đếm những mạch này. Họ tính độ dài, với cùng phương trình và cùng hằng số. Cái họ *đo* là đường cong của các khối lượng từ một cột gel (Chương 3), và họ xem đỉnh của nó dời đi thế nào khi ấm lên. Chúng ta sẽ gặp điều này ở @sec:rdc-heat.
:::

Mười tám đơn vị là một mạch ngắn. Không thể làm chiếc cốc nào từ nó. Dung dịch trong thí nghiệm này được cố ý pha loãng và có nhiều chất khơi mào, vì các tác giả muốn có mạch ngắn.

::: example ex:rdc-thousand (Một nghìn trong một phần ba giây)
*Chúng ta muốn kiểm tra.* Điều nói ở trang đầu: một nghìn đơn vị trong một phần ba giây, và chưa đến một phần trăm sau một giờ.

*Styrene nguyên chất.* Một lít có 8,35 mol. Mỗi giây một gốc tự do nhận $341 \times 8{,}35 = 2850$ đơn vị. Với 1000 đơn vị nó cần 0,35 s.

*Cái bình.* Nếu mỗi gốc sống 0,35 s thì mực là $[\mathrm{M}\bullet] = 1/(2k_\mathrm{t}\tau) = \qty{3.6e-9}{mol/L}$. Monomer mất đi với $k_\mathrm{p}[\mathrm{M}\bullet] = \qty{1.2e-6}{1/s}$. Trong một giờ, đó là 0,44 phần trăm.

*Nhìn lại.* Chúng ta đã giữ các hằng số của dung dịch loãng. Trong một chất lỏng đặc dần, các mạch dài khó gặp nhau hơn, nên chúng sống lâu hơn. Các con số cho thấy độ lớn của mọi thứ, và không hơn.
:::

## Hai câu chuyện của độ dài {#sec:rdc-two-histories}

::: figure fig:rdc-two-histories {fig=m1-07-length-against-conversion-twice width=1}
Độ dài trung bình của mọi mạch đã được làm ra, theo phần các liên kết nối hoặc các đơn vị đã phản ứng. Kiểu từng bước bắt đầu ở một và vọt lên ở cuối. Kiểu dây chuyền có mặt ngay lập tức và giảm một chút. Kết quả tính: $X_\mathrm{n} = 1/(1-p)$ của Chương 4 cho kiểu thứ nhất, bình đựng styrene cho kiểu thứ hai, với chất khơi mào không đổi.
:::

Hãy lấy một mẫu ở 1 phần trăm, ở 10, ở 50, và mỗi lần đo độ dài trung bình. Nếu các điểm bắt đầu ở cao và ở lại đó thì các mạch đã được làm ra từng mạch một. Nếu chúng nằm sát đáy trong một thời gian dài thì tất cả đã cùng nhau lớn lên. Một đồ thị là đủ để phân biệt hai kiểu (@fig:rdc-two-histories).

Vì sao đường xanh lam giảm một chút? Monomer ít dần, nên trong đời mình một gốc tự do nhận được ít đơn vị hơn. Khi còn một nửa monomer, một mạch mới chỉ dài bằng một nửa những mạch đầu tiên. Các mạch cũ vẫn còn đó, nên trung bình giảm chậm hơn.

::: check chk:rdc-which-growth (Lớn lên theo kiểu nào?)
::: figure fig:rdc-check-growth {fig=m1-07-check-which-growth width=0.85}
Độ dài trung bình theo độ chuyển hoá của ba mẫu. Các đường cong do chúng tôi đặt ra.
:::

1. Trong ba đường cong của @fig:rdc-check-growth, đường nào là kiểu từng bước? Đường nào là kiểu dây chuyền với những đời ngắn?
2. Đường thứ ba là một đường thẳng đi qua 0. Mọi mạch đều sống từ đầu đến cuối. Chúng lớn lên thế nào? (Chương 10 có những mạch như thế.)
3. Với đường nào trong ba đường, ở 20 phần trăm bạn tìm thấy nhiều monomer *và* mạch dài?
:::
