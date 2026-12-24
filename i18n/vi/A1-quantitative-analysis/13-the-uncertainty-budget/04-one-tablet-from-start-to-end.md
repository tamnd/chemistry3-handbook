---
title: Một viên thuốc từ đầu đến cuối
source: content/A1-quantitative-analysis/13-the-uncertainty-budget/04-one-tablet-from-start-to-end.md
source_hash: dfbb07db
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là trang mà cả tập sách đã đi về phía nó. Bạn nhận một giấy chứng nhận và mọi số chỉ của một phép phân tích, ngoài ra không có gì khác. Đến cuối trang, bạn có một câu mà khách hàng dùng được. Hãy lấy một cây bút chì, một máy tính bỏ túi, một tờ giấy và một giờ.

## Con đường của con số {#sec:ubg-one-tablet}

@fig:ubg-path cho thấy con số đi từ giấy chứng nhận vào viên thuốc như thế nào. Một muối có độ tinh khiết cao trao con số của nó cho một dung dịch thiosulfate. Thiosulfate trao con số cho một dung dịch iodine, và iodine đếm vitamin C.

::: figure fig:ubg-path {fig=a1-13-one-tablet-path width=1}
Ba phép chuẩn độ nối tiếp nhau, từ giấy chứng nhận đến viên thuốc. Dưới mỗi mũi tên là phép đếm electron mang con số đi tiếp.
:::

Ba phương trình là toàn bộ phần hoá học bạn cần. Bạn đã gặp chúng ở Chương 8 (@ex:rdx-dichromate, @eq:rdx-vitamin):

- Một ion dichromate lấy sáu electron, qua trung gian là iodine, nên nó ứng với 6 ion thiosulfate.
- Một phân tử iodine ứng với 2 ion thiosulfate.
- Một phân tử vitamin C ứng với 1 phân tử iodine.

@fig:ubg-three-views vẽ phản ứng cuối cùng theo ba cách nhìn.

::: figure fig:ubg-three-views {fig=a1-13-three-views-tablet width=1}
Một viên thuốc theo ba cách nhìn. Bạn thấy một viên thuốc trong một cái bình. Các hạt vi mô là những phân tử vitamin C, mỗi phân tử gặp một phân tử iodine. Trên giấy là một chuỗi từ giấy chứng nhận đến khối lượng.
:::

**Mọi số chỉ trên trang này đều do chúng tôi đặt ra.** Chỉ có giấy chứng nhận là thật [@srm136f]. Muối này độc và có thể gây ung thư [@pubchem2026]. Việc cân và chuẩn độ một muối như thế thuộc về một phòng thí nghiệm có người giám sát. Hôm nay bạn không chạm vào chất nào cả, bạn chỉ làm các phép tính.

::: lab lab:ubg-one-tablet (Một viên thuốc từ đầu đến cuối) {kind=data data=srm-certificates}

| Bước | Số chỉ |
| --- | --- |
| giấy chứng nhận của muối | potassium dichromate, 99,9954 % ± 0,0044 %, $k$ = 2,00, $M$ = 294,185 g/mol |
| muối với thiosulfate, ba lần | 0,2552 g và 26,01 mL; 0,2537 g và 25,88 mL; 0,2561 g và 26,08 mL |
| iodine với thiosulfate | 50,00 mL iodine cần 24,96 mL |
| năm viên thuốc, mỗi viên trong 250,0 mL; lấy 100,0 mL của mỗi bình để chuẩn độ bằng iodine | 22,42; 22,82; 22,69; 22,38 và 22,77 mL |
| một mẫu trắng: mọi thứ, chỉ thiếu viên thuốc | 0,06 mL |
| một độ thu hồi: 495,0 mg vitamin C tinh khiết, đi qua đúng các bước ấy | 22,42 mL |
| nhãn của hộp | 500 mg trong mỗi viên |

Khối lượng mol của vitamin C là 176,12 g/mol. @fig:ubg-sheet là một tờ giấy để bạn ghi.

