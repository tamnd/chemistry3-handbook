---
title: Bốn acid của chlorine
source: content/I1-main-group-chemistry/11-the-halogens/04-four-acids-of-chlorine.md
source_hash: 7d4ceac7
translator: agent:vi-2026-12
reviewed_by: ""
---

Chlorine làm ra bốn acid chỉ khác nhau ở một điều: số nguyên tử oxygen. Đây là một món quà hiếm. Trong phần lớn các dãy chất, hai ba thứ thay đổi cùng một lúc, và bạn chẳng bao giờ biết thứ nào gây ra chuyện. Ở đây bạn xem được một nguyên tử duy nhất làm việc.

## Mỗi lần thêm một oxygen {#sec:hal-four-acids}

::: figure fig:hal-four-acids {fig=i1-11-four-acids width=1 interactive=four-acids}
Bốn phân tử: $\ce{HClO}$, $\ce{HClO2}$, $\ce{HClO3}$, $\ce{HClO4}$. Chlorine ở giữa, còn hydrogen thì lúc nào cũng gắn với một oxygen. Trong bản web, bạn đi từ phân tử này sang phân tử kia và xoay chúng.
:::

Hãy nhìn @fig:hal-four-acids và tìm hydrogen. Công thức viết nó cạnh chlorine hay ở đầu tiên. Trong phân tử thì lần nào nó cũng gắn với một oxygen, và chlorine nằm phía sau oxygen ấy.

::: definition def:hal-oxoacid (Oxoacid) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Oxoacid** là một acid có nguyên tử hydrogen gắn với một oxygen, và oxygen này liên kết với một nguyên tử của nguyên tố khác, gọi là nguyên tử trung tâm. Những nguyên tử oxygen chỉ liên kết với nguyên tử trung tâm là các oxygen *trần* của acid.
:::

| acid | tên | số oxygen trần | số oxi hoá của Cl | ion | tên của ion |
| --- | --- | --: | --: | --- | --- |
| $\ce{HClO}$ | hypochlorous acid | 0 | +1 | $\ce{ClO-}$ | hypochlorite |
| $\ce{HClO2}$ | chlorous acid | 1 | +3 | $\ce{ClO2-}$ | chlorite |
| $\ce{HClO3}$ | chloric acid (axit cloric) | 2 | +5 | $\ce{ClO3-}$ | chlorate |
| $\ce{HClO4}$ | perchloric acid (axit pecloric) | 3 | +7 | $\ce{ClO4-}$ | perchlorate |

Các tên này có quy tắc. Đuôi *-ic* cho *-ate*, và đuôi *-ous* cho *-ite*. Nếu có nhiều oxygen hơn acid *-ic* thì thêm *per-* ở đầu. Nếu có ít oxygen hơn acid *-ous* thì thêm *hypo-*. Bromine và iodine theo cùng quy tắc ấy, và lưu huỳnh, nitơ, phosphorus cũng vậy.

**Chỉ có hình dạng và con số.** Các acid có nhiều oxygen hơn, cũng như muối của chúng, có thể gây cháy và nổ. Ở đây bạn sẽ không tìm thấy gì về cách có được chúng hay về việc làm gì với chúng.

## Năm luỹ thừa của mười {#sec:hal-oxygen-counts}

Chúng mạnh đến đâu? Bảng năm 1982 có năng lượng Gibbs cho hai acid đầu [@wagman1982]. Từ $\ce{HClO2}$ đến các ion của nó là $17{,}2 - 5{,}9 = \qty{11.3}{kJ/mol}$, và một đơn vị $\mathrm{p}K_\mathrm{a}$ đáng giá 5,708, nên $\mathrm{p}K_\mathrm{a} = 1{,}98$. Cũng làm như thế, $\ce{HClO}$ có 7,55. Với hai acid còn lại, bảng chỉ in các ion. Trong nước, hầu như không còn phân tử nguyên vẹn nào để đếm. Các ước tính bằng những cách khác cho khoảng −3 với chloric acid và −10 hoặc thấp hơn với perchloric acid [@wikipediachloricacid2026; @wikipediaperchloricacid2026].

Vậy mỗi oxygen mới làm cho acid mạnh lên khoảng 100 000 lần. Đây có phải thói quen riêng của chlorine không? Không. @fig:hal-strength-over-oxygen có acid của bảy nguyên tố.

::: figure fig:hal-strength-over-oxygen {fig=i1-11-strength-over-oxygen width=0.95}
Độ mạnh của các oxoacid theo số oxygen trần. Đường kẻ là quy tắc, còn các điểm là số đo. Một điểm nằm dưới đường kẻ thì mạnh hơn quy tắc nói. Số liệu: [@wagman1982], còn hai ước tính trong bài là hai điểm rỗng.
:::

