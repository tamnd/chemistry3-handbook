---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/11-graphs/solutions.md
source_hash: 40e11f51
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:two-lists
1. Đó là acetic acid, acid của giấm. Nguyên tử 2 có các láng giềng 1, 3 và 4, và liên kết với oxygen 3 là liên kết đôi.
2. Nguyên tử 1 (C): 2. Nguyên tử 2 (C): 1, 3, 4. Nguyên tử 3 (C): 2. Nguyên tử 4 (O): 2. Ba liên kết phải cho 6 mục, và ở đây có $1 + 3 + 1 + 1 = 6$.
3. Bảng ấy sai. Mỗi liên kết cho hai mục, nên số mục phải là số chẵn. Thiếu một phía của một liên kết, hoặc thừa một mục.
4. O 1: 2. C 2: 1, 3. C 3: 2. Bảng không sai. Các con số ấy là những cái tên khác cho cùng những nguyên tử.
:::

::: answer chk:from-a-line-to-a-graph
1. Hình C. Vòng có năm nguyên tử: số 1 mở ở nguyên tử 2 và đóng ở nguyên tử 7, còn oxygen là nguyên tử 6, nằm ngoài vòng. Giữa carbon mang nhóm methyl và carbon mang oxygen có một nguyên tử ở phía này và hai nguyên tử ở phía kia.
2. Số 2. Nguyên tử 3 đã từng nằm trên nó, nhưng ngoặc bên trong đã đóng rồi. Ngón tay ở nguyên tử 3.
3. Chỉ với dòng cuối. Trong `CC(C(C)O)C`, dấu ngoặc thứ hai ghi nguyên tử 3 đè lên nguyên tử 2. Vì thế carbon cuối gắn vào nguyên tử 3 chứ không gắn vào nguyên tử 2. Trong hai dòng đầu, không lúc nào có hơn một ngoặc đang mở.
4. Cả hai chữ số đứng sau nguyên tử 1. Số `1` nối nguyên tử 1 với 3, còn số `2` nối nguyên tử 1 với 4. Có bốn nguyên tử và năm liên kết.
:::

::: answer chk:the-hydrogens-that-nobody-wrote
1. Nguyên tử 1 có ba, nguyên tử 4 có một, nguyên tử 5 không có, và nguyên tử 6 có một. Công thức là $\ce{C8H9NO2}$.
2. Ba, hai và một: ammonia, hydrogen sulfide và hydrogen chloride. Khi không có carbon, chương trình luôn viết hydrogen ở đầu, nên nó in `HCl`. Theo đúng thứ tự Hill thì phải là `ClH`.
3. Trong vòng phẳng đếm được hai liên kết, thêm một cho vòng. Vậy là ba, và không thiếu gì. Trong `C1CCNCC1` chỉ có hai liên kết đơn, nên thiếu một hydrogen.
4. Người thứ hai. Người thứ nhất có một thông báo và chữa được dòng của mình. `CCCO` là một dòng viết đúng của propan-1-ol, và chẳng có thông báo nào.
:::

::: answer chk:bonds-minus-atoms
1. A có 5 điểm và 5 vạch: một vòng. B có 4 điểm và 6 vạch: ba vòng. C có 7 điểm và 6 vạch: không có vòng nào, dù nó gần khép kín.
2. $19 - 17 + 1 = 3$.
3. Số liên kết lấy đi được không thể nhỏ hơn 0. Vậy một trong ba con số bị sai: danh sách thiếu một liên kết, hoặc đếm sai số mảnh, chẳng hạn cứ lấy 1 cho một đồ thị có ba mảnh.
4. Nó dùng 22 liên kết, ít hơn số nguyên tử một. Thừa ra hai liên kết, mỗi vòng một.
:::

