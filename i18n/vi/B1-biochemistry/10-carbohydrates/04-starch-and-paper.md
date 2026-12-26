---
title: Tinh bột và giấy
source: content/B1-biochemistry/10-carbohydrates/04-starch-and-paper.md
source_hash: d6b5e2b4
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai vòng nối bằng mối nối α và hai vòng nối bằng mối nối β chỉ khác nhau chút ít. Bây giờ hãy làm đúng bước ấy một nghìn lần, lần nào cũng theo cùng một hướng. Những khác biệt nhỏ cùng đi về một phía thì cộng dồn lại, và hai chuỗi không còn trông giống họ hàng nữa.

## Những chuỗi dài {#sec:swe-long-chains}

::: definition def:swe-polysaccharide (Polysaccharide) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Polysaccharide** là một chuỗi dài gồm các đường đơn nối với nhau, có nhánh hoặc không. Nó có hơn chừng mười mắt xích, và nhiều khi có hàng nghìn. Tên của nó nói nó có mắt xích nào và mối nối nào.
:::

::: example ex:swe-chain-mass (Khối lượng của một chuỗi)
**Một chuỗi 1000 mắt xích glucose có khối lượng bao nhiêu?** *Glucose có 180,16 g/mol và nước có 18,02 g/mol.*

*Đếm nước.* Cứ mỗi mối nối thì một phân tử nước đã rời đi. Một chuỗi 1000 mắt xích không nhánh có 999 mối nối. Vậy khối lượng mol là
$$ 1000 \times \qty{180.156}{} - 999 \times \qty{18.015}{} = 162\,159 \text{ g/mol,} $$
hay khoảng 162 200 g/mol.

*Cách ngắn hơn.* Một mắt xích trong chuỗi có $180{,}156 - 18{,}015 = 162{,}141$ g/mol. Với $n$ mắt xích, hãy lấy $n \times 162{,}141$ rồi cộng thêm một phân tử nước, 18,0, cho hai đầu. Với một chuỗi dài, bước cuối này không làm con số khác đi.

*Kiểm tra.* Với $n = 2$, công thức ngắn cho $324{,}28 + 18{,}02 = 342{,}30$ g/mol. Đó là maltose, $\ce{C12H22O11}$.
:::

Chuỗi thật dài đến đâu? Cellulose lấy từ gỗ có từ 300 đến 1700 mắt xích, còn trong bông là từ 800 đến 10 000 [@wikipediacellulose2026]. Phần thẳng của tinh bột có từ 300 đến 3000 [@wikipediaamylose2026]. Không chuỗi nào có một chiều dài cố định như protein. Tế bào làm chúng cho dài, và nó không đếm.

## Một mối nối đi lên, một mối nối đi xuống {#sec:swe-up-down}

Hãy xem một mối nối làm gì với cái vòng *kế tiếp*. Cầm một vòng trong tay, mép phẳng quay về phía bạn. Liên kết ở carbon 4 đi ra theo hướng nằm ngang, ở phía bên trái. Nếu liên kết ở carbon 1 cũng nằm ngang, nó đi ra ở bên phải theo gần như cùng một hướng. Khi ấy vòng kế tiếp nằm thẳng hàng với vòng đầu. Nếu liên kết ở carbon 1 đứng thẳng, nó đi xuống. Khi ấy vòng kế tiếp nằm thấp hơn và lệch đi một góc.

::: figure fig:swe-up-down {fig=b1-10-up-link-down-link width=1}
Cùng những vòng ấy với hai kiểu mối nối. Ở trên là mối nối β: chuỗi đi thẳng mãi, và cứ cách một vòng lại có một vòng lật úp. Ở dưới là mối nối α: vòng thứ hai lệch một góc so với vòng thứ nhất. Các mũi tên chỉ hướng từ nguyên tử oxygen của mối nối này đến mối nối sau.
:::

Một góc cứ mỗi bước lại lặp lại thì tạo thành vòng tròn, hoặc thành một sợi xoắn nếu nó còn leo lên nữa. Bạn biết điều này ở cầu thang xoắn, nơi mỗi bậc xoay thêm cùng một góc nhỏ. Trong sợi xoắn mà tinh bột cuốn quanh iodine, sáu mắt xích đi hết một vòng, và mỗi vòng leo lên khoảng 8 Å [@pesek2024]. (Mục này đo các nguyên tử nên ta tính bằng ångström. 1 nm là 10 Å.) Trong cellulose, hai mắt xích chiếm 10,38 Å [@mazumder2023]. Đem chia, bạn được chiều dài chuỗi ứng với mỗi mắt xích:

