---
title: Một cái cây có nghìn đầu
source: content/B1-biochemistry/10-carbohydrates/05-a-tree-with-a-thousand-ends.md
source_hash: 90449f0a
translator: agent:vi-2026-12
reviewed_by: ""
---

Động vật cũng có kho glucose. Nó gọi là *glycogen*, và nằm trong gan và trong các bắp cơ. Một lá gan nặng 1,5 kg có thể chứa từ 100 đến 120 g [@wikipediaglycogen2026]. Các mối nối dọc theo chuỗi là α-1,4, như trong tinh bột. Nhưng glycogen không phải là một sợi xoắn dài. Nó là một cái cây.

## Sao không làm một chuỗi thật dài? {#sec:swe-why-branch}

Hãy nghĩ đến một chuỗi 50 000 mắt xích trên một đường duy nhất. Các enzyme dựng nó lên hay tháo nó ra đều làm việc ở đầu chuỗi. Một đầu là đầu mở, và ở đó cái kho bám vào một protein. Vậy một chuỗi duy nhất chỉ có một chỗ để làm việc. Nếu một bắp cơ cần ngay một nghìn phân tử glucose, nó sẽ phải chờ một enzyme làm một nghìn bước, hết bước này mới đến bước khác.

Bây giờ hãy cắt chuỗi thành 4000 mảnh, rồi ghép mỗi mảnh vào cạnh sườn của một mảnh khác. Cái kho vẫn có khối lượng ấy, và nó có hàng nghìn đầu. Hàng nghìn enzyme có thể làm việc cùng lúc. Chỗ ghép bên sườn là mối nối α-1,6: mắt xích đầu tiên của một nhánh bám vào carbon 6 của một mắt xích trên thân.

::: figure fig:swe-tree {fig=b1-10-glycogen-tree width=1}
Sáu tầng đầu của một cây glycogen. Mỗi nét ngắn là một chuỗi khoảng 13 mắt xích. Chuỗi nào ở bên trong cũng mang hai nhánh. Ở giữa là protein mà từ đó cái cây bắt đầu. Các đầu ngoài, có chấm tròn, là nơi glucose được thêm vào và lấy ra.
:::

Quy tắc của @fig:swe-tree rất đơn giản. Một chuỗi trung bình có 13 mắt xích, và mỗi chuỗi mang hai chuỗi khác, trừ những chuỗi ngoài cùng [@liuglycogen2021]. Mỗi lớp chuỗi mới là một *tầng*. Vậy số chuỗi cứ mỗi tầng lại gấp đôi: 1, 2, 4, 8 và cứ thế.

## Đếm các đầu {#sec:swe-count-ends}

::: example ex:swe-tree (Mười hai tầng)
**Một cái cây 12 tầng có bao nhiêu chuỗi, bao nhiêu đầu và bao nhiêu mắt xích glucose?** *Mỗi chuỗi có 13 mắt xích và mang hai chuỗi, trừ ở tầng cuối.*

*Tầng cuối.* Nó có $2^{11} = 2048$ chuỗi.

*Mọi tầng.* $1 + 2 + 4 + \dots + 2048$. Thêm 1 vào tổng này, nó sẽ gập lại: $1 + 1 = 2$, $2 + 2 = 4$, cho đến $2048 + 2048 = 4096$. Vậy tổng là $4096 - 1 = 4095$ chuỗi.

*Số mắt xích.* $4095 \times 13 = 53\,235$. Tính thành khối lượng là $53\,235 \times 162{,}14 = 8{,}6$ triệu g/mol.

*Số đầu.* Chuỗi nào cũng có một đầu ngoài, nhưng các enzyme rút ngắn chuỗi với tới dễ nhất những đầu ở tầng cuối. Có 2048 đầu như thế.

*Kiểm tra.* Một bài tổng quan về các phép đo cho khoảng 55 000 mắt xích trong một hạt đầy, và đường kính 42 nm [@liuglycogen2021]. Con số của ta thấp hơn 3 phần trăm. Chuỗi trung bình không dài đúng 13 mắt xích, nên nếu khớp hơn nữa thì cũng chỉ là may.
:::

::: figure fig:swe-ends {fig=b1-10-ends-count width=1}
Mỗi tầng thêm được gì. Các chấm là số chuỗi ngoài cùng, đọc trên thang bên trái, mỗi nấc gấp mười. Đường ở dưới cho thấy phần của tầng cuối trong tất cả các chuỗi. Nó giảm xuống một nửa rồi đứng ở đó. Vậy thêm một tầng thì cái kho luôn gấp đôi.
:::

Hãy nhìn đường ở dưới của @fig:swe-ends. Trong một cái cây lớn, một nửa số chuỗi nằm ở tầng ngoài cùng. Vậy một nửa cái kho, khoảng 26 600 mắt xích, chỉ cách một đầu chưa tới 13 bước. Điều đó đúng cho cây 8 tầng cũng như cho cây 12 tầng. Trên một đường thẳng 53 235 mắt xích, chỉ 13 mắt xích cuối là gần được đến thế.