::: answer chk:the-same-molecule-twice
1. A là một phân tử, 2-methylbutane, một lần vẽ nhánh ở bên trái và một lần ở bên phải. B là hai phân tử. Trong hình bên trái, nguyên tử có ba láng giềng đứng cạnh hai đầu mút, còn trong hình bên phải nó chỉ đứng cạnh một. C là một phân tử. Vòng chỉ bị lật lại.
2. Lúc đầu: 1, 3, 1, 1. Sau một lượt, cả bốn đều mang số 3. Sau hai lượt: 3, 9, 3, 3. Các nguyên tử 1, 3 và 4 có con số như nhau, nhưng nguyên tử 4 là oxygen. Các nhãn là C3, C3 và O3.
3. "Tôi không tìm thấy chỗ khác nhau nào trong năm lượt." Bạn không được viết "chúng là một".
4. $5 \times 4 \times 3 \times 2 \times 1 = 120$.
:::

## Những bước đầu tiên

::: answer exr:gph-lactic-table
(b) 1: 2. 2: 1, 3, 4. 3: 2. 4: 2, 5, 6. 5: 4. 6: 4. Có 10 mục cho 5 liên kết. (c) Nguyên tử 2 và 4.
:::

::: solution exr:gph-lactic-table
(a) Nguyên tử: 1 C, 2 C, 3 O, 4 C, 5 O, 6 O. Liên kết: 1, 2 bậc 1; 2, 3 bậc 1; 2, 4 bậc 1; 4, 5 bậc 2; 4, 6 bậc 1. Dấu ngoặc `(O)` đặt nguyên tử 2 lên chồng, nên nguyên tử 4 nối với nguyên tử 2 chứ không nối với oxygen.

(b) Ghi mỗi liên kết vào cả hai phía. Năm liên kết cho mười mục.

(c) Nguyên tử 2 và nguyên tử 4 có ba láng giềng. Trong hình vẽ, đó là những chỗ mạch có nhánh.
:::

::: answer exr:gph-draw-maltol
(a) 9. (b) Một. (c) $\ce{C6H6O3}$.
:::

::: solution exr:gph-draw-maltol
(a) Các hàng có $1 + 3 + 3 + 1 + 3 + 1 + 2 + 2 + 2 = 18$ mục, vậy có 9 liên kết.

(b) Chín nguyên tử, chín liên kết, một mảnh: $9 - 9 + 1 = 1$.

(c) Vòng gồm các nguyên tử 2, 3, 5, 7, 8 và 9. Một trong số đó là oxygen, nguyên tử 9. Trên nguyên tử 2 có một nhóm methyl, trên nguyên tử 3 có một nhóm OH, và trên nguyên tử 5 có một oxygen nối bằng liên kết đôi. Hydrogen: 3 ở nguyên tử 1, 1 ở nguyên tử 4, 1 ở nguyên tử 7 và 1 ở nguyên tử 8. Vậy công thức là $\ce{C6H6O3}$.
:::

::: answer exr:gph-three-lines
(a) $\ce{C3H8O3}$. (b) $\ce{C7H6O}$. (c) $\ce{C6H5NO2}$.
:::

::: solution exr:gph-three-lines
(a) O 1, C 2, C 3, O 2, và cứ thế: các nguyên tử O, C, C, O, C, O nhận 1, 2, 1, 1, 2 và 1 hydrogen. Tổng cộng là 8.

(b) Oxygen không nhận gì, còn carbon bên cạnh nó nhận một. Carbon viết nhỏ đầu tiên có ba liên kết và thêm một cho vòng, nên không nhận gì. Năm carbon còn lại mỗi cái nhận một. Tổng cộng là 6.

(c) Oxygen ở đầu nhận một, carbon của nhóm acid và oxygen thứ hai của nhóm ấy không nhận gì. Trong năm carbon viết nhỏ, carbon mang nhóm acid không nhận gì và bốn carbon kia mỗi cái nhận một. Nitơ không nhận gì. Tổng cộng là 5.
:::

