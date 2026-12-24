---
title: Góc lên tiếng
source: content/A2-structure-determination-by-spectroscopy/08-talking-neighbours/04-the-angle-speaks.md
source_hash: 678a02f7
translator: agent:vi-2026-12
reviewed_by: ""
---

## Ba liên kết và một góc {#sec:cpl-angle}

Nhóm ethyl có bước 7,5 Hz. Hai hydrogen ở hai phía đối diện của liên kết đôi trong linalool có 17,4 Hz. Trong cả hai trường hợp, tin đi qua ba liên kết, H-C-C-H. Vì sao bước sau lớn hơn gấp đôi?

Hãy nhìn dọc theo liên kết ở giữa, như bạn đã làm với ethane (@sec:trn-ethane). Liên kết C-H thứ nhất chỉ về một hướng, liên kết thứ hai chỉ về một hướng khác. Giữa chúng là góc nhị diện $\varphi$. Trong nhóm ethyl, góc này thay đổi suốt. Ở liên kết đôi, nó bị giữ ở 180° hoặc ở 0°.

Tin đi từ cặp electron của liên kết C-H thứ nhất sang cặp electron của liên kết thứ hai. Việc này trôi chảy nhất khi hai liên kết nằm trong *cùng một mặt phẳng*, ở cùng phía hoặc ở hai phía đối diện. Khi liên kết thứ hai đứng vuông góc với liên kết thứ nhất, gần như không có gì sang được. Vậy $J$ lớn ở gần 0°, giảm xuống gần như không còn gì ở gần 90°, rồi lại tăng cho đến 180°.

Năm 1959, Martin Karplus đã tính bước của những cặp như vậy, mỗi lần với một số ít electron [@karplus1959]. Chúng tôi chỉ đọc phần tóm tắt bài báo của ông. Đường cong của bước theo góc mang tên ông [@wikipediakarplus2026]. Nhà hoá học dùng một đường cong có ba con số, được chỉnh cho khớp với các bước đo được:

