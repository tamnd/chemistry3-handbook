---
title: Thừa một đầu
source: content/M1-polymer-chemistry/04-joining-by-steps/03-one-end-too-many.md
source_hash: 10bbbe7d
translator: agent:vi-2026-12
reviewed_by: ""
---

Nhà hoá học ở đầu chương có một ngày đẹp trời. Phản ứng của cô đi đến tận đầu cuối cùng: $p = 1$. Bây giờ mạch có dài vô hạn không?

Có, nếu hai loại đầu có số lượng bằng nhau thật đúng. Với hai monomer thì không bao giờ được như thế. Một monomer có hai nhóm acid, monomer kia có hai nhóm amine, và đã có người cân chúng. Cái cân thì có sai số, thứ bột thì ngậm một ít nước, và cái chai thì tinh khiết 99 phần trăm.

## Ai còn thừa lại {#sec:stg-left-over}

Hãy đưa 10 phân tử có hai nhóm acid cho 11 phân tử có hai nhóm amine. Cứ để cho mọi thứ phản ứng được thì phản ứng. Các đầu acid hết trước, cả 20 đầu. Trong 22 đầu amine thì còn hai. Bây giờ mỗi mạch kết thúc bằng một amine ở cả hai phía (@fig:stg-both-ends-the-same-kind). Hai amine không nối với nhau, vậy là mạch thôi lớn.

::: figure fig:stg-both-ends-the-same-kind {fig=m1-04-both-ends-the-same-kind width=1}
Đầu tô kín là acid và đầu để rỗng là amine. Trên: mỗi loại mười phân tử tạo thành một mạch có hai đầu khác nhau, và nó đi tiếp được. Dưới: thừa một phân tử amine thì cả hai đầu đều là đầu rỗng, và không còn gì khớp nữa.
:::

Mười một với mười là 21 đơn vị trong một mạch, và có kiên nhẫn đến đâu nó cũng không dài thêm. Với một chỗ lệch nhỏ hơn thì sao?

Ta cần một con số cho [độ cân đối]{.idx} của các đầu. Hãy gọi nó là $s$: số đầu của loại ít hơn, chia cho số đầu của loại kia. Nó bằng 1 khi hai loại bằng nhau, và nhỏ hơn 1 trong mọi trường hợp khác. Phần lớn các sách viết nó là $r$. Ta để dành $r$ cho một việc khác ở Chương 9.

::: derivation der:stg-balance (Độ dài trung bình khi cân bị lệch) {lean="none: một phép đếm các đầu"}
*Lúc đầu.* Có $N_\mathrm{A}$ đầu của loại thiếu và $N_\mathrm{B}$ đầu của loại kia, với $N_\mathrm{A} = sN_\mathrm{B}$. Mỗi đơn vị có hai đầu, nên có $\tfrac12(N_\mathrm{A} + N_\mathrm{B}) = \tfrac12N_\mathrm{B}(1 + s)$ đơn vị.

*Liên kết nối.* Một phần $p$ của các đầu *thiếu* đã phản ứng. Mỗi liên kết nối lấy mỗi loại một đầu. Vậy mỗi bên mất $psN_\mathrm{B}$ đầu.

*Đầu tự do.* Cái còn lại là
$$ (sN_\mathrm{B} - psN_\mathrm{B}) + (N_\mathrm{B} - psN_\mathrm{B}) = N_\mathrm{B}(1 + s - 2sp). $$