::: answer exr:gph-broken-line
(a) Vị trí 3, một số khép vòng đang chờ bạn cặp. (b) Một số `1` ở cuối, tại vị trí 19. (c) Một mạch hở, $\ce{C10H22O}$. (d) Tất cả, trừ số nguyên tử.
:::

::: solution exr:gph-broken-line
(a) Nó nói: "position 3: the ring number 1 waits here for a second 1, and none comes", tức là ở vị trí 3, số khép vòng 1 đang chờ một số 1 thứ hai mà không có số nào đến.

(b) `CC1CCC(C(C)C)C(O)C1`. Carbon cuối phải nối với nguyên tử 2.

(c) Không có chữ số, dòng cho 11 nguyên tử và 10 liên kết, và không có gì khép lại. Đó là một alcohol mạch hở. Nguyên tử 2 và nguyên tử 11 có ít hơn một liên kết so với trong menthol, nên mỗi cái nhận thêm một hydrogen.

(d) Nguyên tử: 11 và 11. Liên kết: 11 và 10. Hydrogen: 20 và 22. Vòng: 1 và 0. Vậy một chương trình âm thầm sửa lỗi đã làm ra một chất khác, mà không ai được báo.
:::

## Thêm một ý nữa

::: answer exr:gph-sugar
(a) 4. (b) 13 liên kết ngoài vòng, 11 liên kết trong vòng, hai vòng. (c) 5: 4, 6, 8, 20. 9: 8, 10, 18. 21: 20. Nguyên tử 8 nối hai nửa. (d) Cả bốn con số đều không đổi.
:::

:::: solution exr:gph-sugar
(a) $23 - 20 + 1 = 4$.

(b) Hai vòng có sáu và năm nguyên tử, và không có nguyên tử chung. Vậy có $6 + 5 = 11$ liên kết trong vòng. Phân tử có 23 nguyên tử trong một mảnh và hai vòng, nên có $23 - 1 + 2 = 24$ liên kết. Còn lại 13.

(c) @fig:gph-answer-sugar có cả bảng. Oxygen 8 có một láng giềng ở mỗi nửa.

::: figure fig:gph-answer-sugar {fig=f5-11-answer-sugar width=0.95}
Bảng láng giềng của sucrose. Có 48 mục cho 24 liên kết.
:::

(d) Trước: 23 nguyên tử của đường và một của nước cho $V = 24$. Có 24 liên kết và $P = 2$. Vậy $R = 24 - 24 + 2 = 2$. Trong phản ứng, một liên kết ở nguyên tử 8 bị cắt, và oxygen của nước tạo một liên kết mới với carbon vừa được tự do. Sau: hai phân tử, mỗi phân tử có 12 nguyên tử và 12 liên kết. $V$, $E$, $P$ và $R$ vẫn như trước, vậy mà các phân tử đã là phân tử khác. Bốn con số bằng nhau không chứng minh rằng chẳng có gì xảy ra.
::::

::: answer exr:gph-two-counts
(a) 5 và 4; liên kết đôi. (b) 6 và 2; bốn liên kết đôi. (c) $R + X = (2C + 2 + N - H)/2$, với $X$ là số liên kết thêm.
:::

::: solution exr:gph-two-counts
(a) Công thức phân tử cho $(2 \times 27 + 2 - 46)/2 = 5$. Đồ thị cho $31 - 28 + 1 = 4$. Đơn vị thứ năm là liên kết đôi trong một vòng.

(b) Công thức phân tử cho $(16 + 2 + 4 - 10)/2 = 6$, còn đồ thị cho $15 - 14 + 1 = 2$. Vậy có bốn liên kết thêm: hai ở các nguyên tử oxygen và hai trong các vòng.