::: definition def:cpl-karplus-curve (Đường cong Karplus) {lean="none: một đường cong được chỉnh cho khớp"}
**Đường cong Karplus** cho bước $J$ giữa hai hydrogen trên hai nguyên tử carbon cạnh nhau, theo góc nhị diện $\varphi$ giữa hai liên kết của chúng:
$$ J(\varphi) = A\cos^2\varphi + B\cos\varphi + C . $$ {#eq:cpl-karplus}
Các số $A$, $B$ và $C$ tuỳ vào những nguyên tử khác trên hai nguyên tử carbon.
:::

Trong sách này chúng tôi dùng $A = 7{,}76$, $B = -1{,}10$ và $C = 1{,}40$ Hz. Một nhóm ở Jena đã dùng các giá trị này cho vòng của các loại đường [@koth2006]. Đừng xem chúng là hằng số của tự nhiên. Một bộ khác mà bạn hay gặp là 12, −1 và 2 Hz, được chỉnh theo ethane và họ hàng của nó [@wikipediakarplus2026]. @fig:cpl-karplus có cả hai.

::: figure fig:cpl-karplus {fig=a2-08-karplus-curve width=1}
Hai đường cong Karplus với các con số của hai nguồn. Hình dạng giống nhau, còn chiều cao thì không. Các dấu trên đường dưới là những góc trong dạng ghế. Tính từ @eq:cpl-karplus.
:::

::: example ex:cpl-karplus (Bốn góc và một số trung bình)
*Với 7,76; −1,10 và 1,40.*

- Ở 0°, cosin bằng 1, và $J = 7{,}76 - 1{,}10 + 1{,}40 = 8{,}1$ Hz.
- Ở 60°, cosin bằng 0,5, và $J = 1{,}94 - 0{,}55 + 1{,}40 = 2{,}8$ Hz.
- Ở 90°, cosin bằng 0, và $J = 1{,}4$ Hz.
- Ở 180°, cosin bằng −1, và $J = 7{,}76 + 1{,}10 + 1{,}40 = 10{,}3$ Hz.

*Một nhóm quay.* Trong nhóm ethyl, $\ce{CH3}$ quay từ dạng xen kẽ này sang dạng xen kẽ kế tiếp, hàng tỉ lần trong một giây. Phổ chỉ thấy số trung bình. Một hydrogen của $\ce{CH2}$ có các góc 60°, 180° và 60° với ba hydrogen của $\ce{CH3}$. Vậy trung bình là $(2{,}8 + 10{,}3 + 2{,}8)/3 = 5{,}3$ Hz.

*So với phép đo.* Nhóm ethyl của @ex:cpl-ethyl có 7,5 Hz. Con số này lớn hơn 5,3 nhiều. Hãy lấy bộ số kia: 4,5; 15 và 4,5 Hz, trung bình là 8,0 Hz. Giá trị đo được nằm giữa hai số ấy. Vậy *hình dạng* của đường cong giúp được bạn, còn *các con số* của nó chỉ tốt đến mức phân tử của bạn giống những phân tử đã dùng để chỉnh.
:::

Hãy tự quay liên kết trong @fig:cpl-angle-turner, và xem con số thay đổi nhanh ở những góc nào.

::: figure fig:cpl-angle-turner {fig=a2-08-angle-turner width=1 interactive=angle-turner}
Hai liên kết C-H, nhìn dọc theo liên kết C-C, và bước ứng với góc ấy. Trang này có bốn góc. Trên màn hình, bạn quay carbon phía trước. Tính với 7,76; −1,10 và 1,40 Hz.
:::

## Một bước là một manh mối về góc {#sec:cpl-backwards}

Bây giờ hãy đọc đường cong theo chiều ngược lại. Có người đo được 10 Hz. Trên đường dưới, chỉ những góc trên 170° mới cho nhiều như vậy. Trên đường trên, các góc gần 31° và 141° cũng cho như vậy. Vậy đó là góc nào? Hai liên kết C-H trong một mạch phần lớn đứng xen kẽ, ở 60° hoặc ở 180°. Với 60°, hai đường cong cho 2,8 và 4,5 Hz, nhỏ hơn quá nhiều. Vậy 10 Hz loại dạng 60° trên cả hai đường cong, còn dạng có hai liên kết đối nhau vẫn ở lại danh sách. Bước 2 Hz gạch bỏ mọi góc gần 0° và gần 180°, cũng trên cả hai đường cong.

Còn nếu có người đo được 5,3 Hz? Đường dưới có hai góc cho số này, gần 38° và gần 130°. Và có câu trả lời thứ ba: một liên kết quay tự do có trung bình đúng bằng bước ấy. Đường cong không phân xử được giữa ba câu trả lời. Một bước ở khoảng giữa cho bạn biết rất ít. Những bước lớn và những bước nhỏ cho biết nhiều hơn.

## Trong dạng ghế {#sec:cpl-chair}

Những vòng như vòng cyclohexane ngồi ở dạng ghế (Tập O1, Chương 5). Mỗi nguyên tử carbon có một liên kết đứng thẳng, là liên kết trục, và một liên kết chỉ ra ngoài, là liên kết biên. Hãy nhìn dọc theo một liên kết C-C của vòng (@fig:cpl-chair).

- Hai láng giềng đều ở vị trí *trục* đứng ở hai phía đối nhau, vào khoảng 180°. Bước lớn.
- Một láng giềng *trục* và một láng giềng *biên* ở khoảng 60°. Bước nhỏ.
- Hai láng giềng đều ở vị trí *biên* cũng ở khoảng 60°. Bước nhỏ.

::: figure fig:cpl-chair {fig=a2-08-chair-couplings width=1}
Láng giềng trên dạng ghế. Bên trái, hai hydrogen trục ở hai phía đối nhau, khoảng 180°. Bên phải, một hydrogen biên và một hydrogen trục, khoảng 60°. Các con số là của glucose.
:::

Glucose trong nước là một phép thử đẹp. Vòng của nó có hai dạng, chỉ khác nhau ở một nguyên tử carbon, nguyên tử thứ nhất. Trong dạng beta, hydrogen ở đó là hydrogen trục, và hydrogen của carbon kế tiếp cũng vậy. Trong dạng alpha, hydrogen thứ nhất ở vị trí biên. Bản ghi 15 của BMRB có cả hai trong một ống. Trong đường cong đo được, một vạch đôi đứng ở 4,64 ppm với bước 7,9 Hz, và vạch đôi kia ở 5,22 ppm với 3,75 Hz [@bmrb2026]. Bước lớn thuộc về cặp trục với trục, bước nhỏ thuộc về cặp kia. Một cái com-pa cho bạn biết mình có dạng nào của đường.

Nhưng hãy nhìn cả các con số nữa. Đường cong của ta nói 10,3 và 2,8 Hz, còn tự nhiên nói 7,9 và 3,75. Các nguyên tử oxygen ở carbon thứ nhất làm bước thay đổi. Nói "lớn hay nhỏ" thì chắc chắn. Nói "góc này là 148 độ" thì không.

## Mười sáu héc {#sec:cpl-sixteen}

Ở liên kết đôi, góc chỉ có hai giá trị. Hai hydrogen ở cùng phía là *cis*, với 0°. Ở hai phía đối diện là *trans*, với 180°. Các con số của đường cong không dùng được ở đây, vì liên kết ngắn hơn, các góc rộng hơn, và có thêm một cặp electron thứ hai. Mọi bước đều lớn hơn. Nhưng thứ tự vẫn như trước: *trans lớn hơn cis*. Phần tóm tắt bài báo của Karplus nói như vậy cho hydrogen và cho fluorine [@karplus1959].

::: example ex:cpl-sixteen (Phía nào?)
Acid 4-coumaric có trong nhiều loài cây. Hai hydrogen ngồi trên liên kết đôi của nó, và mỗi hydrogen cho một vạch đôi. *Danh sách, ở 500 MHz:* 7,513 và 7,481 ppm, rồi 6,306 và 6,274 ppm [@bmrb2026].

*Bước.* $(6{,}306 - 6{,}274) \times 500 = 16{,}0$ Hz, và $(7{,}513 - 7{,}481) \times 500 = 16{,}0$ Hz. Hai tín hiệu là bạn cặp.

*So sánh.*

| Liên kết đôi | cis | trans |
| --- | ---: | ---: |
| linalool, $\ce{-CH=CH2}$ [@bmrb2026] | 10,8 | 17,4 |
| acid 4-coumaric, do [@acostaortiz2024] dẫn lại | 12,8 | 15,9 |
| một amide của acid này [@acostaortiz2024] | 12,9 | 15,4 |

*Ta nói gì.* 16,0 Hz khớp với dạng trans và loại dạng cis. Không độ chuyển dịch nào cho bạn manh mối này một cách chắc chắn như vậy.
:::

::: figure fig:cpl-trans-sixteen {fig=a2-08-trans-is-sixteen width=1}
Phía trên, liên kết đôi của acid 4-coumaric, đo được. Phía dưới, anh em sinh đôi cis của nó, tính từ hai độ chuyển dịch và một bước 12,8 Hz mà [@acostaortiz2024] dẫn lại từ một bài báo cũ hơn. Dạng cis có các vạch đôi hẹp hơn. Số đo: bản ghi 591 của BMRB, do Francisca Jofre, Mark Anderson và John Markley làm, 500 MHz, trong DMSO [@bmrb2026]; chúng tôi cắt lấy hai đoạn.
:::

Cách này cần *hai* hydrogen ở liên kết đôi, mỗi carbon một hydrogen. Nếu một trong hai nguyên tử carbon không có hydrogen nào thì không có cặp và không có bước. Khi ấy manh mối này im lặng, và bạn cần một manh mối khác.

::: check chk:cpl-cis-trans
@fig:cpl-check-cis-trans có tín hiệu của hai liên kết đôi, P và Q.

1. Đo bước của mỗi cặp. Cặp nào là trans?
2. Một chất thứ ba không có hydrogen trên một trong hai nguyên tử carbon của liên kết đôi. Phép thử này nói gì về nó?
3. Hai hydrogen trên hai nguyên tử carbon cạnh nhau của một vòng cho bước 10 Hz. Trong ba cách đứng trên dạng ghế, chúng có thể đứng theo cách nào?
:::

::: figure fig:cpl-check-cis-trans {fig=a2-08-check-cis-trans width=1}
Cho bài tự kiểm tra. Hai cặp vạch đôi với chỗ của chúng tính bằng héc. Tự đặt cho trang này.
:::
