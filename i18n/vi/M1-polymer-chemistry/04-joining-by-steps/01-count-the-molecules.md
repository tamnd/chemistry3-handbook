---
title: Đếm các phân tử
source: content/M1-polymer-chemistry/04-joining-by-steps/01-count-the-molecules.md
source_hash: 3d48cb6d
translator: agent:vi-2026-12
reviewed_by: ""
---

Tập O2 đã cho thấy một liên kết nối hình thành ra sao. Một nhóm acid gặp một amine (amin) hoặc một alcohol, và một phân tử nước rời đi (@sec:acy-nylon). Trong chương này liên kết nối lúc nào cũng là một thứ ấy. Ta hỏi điều gì xảy ra khi nó hình thành một trăm lần.

::: figure fig:stg-one-link-one-water {fig=m1-04-one-link-one-water width=1}
Một liên kết nối. Mỗi bên có một đầu thứ hai, và đầu ấy vẫn tự do. Các nguyên tử rời đi thành nước được đánh dấu.
:::

## Một đầu hay hai đầu {#sec:stg-one-end-or-two}

Hãy nhìn hai bên của @fig:stg-two-ends-or-one. Ethanol (etanol) có một nhóm alcohol và ethanoic acid (axit etanoic) có một nhóm acid. Khi chúng đã nối với nhau, sản phẩm không còn đầu nào để đi tiếp. Câu chuyện hết sau một bước.

Bây giờ hãy lấy những chất có hai nhóm. Sản phẩm của bước đầu lại có hai đầu. Vậy nó nối tiếp được, và sản phẩm của bước này cũng thế.

::: figure fig:stg-two-ends-or-one {fig=m1-04-two-ends-or-one width=1}
Bên trái: các phân tử có một nhóm. Sau một liên kết nối thì không còn gì nối được nữa. Bên phải: các phân tử có hai nhóm. Sau mỗi liên kết nối vẫn còn hai đầu tự do.
:::

Phân tử nào đến tiếp theo? Đây là chỗ mà phần lớn mọi người đi lạc. Họ hình dung một mạch ăn hết phân tử nhỏ này đến phân tử nhỏ khác. Nhưng một nhóm acid không biết ở phía bên kia của mình có gì. Nó nối với bất cứ nhóm alcohol nào nó gặp, ở một phân tử đơn lẻ, ở một mạch ngắn hay ở một mạch dài.

::: definition def:stg-step-growth (Sự polymer hoá từng bước) {lean="none: một định nghĩa"}
Trong **sự polymer hoá từng bước**, hai phân tử bất kì nối được với nhau khi một đầu của phân tử này khớp với một đầu của phân tử kia. Phân tử đơn lẻ, mạch ngắn và mạch dài đều tham gia theo cùng một cách.
:::

Từ đây có hai cách nói giúp ta. Một [đơn vị]{.idx} là cái mà một [[monomer>|monomer]] trở thành trong mạch. Và ta coi cả một phân tử đơn lẻ là một "mạch" có một đơn vị. Nghe hơi lạ, nhưng nhờ thế mà dễ đếm.

Trong nylon 6,6 hai monomer thay phiên nhau, nên một mắt xích của công thức có hai đơn vị. Hãy để ý hệ số hai này. Đã có hơn một cuốn sách đánh rơi nó.

## Mỗi liên kết nối lấy đi một phân tử {#sec:stg-each-link}

Hãy đặt 20 phân tử lên bàn. Tạo một liên kết nối. Bây giờ có bao nhiêu phân tử? Mười chín, vì hai phân tử đã thành một. Tạo thêm một liên kết nối nữa thì còn mười tám. Liên kết ấy nối hai phân tử đơn lẻ hay nối hai mạch dài thì cũng thế (@fig:stg-each-link-one-molecule-less).

::: figure fig:stg-each-link-one-molecule-less {fig=m1-04-each-link-one-molecule-less width=1}
Vẫn 20 đơn vị ấy với 0, 5, 10 và 15 liên kết nối. Số phân tử còn lại là 20, 15, 10 và 5. Nước rời đi thì không vẽ.
:::

