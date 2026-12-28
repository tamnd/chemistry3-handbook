---
title: Con đường mật độ
source: content/Q2-computational-chemistry/02-the-map-of-methods/04-the-density-road.md
source_hash: "7f9dff43"
translator: agent:vi-2026-12
reviewed_by: ""
---

Con đường đi lên còn lại làm một việc táo bạo. Nó buông hàm sóng ra.

Hàm sóng của ethanol phụ thuộc vào chỗ của 26 electron, tức là 78 con số. Mật độ chỉ phụ thuộc vào một chỗ, tức là ba con số. Nó nói ở chỗ ấy có bao nhiêu phần của các electron. Từng ấy có đủ để ra năng lượng không?

## Mỗi chỗ một con số {#sec:lev-density}

Đủ. Hohenberg và Kohn đã chỉ ra rằng mật độ của trạng thái thấp nhất quyết định mọi thứ khác, kể cả năng lượng [@wikipediadft2026]. Có một quy tắc nhận vào cả mật độ và trả lại năng lượng chính xác.

::: definition def:lev-functional (Phiếm hàm mật độ) {concept=density-functional lean="none: đặt tên cho một loại quy tắc"}
Một hàm nhận một con số và cho ra một con số. Một phiếm hàm nhận cả một hàm và cho ra một con số. Một **phiếm hàm mật độ** nhận mật độ của các electron ở mọi chỗ và cho ra một năng lượng.
:::

::: figure fig:lev-density {fig=q2-02-one-number-for-each-place width=1}
Bên trái là mật độ của các electron trong nước, chỗ nào mật độ lớn hơn thì có nhiều chấm hơn. Nó lấy từ lần chạy HF ở @ex:lev-water-rounds; sát hạt nhân oxygen, nó lớn hơn nhiều so với mức hình vẽ thể hiện được. Bên phải là việc một phiếm hàm làm với nó: nhìn vào từng ô nhỏ, tính một phần năng lượng, rồi cộng mọi ô lại.
:::

Vậy cái khó nằm ở đâu? Không ai biết quy tắc ấy. Chứng minh nói rằng nó tồn tại, mà không nói tìm nó bằng cách nào. Người ta chỉ biết nó cho các electron trải đều trong không gian [@wikipediadft2026]. Với phân tử thì phải đoán, và mỗi phỏng đoán có một cái tên.

Kohn và Sham làm cho phần phải đoán nhỏ đi [@wikipediadft2026]. Họ giữ lại các orbital, vì chúng cho giá của chuyển động rất tốt, như trong HF. Lực hút của các hạt nhân và lực đẩy của những đám mây trung bình thì biết chính xác từ mật độ. Còn lại một phần nhỏ, là *trao đổi và tương quan*. Chỉ phần này phải đoán. Các vòng vẫn như ở @fig:lev-loop, và chỉ có ma trận là khác.

## Bốn công thức nấu {#sec:lev-recipes}

Đoán thế nào đây? Bạn nhìn vào từng ô nhỏ của không gian và dùng những gì bạn biết ở đó.

::: figure fig:lev-recipes {fig=q2-02-four-recipes width=1}
Bốn công thức nấu cho phần chưa biết: mỗi công thức nhìn vào những gì, lấy bao nhiêu từ HF, và có bao nhiêu hằng số trộn đã được khớp.
:::

*LDA* chỉ nhìn vào mật độ trong ô. Nó lấy năng lượng mà các electron trải đều với đúng mật độ ấy sẽ có.

*PBE* nhìn thêm độ dốc: ở chỗ này mật độ thay đổi nhanh hay chậm? Các hằng số của nó đến từ những điều kiện mà quy tắc chính xác phải tuân theo, và không hằng số nào được khớp theo phân tử [@wikipediadft2026].

*B3LYP* lấy một phần của trao đổi từ HF. Ta gọi loại này là *phiếm hàm lai*. Công thức của nó là tổng của những công thức đã biết, với ba hằng số [@wikipediahybrid2026],