1. *Thiosulfate.* Hãy tính nồng độ của nó từ mỗi lần trong ba lần, rồi tính trung bình và độ lệch chuẩn.
2. *Iodine.* Nồng độ của nó là bao nhiêu?
3. *Các viên thuốc.* Hãy trừ mẫu trắng, và dùng @eq:ubg-tablet. Trong mỗi viên có bao nhiêu miligam? Trung bình và độ lệch chuẩn là bao nhiêu?
4. *Không có mẫu trắng.* Một người quên mẫu trắng thì được kết quả nào?
5. *Độ thu hồi.* Bao nhiêu phần của vitamin C tinh khiết đã trở lại?
6. *Bảng thành phần.* Hãy lấy bốn con số của @sec:ubg-four-numbers, nhưng tự tính con số của các lần lặp lại. Hãy gộp chúng. Nguồn nào lớn nhất?
7. *Câu kết quả.* Hãy viết kết quả kèm $U$ và $k$, trong một dòng mà khách hàng đọc được. Cái nhãn có nói đúng không?
8. *Một cám dỗ.* Có người đề nghị chia trung bình cho độ thu hồi, "để trả lại phần đã mất". Bạn có được phép không? Muốn thế thì điều gì phải đúng?

:::

::: figure fig:ubg-sheet {fig=a1-13-lab-tablet-sheet width=1}
Tờ giấy để chép. Thứ tự của các ô là thứ tự của công việc. Bảng thành phần có một bảng riêng, với một cột cho các bình phương.
:::

## So sánh {#sec:ubg-compare}

Đừng đọc tiếp trước khi bạn có một câu của riêng mình. Câu sai cũng tốt.

**Thiosulfate.** Với lần thứ nhất,
$$ c = \frac{6 \times \qty{0.2552}{g} \times \qty{0.999954}{}}{\qty{294.185}{g/mol} \times \qty{26.01}{mL}} = \qty{0.20010}{mol/L}. $$
Ba lần cho 0,20010; 0,19992 và 0,20027 mol/L (@fig:ubg-standardisations). Trung bình là 0,20010, và độ lệch chuẩn là 0,09 phần trăm. Mỗi phần cân đều trên 250 mg, đúng như giấy chứng nhận yêu cầu.

::: figure fig:ubg-standardisations {fig=a1-13-three-standardisations width=1}
Ba lần chuẩn hoá và trung bình của chúng. Dải màu xám là một độ lệch chuẩn về mỗi phía. Cả trục chỉ trải nửa phần trăm.
:::

**Iodine.** $c = 0{,}20010 \times 24{,}96/(2 \times 50{,}00) = 0{,}04994$ mol/L.

**Các viên thuốc.** Viên thứ nhất cần $22{,}42 - 0{,}06 = 22{,}36$ mL. Vậy
$$ m = \qty{22.36}{mL} \times \qty{0.04994}{mol/L} \times \frac{\qty{250.0}{}}{\qty{100.0}{}} \times \qty{176.12}{g/mol} = \qty{491.7}{mg}. $$
Cả năm viên là 491,7; 500,5; 497,6; 490,8 và 499,4 mg (@fig:ubg-five-tablets). Trung bình là 496,0 mg. Độ lệch chuẩn là 4,5 mg, tức là 0,90 phần trăm, và chính trung bình thì có độ phân tán $0{,}90/\sqrt{5} = 0{,}40$ phần trăm.

Nếu chữ số cuối cùng của bạn khác thì bạn đã làm tròn dọc đường. Hãy giữ mọi chữ số trong máy tính cho đến cuối.

::: figure fig:ubg-five-tablets {fig=a1-13-five-tablets width=1}
Năm viên thuốc, trung bình của chúng, và đường thẳng của cái nhãn. Thanh đậm là một độ không đảm bảo đo chuẩn của trung bình, tính từ độ phân tán.
:::

**Không có mẫu trắng.** Cả năm thể tích đều lớn hơn 0,06 mL, và trung bình là 497,3 mg. Thế là nhiều hơn 1,3 mg. Con số này trông đẹp hơn, vì nó nằm gần cái nhãn hơn! Vậy sẽ không ai đi tìm lỗi. Một sai lệch đưa bạn đến gần điều bạn mong đợi chính là sai lệch sẽ ở lại.