| Chuỗi | Góc xoay mỗi mắt xích | Chiều dài mỗi mắt xích | 1000 mắt xích |
| ------------------ | -------------- | -------------- | -------------- |
| sợi xoắn của tinh bột (α-1,4) | 60° | 8/6 = 1,3 Å | 133 nm |
| dải cellulose (β-1,4) | 180° | 10,38/2 = 5,19 Å | 519 nm |

Cùng một số mắt xích mà dải dài gấp bốn lần sợi xoắn. Sợi xoắn có chiều dài của nó cuốn lại.

::: figure fig:swe-coil-band {fig=b1-10-coil-and-band interactive=coil-and-band width=1}
Tám mắt xích glucose với mối nối α, và tám mắt xích với mối nối β, theo cùng một tỉ lệ. Ở bên trái, bạn nhìn sợi xoắn từ bên cạnh và từ đầu của nó. Ở bên phải là dải. Chúng tôi tính chỗ của các nguyên tử cho trang này từ chiều cao đo được của một vòng xoắn, chiều dài đo được của một mắt xích và các độ dài liên kết của vòng đơn.
:::

## Vì sao giấy không tan {#sec:swe-bands}

Mỗi mắt xích trong chuỗi nào cũng còn ba nhóm OH, ở carbon 2, 3 và 6. Vậy hai chuỗi có cùng số bàn tay để nắm liên kết hydrogen. Khác nhau ở chỗ ai nắm lấy những bàn tay ấy.

::: figure fig:swe-bands {fig=b1-10-bands-side-by-side width=1}
Hai dải cellulose nằm cạnh nhau. Các nét chấm là liên kết hydrogen. Một số nằm trong cùng một dải, từ vòng này sang vòng kia, và giữ cho dải cứng. Số khác đi từ dải này sang dải kia. Trong tấm này, nhóm OH nào cũng có bạn, và không còn nhóm nào cho nước.
:::

*Các dải* nằm phẳng, dải này cạnh dải kia, như trong @fig:swe-bands. Các nhóm của một dải đứng đúng chỗ mà các nhóm của dải bên cạnh với tới được. Vậy các nhóm OH bận nắm lấy nhau. Nước đến mặt ngoài của một bó như thế và không tìm thấy bàn tay nào rảnh ở bên trong. Kéo một mắt của tấm lưới này thì mọi mắt khác giữ nó lại. Trong nước, cellulose giữ được trật tự cho đến 320 °C, và muốn thế phải có áp suất 25 MPa để nước vẫn còn lỏng [@wikipediacellulose2026].

Dải họp thành bó, bó họp thành sợi, sợi họp thành vách: cái cây đứng được là nhờ thế. Gỗ có từ 40 đến 50 phần trăm là cellulose [@wikipediawood2026]. Kéo một dải thì nó không dài thêm được, vì nó đã thẳng sẵn. Đó là lí do vì sao một sợi chỉ bông gần như không giãn khi bạn kéo.

*Các sợi xoắn* không làm được như vậy. Sợi xoắn tròn và rỗng, mà hai vật tròn thì chạm nhau theo một đường chứ không theo cả một mặt. Trong hạt tinh bột, các chuỗi cũng có ít nhiều trật tự. Nhiều chuỗi nằm thành cặp, xoắn vào nhau. Nhưng giữa chúng có kẽ hở, và phần lớn các chuỗi có nhánh nên càng khó xếp cho ngay ngắn. Khi làm ấm hạt tinh bột trong nước, nước chen vào giữa các chuỗi và nắm lấy các nhóm OH. Hạt trương lên và mềm ra. Có loại bắt đầu ở 55 °C, có loại đến 85 °C mới bắt đầu [@wikipediagelatinization2026]. Mọi thứ nước xốt sánh đều nhờ việc này.

Vậy *không tan* không có nghĩa là phân tử không ưa nước. Đó là một cuộc giành nhau cùng những bàn tay ấy. Cellulose có đầy nhóm OH, và một giọt nước loang ra trên giấy ngay tức khắc. Nước làm ướt các bó, nhưng không tách chúng ra được.

## Một hàng iodine trong đường hầm {#sec:swe-iodine}

Sợi xoắn còn một tính chất nữa mà dải không thể có. Nó rỗng. Các nhóm OH của nó nằm ở phía ngoài và ở hai miệng, còn thành bên trong làm từ các nhóm C-H và các nguyên tử oxygen của mối nối. Đường hầm rộng khoảng 5 Å [@pesek2024]. Đó là bề rộng của một nguyên tử iodine cùng đám mây electron của nó.

