---
title: Chỗ giàu và chỗ nghèo
source: content/O1-organic-chemistry-i/03-where-the-electrons-are/01-rich-and-poor.md
source_hash: 4df34f79
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước hết hãy nhìn giấm theo ba cách, trong @fig:whe-three-views. Bên trái là dải giấy đỏ. Ở giữa là những hạt đã làm nó đỏ. Bên phải là cấu tạo của ethanoic acid đặt cạnh anion của nó, và ở đó bạn thấy còn lại gì khi proton đã đi: thêm một cặp electron riêng, và một dấu trừ.

::: figure fig:whe-three-views {fig=o1-03-three-views-vinegar width=1}
Ba cách nhìn giấm. Hình ở giữa có quá nhiều ion. Trong giấm thật, khoảng hai trăm phân tử acid mới có một phân tử đã cho proton đi.
:::

Cách nhìn bên phải làm từ chữ cái và vạch. Nó nói các nguyên tử nào có cặp electron chung, nhưng không nói rằng có những cặp được chia không đều. Phần này dạy bạn nhìn ra điều đó. Đến cuối phần, bạn có thể cầm bút chì mà tô màu một phân tử: đỏ ở chỗ giàu electron, xanh ở chỗ nghèo.

## Giàu và nghèo nghĩa là gì {#sec:whe-meaning}

Hãy nghĩ đến một viên bi bé xíu mang điện tích dương mà bạn đưa đi khắp bề mặt của một phân tử. Nó cảm thấy lực kéo nào? Một phân tử như methane có bao nhiêu điện tích dương thì có bấy nhiêu điện tích âm, và ở phần lớn các chỗ, viên bi hầu như chẳng cảm thấy gì. Nhưng ở phía trên nguyên tử oxygen của một phân tử nước, viên bi bị kéo vào, còn ở phía trên một hydrogen của nước, nó bị đẩy ra.

::: definition def:whe-electron-rich (Chỗ giàu và chỗ nghèo) {lean="none: một tính chất đo được của một bề mặt"}
Một chỗ trên bề mặt phân tử là **giàu electron** khi một điện tích dương nhỏ bị kéo về phía nó, và **nghèo electron** khi điện tích ấy bị đẩy ra.
:::

Hãy để ý điều mà định nghĩa không nói. Nó không nói rằng một nguyên tử *có* chừng này hay chừng kia electron. Các electron thuộc về cả phân tử, và không ai cắt được đám mây giữa hai nguyên tử ở đúng một chỗ duy nhất. Còn lực kéo tại một điểm bên ngoài phân tử là điều có thật, và ta tính được nó. Đó là điều @fig:whe-eight cho thấy với tám phân tử nhỏ. Chỗ đỏ thì giàu, chỗ xanh thì nghèo, và cả tám dùng chung một thang màu.

::: figure fig:whe-eight {fig=o1-03-eight-molecules-one-scale width=1}
Tám phân tử trên cùng một thang màu. Đỏ có dấu trừ là giàu, xanh có dấu cộng là nghèo. Điện tích trên các nguyên tử được tính bằng hoá học lượng tử (B3LYP/def2-TZVPD với chương trình PySCF) và khớp với trường điện của phân tử. Không ai đo các màu này.
:::

Hãy xem kĩ hình này. Methane và ethene nhạt màu gần như ở khắp nơi. Nước, methanol, ammonia và propan-2-one có một phía đỏ đậm, và lần nào đó cũng là phía của oxygen hay nitơ. Ở chloromethane, màu đỏ nhạt hơn, và nó trải trên một nguyên tử to. Các hydrogen trên oxygen có màu xanh. Các hydrogen trên carbon thì trắng ở methane, nhạt ở ethene, và xanh hơn ở nơi có một nguyên tử tham kéo carbon của chúng, như trong chloromethane. Hai hydrogen của ethyne cũng xanh, và @sec:whe-orbital sẽ trở lại với chúng.

Một bản đồ có thể sai không? Nó dựa trên một phép tính, và một phương pháp khác sẽ cho những con số hơi khác. Có một cách kiểm tra. Một phân tử có đầu giàu và đầu nghèo thì xoay trong điện trường, và ta đo được moment lưỡng cực của nó. Với nước, ammonia, methanol và chloromethane, moment tính ra lệch chưa đến một phần mười debye so với giá trị đo [@nelson1967]. Vậy hãy tin những khác biệt lớn trên bản đồ, và đừng dựa vào những khác biệt nhỏ.

## Tự tay tô màu một khung phân tử {#sec:whe-by-hand}

Bạn không thể chạy một phép tính mỗi lần gặp một phân tử, và cũng không cần. Hai điều từ Tập P1 làm gần hết việc.

Điều thứ nhất là *độ âm điện*, sức kéo của một nguyên tử lên những cặp chung của nó. Trên thang Pauling, hydrogen có 2,20, carbon 2,55, bromine 2,96, nitơ 3,04, chlorine 3,16, oxygen 3,44 và fluorine 3,98. Liên kết C-H, với hiệu 0,35, được coi là gần như chia đều. Điều thứ hai là những cặp không chung với nguyên tử nào nằm ở đâu: đó là các *cặp electron riêng*, trên nitơ, oxygen và các halogen. @fig:whe-by-hand dùng cả hai.

::: figure fig:whe-by-hand {fig=o1-03-map-by-hand width=1}
Ba bước từ một cấu tạo đến một cấu tạo có màu, với methanol. Bước cuối chỉ hỏi đến các láng giềng của nguyên tử tham.
:::