**Độ thu hồi.** Số chỉ 22,42 mL cho 491,7 mg, mà lúc đầu đã cho vào 495,0 mg. Đó là 99,3 phần trăm. Vậy thiếu 3,3 mg. @fig:ubg-blank-recovery đặt mẫu trắng và độ thu hồi trên cùng một thang.

::: figure fig:ubg-blank-recovery {fig=a1-13-blank-and-recovery width=1}
Bên trái: trung bình khi có và khi không có mẫu trắng. Bên phải: lượng vitamin C tinh khiết đã cho vào, và lượng trở lại. Hai phần có cùng một thang.
:::

**Bảng thành phần.** Các lần lặp lại có 0,40 phần trăm, và tổng là 0,79 phần trăm của @ex:ubg-four-sources. Của 496,0 mg thì đó là 3,9 mg. Nguồn lớn nhất là điểm cuối, với 58 phần trăm diện tích.

**Câu kết quả.** Với $k = 2$, độ không đảm bảo đo mở rộng là 7,8 mg. Vậy:

> Tính trung bình, các viên thuốc của hộp này có 496 mg vitamin C, với độ không đảm bảo đo mở rộng là 8 mg ($k$ = 2, khoảng 95 phần trăm). Mọi thứ khác trong viên thuốc có phản ứng với iodine đều được tính là vitamin C.

Hãy xem câu này nói những gì: chất nào, cái gì đã được đo (trung bình của một hộp chứ không phải một viên), con số, nó chắc đến đâu, với hệ số nào, và phương pháp không nhìn thấy điều gì. Hãy so câu của bạn với nó. Bạn đã bỏ sót điều gì? Phần lớn mọi người quên hệ số hoặc quên chữ "tính trung bình".

**Cái nhãn.** 500 mg nằm trong khoảng từ 488 đến 504 (@fig:ubg-result-bar). Phép đo không có gì để nói chống lại cái nhãn. Nó cũng chưa chứng minh cái nhãn đúng. Một hộp có trung bình thật là 492 mg cũng hợp với kết quả này.

::: figure fig:ubg-result-bar {fig=a1-13-result-with-its-bar width=1}
Kết quả với độ không đảm bảo đo mở rộng của nó, và cái nhãn. Năm điểm rỗng là từng viên thuốc.
:::

**Cám dỗ.** $496{,}0/0{,}993 = 499{,}3$ mg. Gần như đúng y cái nhãn. Có hấp dẫn không? Ba điều phải đúng.

- Độ thu hồi phải là điều đã *biết*. Ở đây nó chỉ là một lần làm. Nếu những lần như thế có độ phân tán 0,5 phần trăm thì một lần trong số đó nói 99,3 ± 1,0 phần trăm với $k = 2$, và 100 nằm bên trong. Bạn sẽ sửa một thứ có lẽ chưa hỏng. Vậy trước hết phải có vài lần đo độ thu hồi.
- Bột tinh khiết phải cư xử như vitamin trong viên thuốc. Bột tinh khiết tan ngay trong chốc lát. Vitamin trong viên thuốc nằm giữa tinh bột và các chất độn khác, và có thể một phần lớn hơn của nó bị giữ lại (@sec:sep-witness).
- Cái bị mất phải là một *tỉ lệ* chứ không phải một lượng cố định. Nếu lần nào cũng mất 3,3 mg, bất kể bên trong có bao nhiêu, thì bạn phải cộng chứ không phải chia.

Nếu cả ba điều đều đúng thì bạn được phép hiệu chỉnh. Khi ấy bạn nói rõ là mình đã làm, và độ không đảm bảo đo của độ thu hồi có một dòng riêng trong bảng thành phần (@sec:sep-honest). Phòng thí nghiệm này đã không hiệu chỉnh, và đặt nỗi ngờ ấy vào dòng của điểm cuối.

::: check chk:ubg-is-it-true
Ba hộp khác được đo theo cùng một cách. @fig:ubg-check-label có các kết quả, với các thanh cho $k = 2$ và cái nhãn 500 mg.