(c) Gọi $X$ là số liên kết thêm. Mọi liên kết của các nguyên tử không kể hydrogen cộng lại là $4C + 3N + 2O$. Một liên kết giữa hai nguyên tử như thế được đếm ở cả hai đầu, nên chúng cho $2(E + X)$. Một liên kết với hydrogen được đếm một lần, và chúng cho $H$. Do đó
$$ 4C + 3N + 2O = 2E + 2X + H. $$
Mà $V = C + N + O$ và $E = R + V - 1$. Thay vào:
$$ 4C + 3N + 2O = 2R + 2C + 2N + 2O - 2 + 2X + H. $$
Oxygen mất đi ở cả hai vế, và còn lại $R + X = (2C + 2 + N - H)/2$.

(d) Đồ thị đếm một liên kết cho mỗi vòng. Công thức phân tử đếm đúng bốn liên kết ấy, thêm vạch thứ hai của liên kết đôi.
:::

::: answer exr:gph-tree
(a) $E = V - 1$. (b) Mỗi nguyên tử mới đem theo một liên kết. (c) $H = 2n + 2$. (d) Không.
:::

::: solution exr:gph-tree
(a) Không có vòng nghĩa là $R = 0$, và một mảnh nghĩa là $P = 1$. Vậy $0 = E - V + 1$.

(b) Một nguyên tử thì không có liên kết nào. Mỗi nguyên tử gắn thêm đem theo đúng một liên kết, vì liên kết thứ hai sẽ khép lại một vòng. Sau khi thêm $V - 1$ nguyên tử thì có $V - 1$ liên kết.

(c) Tính cả hydrogen thì có $n + H$ nguyên tử, vậy có $n + H - 1$ liên kết. Bây giờ đếm liên kết từ phía các nguyên tử. Mỗi carbon có bốn, mỗi hydrogen có một, và mỗi liên kết được đếm ở cả hai đầu: $(4n + H)/2$. Cho hai số bằng nhau: $4n + H = 2n + 2H - 2$, do đó $H = 2n + 2$.

(d) Không. Chỉ có số nguyên tử và số liên kết đi vào lập luận. Butane và 2-methylpropane đều có mười hydrogen.
:::

::: answer exr:gph-most-bonds
(a) 60 liên kết và 31 vòng. (b) 435. (c) 90 liên kết và 31 vòng. (d) 32 so với 31.
:::

::: solution exr:gph-most-bonds
(a) Mỗi carbon có nhiều nhất bốn liên kết, và mỗi liên kết có hai đầu: $30 \times 4 / 2 = 60$. Với một mảnh thì có $60 - 30 + 1 = 31$ vòng. Không còn chỗ cho hydrogen nào nữa.

(b) Mỗi điểm trong 30 điểm nối được với 29 điểm khác, và mỗi vạch được đếm hai lần: $30 \times 29 / 2 = 435$. Bảng của một danh sách chưa biết có thể có bất cứ vạch nào trong số ấy, còn hoá học cho phép chưa đến một phần bảy.

(c) $60 \times 3 / 2 = 90$ liên kết, và $90 - 60 + 1 = 31$ vòng.

(d) Có 32 mặt mà chỉ có 31 vòng. Chuyện này giống với adamantane, vốn có bốn mặt và ba vòng. Cắt một liên kết ở mỗi mặt trong 31 mặt, cắt cho đúng cách, thì mặt cuối cùng cũng hở.
:::

::: answer exr:gph-two-rounds
(a) Cả hai có C1, C1, C2, C3, O1. (b) C2, C3, C4, C4, O3 và C3, C3, C4, C4, O2. Chúng khác nhau. (c) Nhãn của oxygen. (d) Không.
:::

::: solution exr:gph-two-rounds
(a) `CCC(C)O` có các con số 1, 2, 3, 1, 1, còn `CC(C)CO` có 1, 3, 1, 2, 1. Kèm kí hiệu và xếp theo thứ tự thì chúng như nhau.

(b) Các con số mới là 2, 4, 4, 3, 3 và 3, 4, 3, 4, 2. Bây giờ O3 đứng đối với O2.

(c) Oxygen mang con số của láng giềng duy nhất của nó. Ở phân tử thứ nhất, nó gắn vào một carbon có ba láng giềng, còn ở phân tử thứ hai vào một carbon có hai. Nhà hoá học nói: một alcohol bậc hai và một alcohol bậc một.

