---
title: Những hình mẫu nào lặp lại được
source: content/M2-solid-state-chemistry/02-which-patterns-can-repeat/index.md
source_hash: d8907e6e
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:rpt-opening-a-short-symbol {fig=m2-02-opening-a-short-symbol width=1}
Bên trái: vài dòng trong tệp của đường ăn, lấy từ một cơ sở dữ liệu mở [@cod3500015]. Tệp liệt kê 45 nguyên tử, tức là các nguyên tử của một phân tử. Bên phải: ô mạng của tinh thể, trong đó có hai phân tử. Chỉ một phân tử có tên trong danh sách.
:::

Hãy mở tệp của đường ăn trong một cơ sở dữ liệu về tinh thể. Trong đó có các cạnh của ô mạng, các góc, rồi một danh sách, mỗi nguyên tử một dòng. Bạn đếm thử các dòng. Có 45 dòng, và đó là các nguyên tử của một phân tử sucrose (saccarozơ), $\mathrm{C_{12}H_{22}O_{11}}$.

Bây giờ hãy cân ô mạng bằng khối lượng riêng của đường. Nó chứa hai phân tử, tức là 90 nguyên tử (@fig:rpt-opening-a-short-symbol).

Ai đã nói cho máy tính biết 45 nguyên tử kia ở đâu?

Không ai quên chúng cả. Phía trên danh sách có một dòng ngắn: `P 1 21 1`. Trông như số hiệu của một cái kệ. Người làm về tinh thể thì đọc nó như một câu: *quay tất cả đi nửa vòng, leo lên nửa cạnh, và bạn lại gặp đúng những gì đã có.* Ai có phân tử thứ nhất và có câu này thì cũng có phân tử thứ hai, cùng mọi phân tử trong các ô khác.

Chương này dạy bạn đọc dòng ấy. Trên đường đi, bạn sẽ thấy vì sao số hình mẫu của tinh thể lại có hạn, dù tinh thể thì không.

::: figure fig:rpt-three-views-a-sugar-crystal {fig=m2-02-three-views-a-sugar-crystal width=1}
Đường nhìn theo ba cách. Bạn thấy gì: một hạt trong suốt có mặt phẳng. Các hạt làm gì: những phân tử xếp thành hàng, cứ cách một phân tử lại có một phân tử lật ngược. Kí hiệu nói gì: một cái tên ngắn cho cả hình mẫu.
:::

Hãy nhìn phần giữa của @fig:rpt-three-views-a-sugar-crystal. Các phân tử không quay mặt về cùng một phía. Cứ cách một phân tử lại có một phân tử lật ngược. Vậy mà không có gì là tình cờ: biết một phân tử là bạn biết tất cả.

Với mỗi hình trong chương này, hãy tập hỏi một câu: *phép nào đưa hình mẫu này về trùng với chính nó?* Một phép là điều bạn làm với cả tinh thể cùng một lúc. Nếu làm xong mà không ai thấy được là bạn đã làm, thì tinh thể có tính đối xứng ấy.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao tinh thể chỉ có các phép quay bậc 2, 3, 4 và 6, và vì sao bức tường ghép bằng hình năm cạnh lại có khe;
- tìm ra hệ của một tinh thể từ các trục của nó, chứ không phải từ dáng vẻ của ô mạng;
- theo dõi một nguyên tử đi dọc trục xoắn và đi qua mặt trượt;
- đọc một kí hiệu như $P2_1/c$ hay $Fm\bar 3m$ trong ba bước;
- đếm các nguyên tử trong một ô mạng từ một danh sách ngắn, rồi kiểm tra phép đếm bằng khối lượng riêng.

## Bạn đã sẵn sàng chưa?

1. Một chữ N nằm trên bàn. Quay nó đi nửa vòng thì bạn thấy gì? Còn khi đưa nó ra trước gương?
2. Điểm $(x, y, z)$ đi xuyên qua gốc toạ độ sang phía bên kia, và dừng lại ở cùng khoảng cách như trước. Toạ độ mới của nó là gì?
3. Cạnh ô mạng của muối dài 564,0 pm. Trên một hàng dài một milimét có bao nhiêu ô?
4. Một nguyên tử nằm ở $(1{,}2;\ 0{,}5;\ -0{,}3)$, tính theo các cạnh của ô mạng. Vị trí nào trong ô đầu tiên cũng là chỗ ấy?

Đây là các câu trả lời. Câu 1: vẫn là chữ N ấy, còn trong gương là chữ И. Câu 2: $(-x,-y,-z)$. Câu 3: khoảng 1,8 triệu. Câu 4: $(0{,}2;\ 0{,}5;\ 0{,}7)$. Nếu có câu nào chưa ra, bạn hãy đọc khung của nó.

> **Phép quay, phép gương, phép nghịch đảo.** Phép quay bậc 3 là một phần ba vòng. Phép gương đổi trái thành phải. Phép nghịch đảo đưa mỗi điểm đi xuyên qua cùng một tâm sang phía bên kia. Sau phép gương hay phép nghịch đảo, bàn tay trái thành bàn tay phải. Sau phép quay thì không (@sec:kal-inversion).

> **Mạng không phải là tinh thể.** [[unit-cell>|Ô mạng cơ sở]] là cái hộp. *Mạng* là tập hợp những điểm cho biết các hộp bắt đầu ở đâu. Một nguyên tử có thể nằm trên một điểm như thế, nhưng không bắt buộc (@prop:wlp-lattice-is-not-the-crystal).

> **Vị trí là các phần của cạnh.** Vị trí $(0{,}2;\ 0{,}1;\ 0{,}3)$ nghĩa là: đi 0,2 cạnh $a$, rồi 0,1 cạnh $b$, rồi 0,3 cạnh $c$. Thêm hay bớt một số nguyên thì vẫn đến chỗ ấy, trong một ô khác. Vậy lúc nào thích, bạn cũng có thể cộng hay trừ 1.

> **Khối lượng riêng từ ô mạng.** Lấy khối lượng của những gì có trong ô mạng chia cho thể tích của ô. Nếu mỗi ô có thể tích 1 picômét khối thì một mol ô sẽ lấp đầy $6{,}022\times 10^{-7}$ xentimét khối. Chỉ con số này là đủ cho cả chương.

## Dự đoán

Trong không gian, có bao nhiêu loại hình mẫu lặp lại được, nếu bạn chỉ đếm theo các phép và không quan tâm trong ô mạng có gì?

- 14
- 32
- 230
- bao nhiêu cũng được

Hãy viết ra một trong bốn câu trả lời, kèm một câu nói vì sao. Con số nằm ở @sec:rpt-two-hundred-and-thirty, và ba trong bốn câu trả lời có đếm một thứ gì đó.