::: figure fig:swe-iodine {fig=b1-10-iodine-in-the-coil width=1}
Các nguyên tử iodine trong sợi xoắn, bổ dọc theo chiều dài. Các nguyên tử cách nhau khoảng 3,1 Å, vậy mỗi vòng xoắn có từ hai đến ba nguyên tử. Một hàng chừng 14 nguyên tử cần từ năm đến sáu vòng. Sợi xoắn và các khoảng cách vẽ đúng tỉ lệ. Hàng ấy gồm những gì, nói cho tường tận, thì vẫn còn là câu hỏi mở.
:::

Cồn iodine màu nâu có các phân tử iodine, $\ce{I2}$, và các ion iodide, $\ce{I-}$, và chúng ghép với nhau thành những ion dài hơn. Trong đường hầm, chúng đứng thành một hàng, và electron có thể chạy dọc theo hàng. Một hàng dài như thế hấp thụ ánh sáng cam và đỏ, ở gần 600 đến 620 nm [@pesek2024]. Phần còn lại cho mắt là màu xanh. Trong hàng ấy, các nguyên tử iodine chia nhau electron như thế nào thì vẫn chưa rõ, sau hai trăm năm người ta nhìn tinh bột hoá xanh [@wikipediastarchtest2026].

Màu cũng là một cái thước. Một hàng cần một đường hầm đủ dài:

| Số mắt xích trong sợi xoắn | Màu với iodine |
| ------------------ | ------------------ |
| dưới 10 | không có màu mới |
| 10 đến 25 | cam |
| 25 đến 40 | đỏ |
| 40 đến 130 | xanh |

Các ranh giới này lấy từ những chuỗi đã biết chiều dài [@pesek2024]. Vậy một giọt iodine nói được nhiều hơn là "có tinh bột hay không". Tinh bột thẳng thành xanh. Loại có nhánh chỉ có những sợi xoắn ngắn nên thành tím ngả đỏ [@pesek2024]. Còn cellulose, với dải phẳng của nó, thì không có đường hầm nào.

## Vì sao enzyme dừng lại {#sec:swe-enzyme}

Bây giờ hãy nói đến tờ giấy trên đĩa của bạn. Nước bọt của chúng ta có một enzyme, amylase, cắt mối nối α-1,4 của tinh bột. Ta không có enzyme nào cho mối nối β-1,4 của cellulose. Có phải mối nối β bền hơn không? Không có gì trong chương này nói như thế. Cả hai là cùng một loại acetal, và trong nước thì với cả hai, cân bằng đều nghiêng về phía các mảnh đã cắt.

Lí do là chỗ đứng. Hãy nhớ lại lysozyme ở Chương 7: hai nhóm acid của enzyme phải đứng ngay ở mối nối, mỗi bên một nhóm, và nước phải tới được carbon 1. Ở amylase, cái túi là một rãnh có khúc uốn, và một đoạn của sợi xoắn nằm vừa trong đó. Khi ấy các mối nối α của nó nằm trước các nhóm làm việc cắt. Một dải phẳng thì không vừa với khúc uốn. Cho dù có một đoạn nằm được ở đó, các mối nối của nó cũng quay sang hướng khác.

::: figure fig:swe-enzyme {fig=b1-10-why-the-enzyme-stops width=1}
Một cái rãnh, hai chuỗi. Bên trái, một đoạn cong với các mối nối α nằm trong rãnh, và một mối nối đứng đúng chỗ hai nhóm làm việc cắt. Bên phải, một đoạn thẳng với các mối nối β chạm vào miệng rãnh, và không mối nối nào đến gần. Đây là hình vẽ của một ý, không phải của một enzyme có thật.
:::

Cũng có những enzyme cho mối nối β, gọi là các *cellulase*. Rãnh của chúng thẳng. Phần lớn chúng thuộc về vi khuẩn và nấm, và một số sinh vật như vậy sống trong dạ dày bò hay trong con mối [@wikipediacellulase2026]. Một đống lá trong vườn là glucose, vậy mà phần lớn loài vật bụng đói vẫn đi ngang qua nó.

::: check chk:swe-which-material
@fig:swe-which-material có bốn tấm thẻ. Mỗi thẻ nói một vật liệu có những mối nối nào.

1. Thẻ nào là của bông, thẻ nào của tinh bột thẳng, thẻ nào của tinh bột có nhánh, và thẻ nào của glycogen ở mục sau?
2. Những thẻ nào thành xanh với iodine, và thẻ nào không làm iodine đổi màu?
3. Enzyme cho mối nối α-1,4 nhận cả bốn. Ở thẻ nào nó không làm được gì?
4. "Bông làm từ một loại đường khác với tinh bột." Hãy sửa câu này.
:::

::: figure fig:swe-which-material {fig=b1-10-check-which-material width=1}
Cho @chk:swe-which-material. Bốn vật liệu, và những mối nối giữ các mắt xích glucose của chúng.
:::