(d) Không. Bỏ kí hiệu đi thì sau một lượt cả hai đều có 2, 3, 3, 4, 4, và mãi mãi như nhau. Hai phân tử có cùng một khung năm điểm, chỉ có oxygen đứng ở một điểm khác.
:::

::: answer exr:gph-five-bonds
(a) Nguyên tử 2 có năm. (b) Hàng cuối phải là 7, 9. (c) Cả hai phần đều đúng, nhưng đó là một chất khác.
:::

::: solution exr:gph-five-bonds
(a) Nguyên tử 2 có $1 + 2 + 1 + 1 = 5$. Với các nguyên tử còn lại, carbon có nhiều nhất bốn và oxygen có hai.

(b) Các hàng 1, 2 và 2, 3 và 2, 4 làm nên nửa acid của ester. Nguyên tử 9 không có việc gì ở đó. Nhóm 3-methylbutyl kết thúc bằng một nhánh, vậy nguyên tử 9 thuộc về nguyên tử 7: `CC(=O)OCCC(C)C`.

(c) Khi nguyên tử 9 gắn vào nguyên tử 5, không nguyên tử nào có năm liên kết, và công thức là $\ce{C7H14O2}$. Nhưng bây giờ nhánh nằm ngay cạnh oxygen. Anh ấy nhìn công thức mà quên cái tên.

(d) Đếm thì tìm được một nguyên tử có quá nhiều liên kết, như ở đây. Nó không tìm được một liên kết đi nhầm đến một nguyên tử còn chỗ cho nó, như ở (c). Nó cũng không tìm được một nguyên tử bị thiếu ở cuối mạch.
:::

## Xa hơn một bước

::: hint exr:gph-ring-bonds
Với (a): một vòng là hai đường khác nhau giữa cùng hai nguyên tử. Với (b): lấy từng liên kết đi, và mỗi lần hãy hỏi còn đường thứ hai không.
:::

::: answer exr:gph-ring-bonds
(b) $B + 1$. (c) 6 và 12. (d) Khoảng 6000 và khoảng 150 triệu.
:::

::: solution exr:gph-ring-bonds
(a) Nếu liên kết nằm trong vòng, hai nguyên tử của nó vẫn nối với nhau theo phía bên kia của vòng, và không có gì rời ra. Đó là bước 1. Nếu không có liên kết ấy mà không có gì rời ra, thì có đường thứ hai giữa hai nguyên tử của nó, và đường này cùng với liên kết làm thành một vòng. Đó là bước 3.

(b) Mỗi liên kết trong $B$ liên kết khi bị lấy đi thì thêm một mảnh, lại theo bước 3. Vậy có $B + 1$ mảnh.

(c) Menthol có $11 - 6 = 5$ liên kết ngoài vòng, vậy có 6 mảnh: cái vòng và năm nguyên tử lẻ. Cholesterol có $31 - 20 = 11$, vậy có 12 mảnh: bốn vòng dính với nhau và 11 nguyên tử lẻ.

(d) Một lần đếm cần $V + 2E$ bước, và có $2E$ lần đếm. Với cholesterol, $28 + 62 = 90$, nhân 62, được khoảng 6000. Với protein, $5000 + 10\,200 = 15\,200$, nhân 10 200, được khoảng $1{,}6 \times 10^8$. Với máy tính, như thế vẫn chưa đến chừng một giây. Nhưng số bước tăng theo bình phương của kích thước, và nhiều nguyên tử gấp một trăm lần thì lâu gấp mười nghìn lần.
:::

::: hint exr:gph-twelve-cage
Hãy đếm liên kết theo ba nhóm: vòng dưới, vòng trên và các cột. Rồi hỏi mỗi nguyên tử có bao nhiêu láng giềng. Với (d), đếm các mặt của adamantane rồi so với số vòng của nó.
:::