$$ E_\mathrm{xc} = E^\mathrm{LDA}_\mathrm{x} + a\,(E^\mathrm{HF}_\mathrm{x} - E^\mathrm{LDA}_\mathrm{x}) + b\,(E^\mathrm{B88}_\mathrm{x} - E^\mathrm{LDA}_\mathrm{x}) + E^\mathrm{VWN}_\mathrm{c} + c\,(E^\mathrm{LYP}_\mathrm{c} - E^\mathrm{VWN}_\mathrm{c}) , $$ {#eq:lev-b3lyp}

với $a = 0{,}20$, $b = 0{,}72$ và $c = 0{,}81$. Năm 1993, Becke đã khớp ba con số như thế, phần lớn theo các năng lượng tách phân tử nhỏ thành nguyên tử, và sai số trung bình với chúng là 2,4 kcal/mol, khoảng 10 kJ/mol [@becke1993]. Các chữ B88, VWN và LYP là tên của những công thức đơn giản hơn. Không biết chúng thì bạn vẫn đọc được @eq:lev-b3lyp: 20 phần trăm của trao đổi là của HF, phần còn lại là một hỗn hợp.

Sao lại phải trộn? Một electron không tự đẩy mình. Trong HF, điều này đúng chính xác, vì trao đổi của một electron với chính nó triệt tiêu lực đẩy của nó lên chính nó (@law:scf-energy). Trong LDA và PBE, một phần của lực tự đẩy ấy còn lại. Lấy một phần từ HF thì sửa được một phần của sai số này.

*ωB97X-V* đi xa hơn. Gần một electron, nó dùng một phần nhỏ của HF, còn xa electron thì dùng toàn bộ. Phần cuối cùng của nó nhìn vào hai chỗ cùng một lúc, nhờ đó nó thấy được lực hút giữa những đám mây không chạm nhau. Nó có mười hằng số, và các tác giả đã chọn chúng bằng cách so với một bộ sưu tập năng lượng lớn [@mardirossian2014]. Trong cửa hàng của chúng ta có một người bà con lớn tuổi hơn của nó, ωB97X-D. Phiếm hàm này cũng lấy một phần nhỏ của HF ở gần một electron và lấy toàn bộ ở xa. Nó có được lực hút tầm xa theo một cách khác, bằng một tổng trên các cặp nguyên tử [@chai2008]. @sec:lev-repair cho thấy một tổng như thế làm việc ra sao.

::: figure fig:lev-ladder {fig=q2-02-ladder-of-functionals width=0.95}
Cái thang của các phiếm hàm, có bốn phiếm hàm của chúng ta trên đó. Lên một bậc nghĩa là công thức nhìn vào thêm một thứ. Nó không có nghĩa là câu trả lời nào cũng tốt hơn.
:::

@fig:lev-ladder xếp chúng theo thứ tự. Perdew và Schmidt đã vẽ cái thang này, từ mặt đất là HF không có tương quan, lên đến bầu trời của những câu trả lời chính xác. Trong một phép thử 29 phiếm hàm trên 137 bộ dữ liệu, thứ tự ấy nhìn chung đứng vững, với vài ngoại lệ rõ rệt. Và một phiếm hàm tốt cho năng lượng không phải lúc nào cũng tốt cho số sóng dao động hay cho đáp ứng với điện trường [@liang2025]. Vậy lên một bậc là một ván cược tốt hơn, chứ không phải một lời hứa.

## Lực hút còn thiếu {#sec:lev-missing-pull}

Hai nguyên tử neon hút nhau yếu ớt. Các đám mây không cần chạm nhau: khi một đám mây nghiêng sang trái trong khoảnh khắc, đám kia nghiêng theo. Đó là lực phân tán (@fig:sti-clouds-lean). Phương pháp nào thấy được lực này?

::: figure fig:lev-neon {fig=q2-02-two-neon-far-apart width=1}
Hai nguyên tử neon theo bảy phương pháp: cặp ấy nằm thấp hơn hai nguyên tử riêng lẻ bao nhiêu, tính bằng jun trên mol, làm tròn đến hàng chục. Mỗi phương pháp đặt cặp ấy ở một khoảng cách của riêng nó. Bộ hàm là aug-cc-pVTZ, và thanh của LDA vượt ra ngoài hình rất xa. Tính từ các năng lượng trong một bảng của người khác [@cccbdbenergy2022].
:::

HF gần như không cho gì, 20 J/mol, và ngay chỗ ấy cũng là đi vay: mỗi nguyên tử dùng các hàm của nguyên tử kia (@def:bas-bsse). B3LYP đặt cặp ấy *cao hơn* hai nguyên tử riêng lẻ. CCSD(T), MP2 và ωB97X-D giữ cặp ấy lại với 260 đến 450 J/mol. Một phần trong đó cũng là đi vay, vì bộ hàm vẫn là bộ ấy.

Hãy nhìn vào công thức nấu, và B3LYP không còn là điều bất ngờ. LDA, PBE và B3LYP cộng các ô nhỏ lại, mà mỗi ô chỉ biết những gì ở trong nó và ngay cạnh nó. Hai đám mây không chạm nhau thì không có ô nào chung. Vậy trong công thức không có gì cảm được rằng chúng nghiêng cùng nhau.

Nhưng sao LDA và PBE lại giữ được cặp ấy, mà LDA còn giữ quá mạnh? Ở khoảng cách ngắn này, hai rìa mỏng của hai đám mây xen phủ nhau. Trong những ô chung, cả hai công thức đều thấy có lợi. Đó không phải là lực hút của các đám mây nghiêng, và nó hết khi sự xen phủ hết. **Có thung lũng chưa phải là bằng chứng rằng phương pháp biết lực hút tầm xa.** Bạn phải nhìn vào công thức nấu.

## Cách vá lực hút tầm xa {#sec:lev-repair}

Cái còn thiếu thì có thể thêm vào. Với hai nguyên tử ở xa nhau, lực hút của các đám mây nghiêng cho một năng lượng $-C_6/R^6$, và hằng số $C_6$ thì tính được cho từng cặp nguyên tử. Vậy với mỗi cặp nguyên tử trong phân tử, người ta thêm một số hạng như thế, và gắn cho nó một cái phanh ở khoảng cách ngắn, nơi phiếm hàm đã tự làm phần việc của mình.

::: figure fig:lev-repair {fig=q2-02-repair-for-the-far-pull width=1}
Những gì hiệu chỉnh D4 thêm vào: mỗi cặp nguyên tử một đường, đậm khi hai nguyên tử ở gần và nhạt khi chúng ở xa. Bên phải là năng lượng của một cặp: ở khoảng cách ngắn, một cái phanh không cho nó lớn lên mãi.
:::

Dạng mới nhất mà chúng tôi nêu tên là D4. Các $C_6$ của nó phụ thuộc vào điện tích mà nguyên tử mang trong phân tử. Với hằng số của những cặp đã biết, sai số trung bình của nó là 3,8 phần trăm [@caldeweyher2019]. Hiệu chỉnh này gần như không tốn thời gian, vì nó chỉ cần chỗ của các nguyên tử. Bursch và các đồng tác giả nói rằng lúc nào cũng nên dùng một hiệu chỉnh như vậy, và nó làm mật độ thay đổi ít đến mức không cần chạy lại các vòng [@bursch2022].

Dấu gạch nối trong "B3LYP-D4" chính là hiệu chỉnh này. Một bài báo chỉ viết "B3LYP" cho hai phân tử nằm cạnh nhau là đã bỏ quên lực hút giữ chúng lại.

**Hai con đường khác nhau về lối đi.** Con đường hàm sóng có bản đồ: thêm cú nâng và thêm hàm thì nó đi đến đáp án chính xác, và bạn thấy được mình đã đi xa đến đâu. Con đường mật độ rẻ hơn nhiều, và nó không có điểm cuối như thế. Không ai nói được phiếm hàm nào là phiếm hàm tốt hơn tiếp theo. Bạn chỉ biết được nhờ thử với những đáp án đã biết. Vì vậy tập này lúc nào cũng đo sai số.

::: check chk:lev-pull
1. @fig:lev-pull có bốn đường cong cho một cặp nguyên tử argon, không ghi tên. Hai đường nào không thể thuộc về một phương pháp biết lực hút tầm xa?
2. B3LYP có bao nhiêu phần trao đổi từ HF? PBE có bao nhiêu?
3. Vì sao hiệu chỉnh D4 tốn ít như vậy?
:::

::: figure fig:lev-pull {fig=q2-02-check-does-it-see-the-pull width=0.95}
Dành cho câu 1 của @chk:lev-pull. Bốn đường cong, vẽ riêng cho câu hỏi này chứ không phải tính ra.
:::
