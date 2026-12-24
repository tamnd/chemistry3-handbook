---
title: Qua hai và ba liên kết
source: content/A2-structure-determination-by-spectroscopy/10-map-of-the-crime/03-over-two-and-three-bonds.md
source_hash: b6315608
translator: agent:vi-2026-12
reviewed_by: ""
---

## Bức tường có một ô cửa sổ {#sec:crs-hmbc}

COSY dừng lại ở một nguyên tử carbon không có hydrogen. HSQC thậm chí không thấy nó. Mà chính những nguyên tử carbon ấy là các mối nối: một C=O, một C-OH, nguyên tử carbon của một vòng có mang một nhóm. Ta cần một tấm bản đồ nhìn xuyên qua bức tường.

Mẹo là chờ lâu hơn. Trong HSQC, tín hiệu đi sang nhờ tương tác lớn qua một liên kết. Giữa một hydrogen và một nguyên tử carbon ở xa hơn cũng có tương tác, nhưng nó nhỏ: vài héc chứ không phải 120 đến 170. Nếu máy chờ lâu gấp khoảng hai mươi lần, những tương tác nhỏ này có đủ thời gian để tác dụng.

::: definition def:crs-hmbc (Bản đồ HMBC) {lean="none: tên gọi của một hình đo được, không phải một mệnh đề"}
Một bản đồ **HMBC** có độ chuyển dịch của proton theo chiều ngang và độ chuyển dịch của carbon theo chiều dọc. Phần lớn các đốm của nó nối một hydrogen với một nguyên tử carbon cách đó hai hoặc ba liên kết. Tấm bản đồ không nói là hai hay ba.
:::

Tên dài là *heteronuclear multiple bond correlation*, và Ad Bax cùng Michael Summers công bố thí nghiệm này năm 1986 [@bax1986].

Hãy đếm các liên kết từ hydrogen, đừng đếm từ nguyên tử carbon của nó. Liên kết H-C là liên kết thứ nhất. Vậy "hai liên kết" là nguyên tử carbon kế bên, còn "ba liên kết" là nguyên tử carbon sau đó, hoặc nguyên tử carbon ở phía sau một nguyên tử oxygen.

::: figure fig:crs-two-and-three {fig=a2-10-two-and-three-bonds width=1 interactive=reach-slider}
Tầm với của một nhóm $\ce{CH3}$ trong linalool. Nguyên tử carbon của chính nó cách một liên kết và thuộc về HSQC. Nguyên tử kế tiếp cách hai liên kết, và hai nguyên tử nữa, A và F, cách ba liên kết. Trong bản web, bạn tăng được số liên kết.
:::

Với COSY, C-OH của linalool là một bức tường. Với HMBC, đó là chỗ tốt nhất trong phân tử, vì mọi thứ chung quanh đều thấy được nó.

::: figure fig:crs-over-the-wall {fig=a2-10-hmbc-over-the-wall width=1}
Dải của bản đồ HMBC đo được, bên dưới $\ce{CH3}$ ở 1,28 ppm. Có ba đốm cao: một đốm cho chính C-OH và hai đốm cho những gì gắn ở các phía khác của nó. Số đo: bản ghi 1138 của BMRB, do M. Nesterova, L. Clos, C. Stancic, M. Anderson và J. Markley làm, 500 MHz, trong CDCl₃; chúng tôi vẽ dải này từ tệp số liệu thô.
:::

Hãy xem chỉ một dải này làm được gì. Tín hiệu proton i không có cái lược nào và không có bạn cặp nào. Trong danh sách proton, nó là vạch chán nhất. Bây giờ nó có ba đốm, ở E, F và A. Khi một $\ce{CH3}$ ngồi trên một nguyên tử carbon, nguyên tử carbon ấy cách hai liên kết, và mọi láng giềng khác của nguyên tử ấy cách ba liên kết. Vậy E, A và F khớp với nhau ngay: E là tâm, còn A, F và $\ce{CH3}$ đứng chung quanh. Láng giềng thứ tư là OH.

Vì vậy những người giải cấu trúc rất thích một $\ce{CH3}$. Nó cao, vì ba hydrogen cùng lên tiếng, và nó không có cái lược nào làm tín hiệu trải rộng ra.

## Cả tấm bản đồ {#sec:crs-hmbc-linalool}