1. Với hộp nào thì phép đo nói ngược lại cái nhãn?
2. Thanh của hộp B dài và có cái nhãn ở bên trong. Hộp này có tốt hơn các hộp kia không?
3. Người mua hộp C nói: "Phép đo chứng minh rằng bên trong có 500 mg." Bạn trả lời thế nào?
:::

::: figure fig:ubg-check-label {fig=a1-13-check-is-the-label-true width=1}
Dùng cho phần kiểm tra. Ba kết quả và một cái nhãn. Các con số do chúng tôi đặt ra.
:::

## Nửa thứ hai: ba proton {#sec:ubg-three-protons}

Trong nửa thứ nhất, bạn có các số chỉ và đi tìm một con số. Bây giờ hãy quay ngược lại. Bạn chỉ có các hằng số, và dự đoán cả một đường cong trước khi có ai chạm vào burette.

Acid này là phosphoric acid, và nó có ba proton để nhường. Bạn chuẩn độ, trên giấy, 25,00 mL acid 0,100 mol/L. Base cũng có 0,100 mol/L. Các hằng số là $\text{p}K_1 = 2{,}15$, $\text{p}K_2 = 7{,}20$ và $\text{p}K_3 = 12{,}35$. Đường cong sẽ có bao nhiêu cú nhảy? Ba proton thì ba cú nhảy chăng?

Hãy viết dự đoán của bạn ra. Rồi dùng @eq:abt-volume, phương trình cho thể tích ứng với mỗi pH, và tìm các giá trị pH sau: lúc bắt đầu, và sau 25,0; 37,5; 50,0 và 75,0 mL. Một bảng tính trên máy làm việc đó trong vài phút.

::: figure fig:ubg-three-protons {fig=a1-13-three-protons-predicted width=1}
Đường cong của phosphoric acid, tính từ ba hằng số và hằng số của nước. Các đường nét đứt đứng ở những chỗ mà một, hai và ba proton đã dùng hết.
:::

| Base đã thêm | 0 mL | 25,0 mL | 37,5 mL | 50,0 mL | 75,0 mL |
| --- | --- | --- | --- | --- | --- |
| pH | 1,63 | 4,70 | 7,20 | 9,66 | 12,18 |

Bạn thấy hai cú nhảy trong @fig:ubg-three-protons. Từ 24 đến 26 mL, pH tăng 2,2, và từ 49 đến 51 mL nó lại tăng 2,2. Từ 74 đến 76 mL nó tăng 0,04, và không ai nhìn thấy điều đó trong một cái bình. Proton thứ ba có ở đó, nhưng acid giữ nó chặt đến mức nước cạnh tranh được với nó. Lượng base bạn thêm vào ở gần 75 mL làm dung dịch có tính base hơn một chút, dù nó có gặp proton hay không (@sec:abt-distance).

Điều này có ích ngay từ trước khi làm. Nếu có người muốn chuẩn độ proton thứ ba của phosphoric acid, bạn có thể nói: đừng bắt đầu, nó không có điểm cuối. Một phép tính trên giấy đã đỡ cho người ấy cả một buổi chiều.

Còn lại một nỗi ngờ, và nó cũng có một cái xương. Phép tính này coi nồng độ như hoạt độ. Chương 6 cho biết cái giá của việc ấy: ở 37,5 mL, các ion của muối hạ pH từ 7,20 xuống khoảng 6,9 (@eq:act-davies). Các cú nhảy vẫn ở nguyên chỗ của chúng.

## Thay đổi một điều {#sec:ubg-change}

Hãy lấy phòng thí nghiệm sau khi cái cảm biến đã về. Bây giờ điểm cuối có 0,30 phần trăm, và các số chỉ của năm viên thuốc vẫn như cũ. Hãy làm lại bảng thành phần. Nguồn nào lớn nhất? Câu viết cho khách hàng thay đổi ra sao, và cái nhãn có còn nằm bên trong không?

Rồi thử theo hướng ngược lại. Cái cân của bạn chỉ cho thấy 0,01 g, và bạn cân một phần 0,25 g muối với độ không đảm bảo đo chuẩn 0,005 g. Bây giờ bảng thành phần nói gì? Đây là một phòng thí nghiệm *nên* mua một cái cân.