::: model mod:whe-colour-by-hand (Tô màu bằng tay) {lean="none: một quy tắc để vẽ"}
1. Tìm các nguyên tử N, O, F, Cl, Br. Mỗi nguyên tử ấy là một chỗ giàu.
2. Tô các nguyên tử nối với chúng thành chỗ nghèo, nhất là hydrogen.
3. Tìm liên kết đôi và liên kết ba giữa các nguyên tử carbon, và đánh dấu khoảng trên và dưới chúng là giàu.
4. Phần còn lại để trắng.
:::

Từ "tham" trong hình là lời đùa của các nhà hoá học, bạn đừng hiểu quá xa. Nguyên tử không mong muốn gì cả. Hạt nhân oxygen có tám proton và chỉ có ít electron bên trong để che chúng, nên một cặp chung có năng lượng thấp hơn khi nó ở gần oxygen hơn.

Bước 3 cần thêm một lời. Trong ethene, $\ce{CH2=CH2}$, không nguyên tử nào tham hơn láng giềng của nó, vậy mà vẫn có một chỗ giàu. Cặp thứ hai của liên kết đôi trải ra ở trên và ở dưới mặt phẳng của phân tử, xa các hạt nhân, như @fig:whe-pi cho thấy. Điện tích dương nào đến từ phía trên thì gặp đám mây này trước tiên. Trên bản đồ của ethene, bạn thấy nó là một vùng đỏ nhạt ở giữa, có viền hydrogen màu xanh nhạt.

::: figure fig:whe-pi {fig=o1-03-pairs-and-pi width=1}
Hai loại chỗ giàu. Bên trái là các cặp electron riêng của nước, bên phải là đám mây π của ethene, ở trên và ở dưới mặt phẳng của các nguyên tử.
:::

Vùng nhạt màu này quan trọng cho phần còn lại của tập sách. Cả một họ phản ứng, ở Chương 10, bắt đầu từ đó.

## Xoay phân tử {#sec:whe-turn}

Một hình vẽ trên giấy chỉ có một mặt, còn phân tử có nhiều phía. @fig:whe-turn cho thấy ba phân tử, mỗi phân tử nhìn từ hai phía. Hãy nhìn chloromethane từ đầu có carbon, ở phía quay lưng lại với chlorine. Cả đầu ấy màu xanh, và đậm hơn một chút ở ba hydrogen. Hãy nhớ khoảng giữa của nó. Trong Chương 8, một ion âm đi vào chính chỗ ấy, không đi vào chỗ nào khác.

::: figure fig:whe-turn {fig=o1-03-rich-and-poor-turn width=1 interactive=rich-and-poor-turn}
Chloromethane, methanol và ethene, mỗi phân tử nhìn từ hai phía. Một chỗ giàu ở phía này không nói gì về phía kia. Điện tích lấy từ cùng phép tính như trước. Trong bản web, bạn có thể xoay chúng.
:::

Giờ đến một câu hỏi làm nhiều sinh viên vấp. Chloromethane có một liên kết C-Cl, còn tetrachloromethane, $\ce{CCl4}$, có bốn. Trong điện trường, phân tử nào xoay mạnh hơn? @fig:whe-dipoles có các giá trị đo được. Một chlorine cho 1,87 debye, hai cho 1,60, ba cho 1,01, và bốn thì không cho gì.

::: figure fig:whe-dipoles {fig=o1-03-dipoles-of-chloromethanes width=1}
Moment lưỡng cực của methane và của bốn chloromethane, đo ở thể khí [@nelson1967]. Đường cong lên ngay rồi đi xuống.
:::

Mỗi liên kết trong $\ce{CCl4}$ chia không đều y như trong chloromethane. Nhưng bốn lực kéo hướng về bốn đỉnh của một tứ diện, và chúng triệt tiêu nhau. *Phân tử* không có đầu nào giàu, còn từng *liên kết* của nó thì vẫn có. Vì vậy hãy tách hai câu hỏi ra. "Nguyên tử này giàu hay nghèo?" là hỏi về một chỗ, và bạn trả lời bằng cách nhìn các láng giềng. "Phân tử này có phân cực không?" là hỏi về toàn thể, và để trả lời, bạn cần hình dạng.

Điều này có ích ngay. Nguyên tử carbon của $\ce{CCl4}$ là một chỗ nghèo dù phân tử không có moment lưỡng cực. Trong phần sau, ba nguyên tử chlorine trên một carbon cho thấy một chỗ như thế làm gì với các láng giềng.

::: check chk:whe-colour
Hãy dùng @fig:whe-check-colour.
1. Tô màu năm cấu tạo theo bốn bước. Hai cấu tạo nào có một hydrogen nghèo, xanh hơn hẳn các hydrogen khác?
2. Trong cấu tạo thứ hai, nguyên tử carbon nào nghèo nhất, và vì sao?
3. Trong năm cấu tạo, bạn cần bước 3 ở cấu tạo nào?
4. Một người bạn tô các nguyên tử carbon của methane màu xanh, vì hydrogen có độ âm điện nhỏ hơn. Bạn ấy đọc sai điều gì, và điều đó có quan trọng không?
5. Dichloromethane có hai liên kết chia không đều và moment lưỡng cực 1,60 debye. Tetrachloromethane có bốn, và moment bằng không. Sao lại có thể như vậy?
:::

::: figure fig:whe-check-colour {fig=o1-03-check-colour-it width=1}
Năm cấu tạo để tô màu. Hãy lấy một bút chì đỏ và một bút chì xanh, hoặc viết dấu trừ và dấu cộng.
:::