::: answer exr:gph-twelve-cage
(a) 12, 15 và 4. (b) 18 hydrogen, $\ce{C12H18}$. (c) Năm. (d) Ít hơn số mặt một vòng. (e) Có hai loại nguyên tử.
:::

::: solution exr:gph-twelve-cage
(a) Hai vòng có $6 + 6$ liên kết, thêm ba cột là 15. Vậy $R = 15 - 12 + 1 = 4$.

(b) Sáu nguyên tử ở các cột mỗi cái có ba láng giềng và một hydrogen. Sáu nguyên tử kia mỗi cái có hai láng giềng và hai hydrogen. Tổng cộng là $6 + 12 = 18$.

(c) Ở dưới có một vòng, ở trên có một vòng. Giữa hai cột có một ô cửa sổ với các nguyên tử 1, 2, 3, 9, 8 và 7, và có ba ô như thế. Vậy có năm vòng sáu. Nhìn từ trên xuống, bạn chỉ thấy hai vòng lớn, vòng này che vòng kia. Nhìn từ bên cạnh, bạn thấy các ô cửa sổ.

(d) Năm mặt và bốn vòng, cũng như adamantane có bốn mặt và ba vòng. Các mặt đóng kín cái lồng từ mọi phía. Nếu mở hết trừ một mặt thì mặt cuối cùng cũng hở.

(e) Lúc đầu, các nguyên tử ở cột mang số 3 và các nguyên tử kia mang số 2. Sau một lượt là 7 và 6, sau hai lượt là 19 và 14. Mỗi nguyên tử ở cột có hai láng giềng thuộc loại kia và một láng giềng cùng loại với nó, nên mãi mãi vẫn như thế.
:::

::: hint exr:gph-charges
Hãy làm như thể bạn là chương trình và đang đứng ở `[`. Khi đến `]`, bạn cầm những gì? Viết ra từng thứ, và xem thứ nào chưa có ô.
:::

::: answer exr:gph-charges
(b) Thêm hai ô: điện tích, và một dấu cho biết các hydrogen đã được viết ra rồi. (c) Các bước từ 3 đến 5.
:::

::: solution exr:gph-charges
(a) Na mang điện tích +1 và Cl mang điện tích −1, không có liên kết và không có hydrogen. N có bốn hydrogen và mang điện tích +1. Trong dòng cuối, N có ba hydrogen và mang điện tích +1, rồi đến một carbon có hai hydrogen, một carbon không có hydrogen, một oxygen không có hydrogen, và một oxygen không có hydrogen mang điện tích −1.

(b) Chẳng hạn: "*`[`:* đọc một kí hiệu; nếu tiếp theo là `H`, đọc con số sau nó, không có thì lấy 1; nếu tiếp theo là `+` hoặc `-`, ghi lại làm điện tích; rồi phải có `]`. Sau đó đi tiếp như với một chữ cái." Một nguyên tử cần một ô cho điện tích và một ô nói rằng "đã viết trong ngoặc vuông".

(c) Chương trình không được điền thêm. Trong ngoặc vuông, các hydrogen đã được viết ra, và các số thường gặp không đúng cho nguyên tử mang điện tích. Nếu không, `[Na+]` hay `[O-]` sẽ nhận một hydrogen mà không ai muốn. Bộ đếm liên kết thì vẫn được chạy.

(d) `[Na+`: vị trí 1, dấu ngoặc này không bao giờ được đóng. `[+Na]`: vị trí 2, gặp "+", trong khi trước hết phải có một kí hiệu. `[Nx]`: vị trí 2, gặp "Nx", không phải là nguyên tố nào. Vị trí đếm từ 1.

(e) Nó nên dừng, hoặc đọc tiếp và nói thật rõ rằng đã mất thông tin về tay trái, tay phải. Trong một danh sách thuốc, dạng tay trái và dạng tay phải của một phân tử có thể là hai chất tác dụng khác nhau. Một chương trình đọc bỏ qua dấu ấy thì biến hai dòng thành một.
:::