::: law law:hal-oxygen-and-strength (Hãy đếm oxygen trần) {lean="none: một quy tắc rút từ kinh nghiệm, có ngoại lệ"}
Một oxoacid không mang điện, có $n$ oxygen trần, có khoảng
$$ \mathrm{p}K_\mathrm{a} \approx 8 - 5n. $$ {#eq:hal-oxygen-rule}
Mỗi oxygen trần làm cho acid mạnh lên khoảng năm luỹ thừa của mười.
:::

Đây là một quy tắc áng chừng. Trong @fig:hal-strength-over-oxygen, phần lớn các acid nằm cách đường kẻ không quá một hai đơn vị, và trong các acid không mang điện, acid lệch nhiều nhất lệch ba đơn vị.

::: example ex:hal-count-bare (Ba acid không cần bảng)
*Phosphoric acid*, $\ce{H3PO4}$. Ba hydrogen gắn với ba oxygen, nên còn một oxygen trần: $8 - 5 = 3$. Đo được: 2,15.

*Nitric acid*, $\ce{HNO3}$. Một hydrogen, nên có hai oxygen trần: $8 - 10 = -2$. Đây là một acid mạnh, và bảng chỉ có các ion của nó.

*Nitrous acid*, $\ce{HNO2}$. Một oxygen trần: 3. Đo được: 3,22.

Phosphoric acid có ba hydrogen, nitric acid có một, vậy mà nitric acid lại mạnh hơn. Số hydrogen cho biết một acid cho được mấy lần, chứ không cho biết nó sẵn lòng cho lần đầu đến đâu.
:::

## Điện tích đi đâu {#sec:hal-charge-spreads}

Một oxygen không hề giữ proton thì giúp được gì? P2 đã cho bạn câu cần hỏi: hãy nhìn phần ở lại (@sec:pro-stays-behind). Khi proton ra đi, một điện tích âm ở lại. Trong $\ce{ClO-}$ nó chỉ có một oxygen để nằm. Trong $\ce{ClO4-}$ có bốn oxygen, tất cả như nhau, và mỗi nguyên tử gánh một phần tư.

::: figure fig:hal-charge-spreads {fig=i1-11-charge-spreads width=0.95}
Cùng một điện tích trên một, hai, ba và bốn nguyên tử oxygen. Độ đậm cho thấy phần đều nhau của mỗi oxygen. Đây là hình vẽ một ý: một phần điện tích còn nằm trên chlorine.
:::

Một điện tích trải rộng thì có năng lượng thấp hơn, vì các phần của nó đẩy nhau ít hơn. Vậy ion nằm thấp hơn, và bước từ acid đến ion ngắn lại. @fig:hal-charge-spreads vẽ điều đó. Còn có một sự giúp đỡ thứ hai. Mỗi oxygen trần kéo electron của chlorine, và chlorine kéo electron của liên kết $\ce{O-H}$ (@sec:pro-pull). Cả hai cùng chỉ về một phía. Đếm oxygen trần thì không cho bạn biết phần nào góp bao nhiêu.

Hãy so với nguyên tử trung tâm. Các acid $\ce{HClO}$, $\ce{HBrO}$ và $\ce{HIO}$ có 7,55; 8,58 và 10,62. Từ chlorine đến iodine bạn mất ba luỹ thừa của mười. Thêm một oxygen thì được năm. Vậy ở đây, một nguyên tử có bao nhiêu oxygen quan trọng hơn nó là halogen nào.

## Khi phép đếm không đúng {#sec:hal-rule-fails}

Hãy nhìn những điểm nằm xa đường kẻ trong @fig:hal-strength-over-oxygen.

- *Điện tích đã có từ trước.* Ion $\ce{HSO4-}$ có ba oxygen trần, nên phép đếm nói −7. Nó ở 1,99, lệch chín đơn vị. Nó phải cho một proton dương rời khỏi một ion vốn đã âm. Quy tắc này dành cho các acid không mang điện.
- *Nguyên tử trung tâm lớn và kéo yếu.* $\ce{HIO}$ ở 10,62, cao hơn đường kẻ hơn hai đơn vị, còn $\ce{HIO3}$ ở 0,81, cao hơn gần ba đơn vị.
- *Công thức giấu một điều gì đó.* Thứ mà bảng gọi là sulfurous acid, $\ce{H2SO3}$, hầu như chỉ là $\ce{SO2}$ giữa các phân tử nước. Con số 1,77 đúng cho cái chai, nhưng nó không thuộc về một phân tử có hai nhóm $\ce{OH}$. Với vài acid của phosphorus, phép đếm cũng sai, vì chúng có một hydrogen gắn ngay vào phosphorus.

Một quy tắc có những chỗ trượt như vậy vẫn dùng được. Trong mười giây, nó cho bạn biết một acid yếu, vừa hay mạnh. Nó không cho biết acid nào mạnh hơn khi cả hai có cùng số đếm.

::: figure fig:hal-check-order-acids {fig=i1-11-check-order-acids width=0.9}
Dùng cho phần tự kiểm tra: bốn oxoacid, vẽ cả các hydrogen.
:::

::: check chk:four-acids-of-chlorine
1. Hãy đếm oxygen trần của bốn acid trong @fig:hal-check-order-acids, và xếp chúng từ yếu nhất đến mạnh nhất.
2. Quy tắc báo trước cùng một $\mathrm{p}K_\mathrm{a}$ cho $\ce{HNO2}$ và $\ce{HClO2}$. Mỗi acid lệch khỏi đó bao nhiêu?
3. Ion nào bắt một proton dễ hơn, $\ce{ClO-}$ hay $\ce{ClO3-}$? Hãy dùng điện tích để nêu lí do.
4. Selenic acid (axit selenic), $\ce{H2SeO4}$, và selenous acid (axit selenơ), $\ce{H2SeO3}$: bạn chờ đợi con số nào cho mỗi acid? Acid thứ hai đã được đo, là 2,57.
:::

Ion của acid mạnh nhất, perchlorate, đã được tìm thấy trong đất của Sao Hoả, và Chương 3 kể vì sao nó nằm yên ở đó được [@hecht2009]. Acid yếu nhất thì ở gần bạn hơn nhiều. Nếu nước máy nhà bạn được xử lí bằng chlorine thì nó đang ở trong cốc nước.