::: figure fig:crs-hmbc-linalool {fig=a2-10-hmbc-linalool width=1}
Bản đồ HMBC của linalool. Hãy đi theo hàng của E ở 73,5: sáu proton khác nhau thấy nguyên tử carbon mang OH. Số đo: bản ghi 1138 của BMRB, do M. Nesterova, L. Clos, C. Stancic, M. Anderson và J. Markley làm, 500 MHz, trong CDCl₃; chúng tôi vẽ các đường từ tệp số liệu thô.
:::

Bản ghi cũng không có danh sách cho tấm bản đồ này. Vì vậy chúng tôi đi qua tệp số liệu thô và ghi chiều cao của mỗi đốm, tính theo đơn vị nhiễu. Một đốm có chiều cao 20 thì cao gấp hai mươi lần đám cỏ chung quanh. Đây là những gì chúng tôi tìm được cho các proton mà ta cần:

| Proton | Các đốm mạnh, với chiều cao | Các đốm yếu hơn |
| --- | --- | --- |
| a, 5,91 | E 632 | G 148, F 98 |
| b, 5,22 | E 551, A 429 | G 60, F 55 |
| c, 5,12 | J 218, H 211 | I 97, F 59 |
| d, 5,07 | E 429 | A 63, G 59, F 50 |
| e, 2,03 | C 202, B 178, F 171 | E 71 |
| h, 1,57 | G khoảng 380, E 320, I 277, A 220, C 209 | |
| f, 1,69 | B 2728, C 2522, J 1907 | F 172, I 26 |
| g, 1,61 | B 2922, C 2618, H 2284 | F 120, I 87 |
| i, 1,28 | E 5730, F 5555, A 5308 | D 259, I 223 |

Đừng đọc chiều cao như một khoảng cách. Ba hydrogen của một $\ce{CH3}$ cho một tín hiệu sắc nét và cao, và cho những đốm cao. Hydrogen duy nhất của a trải tín hiệu ra bốn cái răng. Chiều cao nói rằng bạn tin một đốm dễ đến đâu, chứ không nói hai nguyên tử gần nhau đến đâu.

::: example ex:crs-jump ($\ce{OCH3}$ ở trên nguyên tử carbon nào của vòng?)
Vanillin có một vòng mang một CHO, một OH và một $\ce{OCH3}$. $\ce{OCH3}$ là một vạch đơn ở 3,84 ppm. COSY không có gì để nói về nó, vì hydrogen gần nhất ở phía bên kia một nguyên tử oxygen và một nguyên tử carbon. HMBC nói gì?

Dải bên dưới 3,84 có một đốm cao, ở 148,2 ppm, với chiều cao 2824. Đường đi là H đến C, C đến O, O đến C của vòng: ba liên kết. Vậy $\ce{OCH3}$ ngồi trên nguyên tử carbon ở 148,2. Vạch ở 153,0 trông cũng giống như thế, nhưng chỗ ấy bị loại, vì nguyên tử carbon mang nhóm này phải là nguyên tử có đốm. Nó mang OH.

Có một đốm thứ hai ở 110,7, với chiều cao 44. Nó bằng một phần sáu mươi đốm thứ nhất, và nó cách bốn liên kết. Ở @sec:crs-four-bonds bạn sẽ thấy một đốm như vậy đáng giá bao nhiêu.

Các con số lấy từ bản ghi 597 của BMRB, do F. Jofre, M. Anderson và J. Markley làm, 500 MHz, trong DMSO [@bmrb2026]. @lab:crs-vanillin-hmbc dùng cả tấm bản đồ.
:::

| Bản đồ | Ngang | Dọc | Một đốm nối | Qua |
| --- | --- | --- | --- | --- |
| COSY | H | H | hai hydrogen tương tác với nhau | hai hoặc ba liên kết, thỉnh thoảng bốn |
| HSQC | H | C | một hydrogen và nguyên tử carbon của chính nó | một liên kết |
| HMBC | H | C | một hydrogen và một nguyên tử carbon ở gần nó | hai hoặc ba liên kết, thỉnh thoảng bốn |

::: figure fig:crs-check-hmbc {fig=a2-10-check-hmbc width=1}
Cho câu hỏi bên dưới: ethyl propanoate, có số ở các nguyên tử carbon.
:::

::: check chk:crs-hmbc
Hãy nhìn @fig:crs-check-hmbc.

1. Các hydrogen trên C4 là một $\ce{OCH2}$. Qua hai và qua ba liên kết, chúng với tới những nguyên tử carbon nào?
2. Những hydrogen nào với tới C=O?
3. Một trong các đốm này đi qua nguyên tử oxygen. Đốm nào? Nó cho bạn biết điều gì mà một bản đồ COSY không thể cho biết?
:::