::: hint exr:gph-two-faults
Hãy tính xem một phân tử mất bao nhiêu hydrogen khi bạn khép một vòng trong nó. Bạn nối hai nguyên tử nào thì có quan trọng không?
:::

::: answer exr:gph-two-faults
(a) Cả hai lần đều là $\ce{C10H14O}$. (d) `CC(C)Cc1ccc(C(C)C(=O)O)cc1`.
:::

::: solution exr:gph-two-faults
(a) `CC1=CCC(CC1=O)C(C)=C` là carvone, $\ce{C10H14O}$. `CC1=CCC(CC=O)C(C)=C1` khép một vòng khác và có cùng công thức.

(b) Mỗi vòng bạn khép lại lấy đi hai hydrogen, dù vòng ấy ở đâu. Vậy công thức cho biết *có* thiếu một vòng, và không bao giờ cho biết thiếu *ở đâu*. Chỗ đúng thì lấy từ một hình vẽ, từ một cái tên có các con số, hoặc từ một dòng thứ hai của nguồn khác.

(c) Chẳng hạn sau chữ `C` đầu tiên, trong mạch giữa nhánh và vòng, hoặc trong mạch giữa vòng và nhóm acid. Mỗi chữ `C` đặt thêm vào mạch thì thêm $\ce{CH2}$.

(d) Carbon bên cạnh nhóm acid mang nhóm methyl: `CC(C)Cc1ccc(C(C)C(=O)O)cc1`. Công thức là $\ce{C13H18O2}$.

(e) Thứ nhất, đọc từng dòng và gom các thông báo lại. Thứ hai, so công thức tính được với công thức trong tệp. Thứ ba, lấy một tệp thứ hai từ nguồn khác, tìm những tên giống nhau, và so các đồ thị bằng các lượt của @alg:gph-refine. Còn lại là những lỗi mà cả hai nguồn đã chép từ cùng một chỗ, và những cặp mà các lượt không tách được. Lỗi về tay trái và tay phải cũng còn lại, vì đồ thị của ta không ghi điều đó.
:::

::: hint exr:gph-twenty-orders
Với (c), hãy nghĩ đến hai cái áo mang cùng một nhãn và hai cái móc mang nhãn ấy. Có mấy cách treo? Rồi làm thế cho mười cặp, hết cặp này đến cặp kia.
:::

::: answer exr:gph-twenty-orders
(a) Khoảng $2{,}4 \times 10^{18}$. (b) Khoảng 77 năm. (c) 1024. (d) Khoảng 8 triệu; nhiều nhãn khác nhau.
:::

::: solution exr:gph-twenty-orders
(a) $10! = 3{,}6 \times 10^6$. Các cặp $11 \times 20$, $12 \times 19$, $13 \times 18$, $14 \times 17$ và $15 \times 16$ nằm từ 220 đến 240, nên lấy 230 cho mỗi cặp. $230^5 \approx 6{,}4 \times 10^{11}$. Tích vào khoảng $2{,}3 \times 10^{18}$, còn con số chính xác là $2{,}43 \times 10^{18}$.

(b) $2{,}4 \times 10^{18} / 10^9 = 2{,}4 \times 10^9$ giây. Một năm có $3{,}2 \times 10^7$ giây. Vậy cần khoảng 77 năm.

(c) Hai nguyên tử mang cùng một nhãn thì ghép được theo hai cách, và chuyện đó xảy ra mười lần: $2^{10} = 1024$.

(d) Bốn nguyên tử mang cùng một nhãn thì ghép được theo $4 \times 3 \times 2 \times 1 = 24$ cách, và $24^5$ vào khoảng 8 triệu. Cả hai trường hợp đều có 20 nguyên tử. Điều giúp được là có nhiều nhãn khác nhau. Các lượt tính số có ích ở chính chỗ ấy.
:::