| Liên kết nối | Phân tử còn lại | Số đơn vị trung bình của một mạch |
| --- | --- | --- |
| 0 | 20 | 1 |
| 5 | 15 | 1,33 |
| 10 | 10 | 2 |
| 15 | 5 | 4 |
| 18 | 2 | 10 |
| 19 | 1 | 20 |

Table: Hai mươi đơn vị trên bàn. Mười liên kết nối đầu tiên đưa trung bình từ 1 lên 2. Liên kết nối cuối cùng đưa nó từ 10 lên 20.

Cả chương nằm trong cái bảng này. Nước không được đếm vào số phân tử, vì nó rời đi.

::: derivation der:stg-count-the-molecules (Độ dài trung bình từ số liên kết nối) {lean="none: phép đếm các mẩu và các liên kết nối; bài chính nói khi nào nó đúng"}
*Lúc đầu.* Có $N_0$ phân tử, và mỗi phân tử có hai đầu nối được. Vậy có $2N_0$ đầu. Hai loại đầu có số lượng bằng nhau.

*Liên kết nối.* Một phần $p$ của các đầu đã phản ứng. Đó là $2N_0p$ đầu. Một liên kết nối dùng hai đầu, nên có $N_0p$ liên kết nối.

*Phân tử.* Mỗi liên kết nối đã làm hai phân tử thành một. Vậy số phân tử là
$$ N = N_0 - N_0p = N_0(1 - p). $$ {#eq:stg-molecules}

*Trung bình.* $N_0$ đơn vị vẫn còn đó, chia cho $N$ mạch. Trung bình là số đơn vị chia cho số mạch:
$$ X_\mathrm{n} = \frac{N_0}{N} = \frac{1}{1-p}. $$ {#eq:stg-carothers}
:::

Chữ $p$ là [độ chuyển hoá]{.idx}: phần các đầu đã phản ứng. Nó không phải là áp suất. Wallace Carothers đã viết ra phép đếm kiểu này cho những mạch dài đầu tiên mà người ta cố ý làm ra, và phương trình mang tên ông [@wikipediacarotherseq2026].

::: law law:stg-carothers (Phương trình Carothers) {lean="none: suy ra từ phép đếm các liên kết nối"}
Khi mọi phân tử có hai đầu nối được, và hai loại đầu có số lượng bằng nhau, thì số đơn vị trung bình của một mạch là $X_\mathrm{n} = 1/(1-p)$. Đó là **phương trình Carothers**. Nó đúng chừng nào không có mạch nào khép thành vòng.
:::

Vì sao có câu cuối? Một mạch có thể cắn vào đuôi của chính mình. Liên kết nối ấy dùng hai đầu mà không làm bớt đi phân tử nào. Các vòng năm hoặc sáu nguyên tử hình thành dễ dàng. Các đơn vị của nylon và của polyester thì quá dài hoặc quá cứng để làm thế, nên chỉ một phần nhỏ các liên kết nối đi vào những vòng lớn hơn. Ta bỏ chúng ra ngoài.

Có một con đường thứ hai đến cùng kết quả ấy, và nó thường là đường tốt hơn. *Hãy đếm các đầu.* Mỗi mạch hở có hai đầu chưa phản ứng. Với 1000 đơn vị và 20 đầu tự do thì bạn có 10 mạch, vậy trung bình là 100 đơn vị. Bạn không cần biết độ chuyển hoá. Nhà hoá học nào đo được số đầu tự do của một mẫu thì biết độ dài trung bình.

Vậy còn lời dự đoán thì sao? Trong 100 liên kết nối có thể có, 90 đã hình thành. Khi ấy còn lại 10 phân tử, và chúng chia nhau 100 đơn vị. Trung bình là 10, câu trả lời C. Ai nói A thì đang nghĩ đến một mạch duy nhất đã dài thêm 90 lần. Nhưng phần lớn các liên kết nối đã nối những mẩu nhỏ.

::: figure fig:stg-who-joins-whom {fig=m1-04-who-joins-whom width=1}
Một đám đông 100 đơn vị sau 50, 80, 90 và 95 liên kết nối. Mỗi ô vuông là một đơn vị, và các ô liền nhau trong một hàng là một mạch. Một chương trình đã bốc thăm chọn những đầu tự do nối với nhau. Mô phỏng.
:::

Trong @fig:stg-who-joins-whom bạn thấy cùng một đám đông bốn lần. Sau 50 liên kết nối có những cặp đôi, những bộ ba, và vẫn còn nhiều đơn vị đơn lẻ. Sau 80 liên kết nối, các đơn vị đơn lẻ gần như đã hết, thế mà không mạch nào dài. Các mạch dài chỉ đến vào lúc cuối, khi mạch nối với mạch.

## Bốn con số {#sec:stg-four-numbers}

Một độ dài tính bằng đơn vị trở thành khối lượng mol khi bạn nhân nó với khối lượng trung bình của một đơn vị, $M_0$. Với nylon 6,6, mắt xích có 226,32 g/mol và gồm hai đơn vị, vậy $M_0 = \qty{113.16}{g/mol}$. Polyester của chai nước và áo khoác là PET, nó có 192,17 g/mol cho hai đơn vị, vậy $M_0 = \qty{96.09}{g/mol}$.

::: example ex:stg-four-conversions (Bốn độ chuyển hoá)
Ở 90, 95, 99 và 99,5 phần trăm thì mạch dài bao nhiêu?

| $p$ | $1 - p$ | $X_\mathrm{n}$ | $M_\mathrm{n}$ của nylon 6,6, g/mol | $M_\mathrm{n}$ của PET, g/mol |
| --- | --- | --- | --- | --- |
| 0,90 | 0,10 | 10 | 1132 | 961 |
| 0,95 | 0,05 | 20 | 2263 | 1922 |
| 0,99 | 0,01 | 100 | 11 316 | 9609 |
| 0,995 | 0,005 | 200 | 22 632 | 19 217 |

Các nhóm cuối mạch được bỏ ra ngoài. Ở 200 đơn vị, chúng chiếm chưa đến một phần mười của một phần trăm khối lượng.
:::

Bây giờ bạn trả lời được câu hỏi mở đầu. Ở 95 phần trăm, mạch trung bình có 20 đơn vị. Ở 99,5 phần trăm, nó có 200. Bốn phẩy năm phần trăm cuối cùng đã làm mạch dài gấp mười.

Một mạch phải dài bao nhiêu thì làm được sợi? Năm 1930 nhóm của Carothers làm ra một polyester có khoảng 12 000 g/mol. Khi nóng chảy, nó kéo được thành sợi, còn các polyester trước đó của họ đã dừng ở gần 4000 [@wikipediacarothers2026]. Hãy coi con số 12 000 là một cột mốc trên đường, đừng coi là một biên giới. Với nylon nó nghĩa là khoảng 106 đơn vị, tức là độ chuyển hoá 99,1 phần trăm.

Các trung bình của Chương 3 trở lại ở đây. $M_\mathrm{n}$ là [[number-average-molar-mass>|trung bình số]] của mẫu này. Phương trình Carothers không nói gì về việc các độ dài trải ra quanh nó như thế nào. Đó là câu hỏi của Chương 5.

::: figure fig:stg-check-how-many-molecules {fig=m1-04-check-how-many-molecules width=0.9}
Một đám đông nhỏ cho câu hỏi đầu tiên. Mỗi ô vuông là một đơn vị, và các ô liền nhau trong một hàng thì đã nối với nhau.
:::

::: check chk:stg-count-the-molecules
1. Hãy nhìn @fig:stg-check-how-many-molecules. Có bao nhiêu đơn vị, bao nhiêu phân tử và bao nhiêu liên kết nối? $p$ là bao nhiêu, và độ dài trung bình là bao nhiêu?
2. Trong một bình có 1000 đơn vị thì có 1000 đầu tự do. Độ dài trung bình là bao nhiêu? $p$ là bao nhiêu?
3. Một mạch 30 đơn vị nối với một mạch 50 đơn vị. Ở một góc khác, hai phân tử đơn lẻ nối với nhau. Sự kiện nào trong hai sự kiện làm độ dài trung bình của mẫu thay đổi nhiều hơn?
4. Có người thêm một giọt ethanol vào bình. Vì sao cuối cùng các mạch lại ngắn hơn, dù phân tử ethanol thì nhỏ?
:::