## Vì sao cái cây ngừng lớn {#sec:swe-tree-stops}

Nếu thêm một tầng là kho gấp đôi, sao không làm 20 tầng? Vì chỗ thì không gấp đôi theo. Các chuỗi mọc ra ngoài, và mỗi tầng làm bán kính dài thêm cùng một bước. Bán kính 21 nm cho 12 tầng nghĩa là mỗi tầng 1,75 nm. Điều này khớp với sợi xoắn của ta: 13 mắt xích của nó dài $13 \times 1{,}33 = 17$ Å. Vậy mỗi tầng làm số mắt xích gấp đôi, nhưng không làm thể tích gấp đôi.

Hãy xem quả cầu 12 tầng đầy đến đâu. Nó có khối lượng $8{,}6 \times 10^6/(6{,}02 \times 10^{23}) = 1{,}4 \times 10^{-17}$ g. Một quả cầu 42 nm có thể tích $3{,}9 \times 10^{-17}$ cm³. Vậy trung bình mỗi xentimét khối có 0,37 g đường. Phần lớn nằm gần mặt ngoài, nơi có nhiều chuỗi. Tầng thứ mười ba sẽ làm khối lượng gấp đôi, mà thể tích quả cầu chỉ tăng 27 phần trăm. Như thế trung bình là 0,58 g, và ở mặt ngoài còn nhiều hơn. Một enzyme phải với tới đầu chuỗi thì không còn chỗ ở đó. Một mô hình dựng từ các con số đo được đặt giới hạn ở 12 tầng [@liuglycogen2021].

Cây thật phần lớn nhỏ hơn. Đường kính trung bình của chúng là khoảng 20 nm [@liuglycogen2021]. Với bước của ta, đó là một cái cây chừng sáu tầng, và nó còn lớn được nữa. Mô hình này gọn gàng, chuỗi nào cũng dài như nhau. Trong hạt thật, các chuỗi có nhiều chiều dài khác nhau, và các nhánh không mọc đều đặn như vậy.

## Đường ở mặt ngoài {#sec:swe-sugar-coat}

Không phải mọi loại đường trong tế bào đều là của để dành. Nhiều protein ở mặt ngoài tế bào mang những chuỗi đường ngắn có nhánh, khoảng mười mắt xích. Trong một protein như thế, gọi là *glycoprotein*, đường có thể chiếm 1 phần trăm khối lượng, cũng có thể chiếm 70 phần trăm [@wikipediaglycoprotein2026]. Chỗ hay gặp nhất để gắn một chuỗi như vậy là mạch bên của asparagine, đứng trước một serine hay threonine hai chỗ. Mắt xích đầu tiên ở đó là một glucose có nhóm $\ce{-NH-CO-CH3}$ ở carbon 2, gắn bằng mối nối β [@wikipedianlinked2026]. Tất cả các chuỗi đường ở mặt ngoài tế bào hợp lại thành một lớp áo. Trong mạch máu, một loại ảnh cho thấy lớp áo này dày từ 50 đến 100 nm, còn một loại ảnh khác cho thấy nó dày hơn thế trên mười lần [@wikipediaglycocalyx2026]. Một lớp áo mềm và ướt thì khó đo.

::: figure fig:swe-coat {fig=b1-10-sugar-coat width=1}
Một mảnh mặt ngoài của tế bào, phóng to 3 triệu lần. Màng dày 4 nm. Có hai protein đứng trong màng, và mỗi protein mang những chuỗi đường ngắn. Một hình lục giác là một mắt xích cỡ 0,5 nm. Số chuỗi và chỗ của các chuỗi là do chúng tôi nghĩ ra cho trang này.
:::

Chúng dùng để làm gì? Chúng giữ nước, chúng giữ cho các tế bào khác ở xa ra, và chúng là dấu hiệu để những phân tử khác bám vào. Mục đầu tiên đã cho thấy chỉ một nhóm cũng có thể nói lên nhiều điều. Nhóm máu A và B là một trường hợp như thế. Cả hai có cùng một chuỗi ngắn trên hồng cầu. Ở đầu chuỗi, A có một galactose mang nhóm $\ce{-NH-CO-CH3}$ ở carbon 2, còn B có một galactose thường với OH ở chỗ ấy [@wikipediaabo2026]. Chỉ là một nhóm trên một phân tử đường giữa bao nhiêu phân tử. Các protein của hệ miễn dịch bám vào A thì không bám vào B. Máu nào an toàn cho một người là việc của bệnh viện, không phải việc của một hình vẽ.

Hãy nhớ lại mười một cách nối hai mắt xích. Một chuỗi mười phân tử đường thuộc bốn loại, lại có nhánh, có nhiều dạng đến mức không ai liệt kê hết. Tế bào dùng được những chuỗi ấy làm dấu hiệu chính vì chúng nhiều như thế. Nó đọc chúng ra sao là một lĩnh vực đang được nghiên cứu hôm nay.