*Mạch.* Hai đầu tự do là một mạch. Vậy số mạch bằng một nửa số ấy, và
$$ X_\mathrm{n} = \frac{\text{đơn vị}}{\text{mạch}} = \frac{1+s}{1+s-2sp}. $$ {#eq:stg-balance}
:::

Hãy thử nó ở cả hai đầu. Với $s = 1$ nó cho $2/(2 - 2p) = 1/(1 - p)$, đúng như phải thế. Và với $p = 1$ nó cho trung bình dài nhất mà chỗ lệch cho phép:
$$ X_\mathrm{n} = \frac{1+s}{1-s}. $$ {#eq:stg-longest}

20 đầu với 22 đầu thì $s = 0{,}909$, và $1{,}909/0{,}091 = 21$. Đó là cái mạch mà ta đã đếm.

| Độ cân đối $s$ | Trung bình dài nhất, $p = 1$ | Trung bình ở $p = 0{,}99$ | Trung bình ở $p = 0{,}95$ |
| --- | --- | --- | --- |
| 1 | không giới hạn | 100 | 20 |
| 0,999 | 1999 | 95 | 19,8 |
| 0,99 | 199 | 67 | 18,3 |
| 0,98 | 99 | 50 | 16,8 |
| 0,95 | 39 | 28 | 13,4 |

Table: Giá của một chỗ lệch. Ở cột cuối, chỗ lệch hầu như không lộ ra. Nó lộ ra khi phản ứng đi xa.

## Hai phần mất cộng lại với nhau {#sec:stg-losses-add}

Bảng này giấu một quy tắc đơn giản. Hãy lật ngược @eq:stg-balance. Một chia cho độ dài là số *mạch tính cho mỗi đơn vị*. Mà số mạch tính cho mỗi đơn vị thì cộng được:
$$ \frac{1}{X_\mathrm{n}} = 1 - \frac{2sp}{1+s} \approx (1-p) + \frac{1-s}{2}. $$ {#eq:stg-add}

Phần thứ nhất là phản ứng chưa đi đến cùng. Phần thứ hai là chỗ lệch. Phép gần đúng này tốt khi cả hai phần đều nhỏ.

::: example ex:stg-one-percent-more (Thừa một phần trăm)
Có người cân thừa một phần trăm amine, nên $s = 0{,}99$. Phản ứng đi đến 99 phần trăm số đầu acid. Mạch dài bao nhiêu?

*Theo phương trình.* $X_\mathrm{n} = 1{,}99/(1{,}99 - 2\times0{,}99\times0{,}99) = 1{,}99/0{,}0298 = 67$.

*Theo quy tắc.* $0{,}010 + 0{,}005 = 0{,}015$ mạch cho mỗi đơn vị, và $1/0{,}015 = 67$.

Không có chỗ lệch thì đã là 100 đơn vị. Khi phản ứng đi tiếp đến 99,9 phần trăm, hai phần là 0,001 và 0,005, và trung bình là 166. Lúc này gần như toàn bộ phần mất là do chỗ lệch.
:::

Quy tắc ấy cho nhà hoá học biết phải làm việc ở đâu. Nếu phần thứ nhất là phần lớn thì cô phải chờ. Nếu phần thứ hai là phần lớn thì chờ là vô ích, và cô cần cân đối hơn.

::: figure fig:stg-price-of-a-slip {fig=m1-04-price-of-a-slip width=1 interactive=one-end-too-many}
Độ dài trung bình theo các đầu tự do của loại thiếu, với năm độ cân đối. Mỗi đường cong đi theo đường thẳng một đoạn rồi ở lại dưới cái trần của riêng nó. Kết quả tính.
:::

Trong @fig:stg-price-of-a-slip bạn thấy một chỗ lệch bắt đầu gây hại ở đâu: khi phần đầu tự do của loại thiếu giảm xuống bằng một nửa phần đầu bị thừa.

## Một muối biết đếm {#sec:stg-salt}

Làm sao có ai cân được hai thứ bột khéo đến mức các đầu khớp nhau tới một phần nghìn? Với nylon 6,6 có một câu trả lời của môn hoá năm thứ nhất. Một monomer là acid và monomer kia là base (bazơ). Cho vào nước cùng nhau, chúng tạo thành một muối. Trong muối này, mỗi phân tử [hexanedioic acid]{.idx} (axit hexanđioic) đã cho hai proton sang một phân tử [hexane-1,6-diamine]{.idx} (hexan-1,6-điamin) (@fig:stg-salt-with-two-ends).

::: figure fig:stg-salt-with-two-ends {fig=m1-04-salt-with-two-ends width=1}
Hai monomer của nylon 6,6 dưới dạng ion của một muối. Mỗi ion có sáu nguyên tử carbon. Các điện tích phải bằng nhau, và thế là các đầu bằng nhau.
:::

Một muối thì toàn bộ không mang điện. Vậy một tinh thể tinh khiết của nó có mỗi phân tử acid một phân tử amine, và sự cân đối đã đúng mà không cần cân. Trong dạng đầu tiên của quy trình, người ta tách riêng muối ra rồi đun nóng, và nó trở thành nylon [@wikipedianylon662026]. Các ion đã làm việc đếm.

## Cố ý chặn lại {#sec:stg-stopper}

Không phải lúc nào chỗ lệch cũng là chuyện rủi ro. Dài hơn không phải lúc nào cũng tốt hơn: nhựa nóng chảy có mạch dài thì đặc sánh đến mức không máy nào ép nổi nó qua một cái lỗ nhỏ. Và những mạch còn đầu tự do của cả hai loại thì cứ mỗi lần nóng chảy lại dài thêm. Vì thế người ta thường muốn một độ dài đứng yên.

Phương tiện để làm thế là một [chất chặn mạch]{.idx}, một phân tử chỉ có một đầu. Khi nối vào một mạch, nó khép phía ấy lại vĩnh viễn.

::: figure fig:stg-one-ended-guest {fig=m1-04-one-ended-guest width=1}
Ba vị khách, mỗi vị một đầu, giữa 60 đơn vị. Khi mọi đầu nối được đã nối xong thì có ba mạch. Mỗi vị khách đã khép một mạch.
:::

Hãy đếm lại bằng các mẩu và các liên kết nối. Lấy $N_0$ đơn vị có các đầu bằng nhau và thêm $N'$ vị khách. Đến cuối, mỗi đầu của loại thiếu đã tìm được bạn, và như thế có $N_0$ liên kết nối. Lúc đầu có $N_0 + N'$ mẩu. Cái còn lại là $N_0 + N' - N_0 = N'$ phân tử. Vậy có bao nhiêu khách thì có bấy nhiêu mạch:
$$ X_\mathrm{n} = \frac{N_0 + N'}{N'} \approx \frac{N_0}{N'}. $$ {#eq:stg-stopper}

Một vị khách cho 150 đơn vị, và trung bình ở lại gần 150, dù chờ bao lâu cũng thế. Ở đây vị khách được đếm là một mẩu của mạch mình. Tự nhiên cũng gửi khách đến. Một ít alcohol có một nhóm $\ce{OH}$ lẫn trong diol cũng làm y như vậy, mà chẳng ai mời nó.

::: figure fig:stg-check-which-end {fig=m1-04-check-which-end width=0.9}
Ba bình sau phản ứng, khi không còn gì nối được nữa. Đầu tô kín là acid, đầu để rỗng là amine, và ô vuông có dấu chéo là một vị khách có một đầu.
:::

::: check chk:stg-one-end-too-many
1. Hãy nhìn @fig:stg-check-which-end. Ở bình nào đã có quá nhiều acid, ở bình nào quá nhiều amine, và ở bình nào có khách?
2. Một chỗ lệch $s = 0{,}97$: trung bình dài nhất là bao nhiêu? Ở $p = 0{,}99$ thì nó là bao nhiêu, theo quy tắc của @eq:stg-add?
3. Một nhà hoá học tìm được trung bình 60 đơn vị sau 6 giờ, 62 sau 12 giờ và 62 sau 24 giờ. Cô có nên chờ thêm không?
4. Vì sao muối của nylon giúp cho sự cân đối mà không giúp cho độ chuyển hoá?
:::
