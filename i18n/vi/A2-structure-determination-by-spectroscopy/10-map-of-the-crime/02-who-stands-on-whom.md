---
title: Ai đứng trên ai?
source: content/A2-structure-determination-by-spectroscopy/10-map-of-the-crime/02-who-stands-on-whom.md
source_hash: 19ce692e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Hai trục khác nhau {#sec:crs-hsqc}

Danh sách carbon và danh sách proton được lấy từ cùng những phân tử, vậy mà chúng không nói chuyện với nhau. Vạch D và tín hiệu b: chúng có thuộc về nhau không? Đến giờ bạn ghép chúng bằng suy nghĩ, với các bảng. Bây giờ một cái máy làm được việc ấy.

Đặt phổ proton nằm ngang ở trên, như trước. Dọc bên cạnh thì đặt phổ *carbon*. Các proton nhận một cú đẩy và chuyển một phần tín hiệu của chúng cho một hạt nhân ¹³C. Hạt nhân này quay một lúc với tần số riêng rồi chuyển tín hiệu trở lại. Thời gian chờ để chuyển được chọn sao cho chỉ có tác dụng với một tương tác lớn, từ 120 Hz trở lên. Chỉ giữa một hydrogen và chính nguyên tử carbon mà nó ngồi trên đó mới có tương tác lớn như vậy. Mọi thứ ở xa hơn đều mất.

::: definition def:crs-hsqc (Bản đồ HSQC) {lean="none: tên gọi của một hình đo được, không phải một mệnh đề"}
Một bản đồ **HSQC** có độ chuyển dịch của proton theo chiều ngang và độ chuyển dịch của carbon theo chiều dọc. Một đốm đại diện cho một hydrogen và nguyên tử carbon mà nó liên kết. Hai nguyên tử ấy cách nhau một liên kết.
:::

Bốn chữ cái là viết tắt của một cái tên dài, *heteronuclear single quantum coherence*. Bạn chỉ cần nhớ: một liên kết.

Tấm bản đồ này không có đường chéo, vì hai trục khác nhau. Vậy đốm nào cũng có giá trị. Một đốm nói: "người này đứng trên người kia".

::: figure fig:crs-hsqc-explained {fig=a2-10-hsqc-explained width=1}
Cách đọc một bản đồ HSQC, với butan-2-one. Ba nguyên tử carbon có hydrogen, và có ba đốm. Nguyên tử carbon của C=O có một vạch và không có đốm nào. Tính từ các độ chuyển dịch.
:::

## Chín đốm {#sec:crs-hang}

@fig:crs-hsqc-linalool là tấm bản đồ đo được của linalool. Lần này bản ghi có một danh sách đốm, và chúng tôi dùng nó cho các con số.

::: figure fig:crs-hsqc-linalool {fig=a2-10-hsqc-linalool width=1}
Bản đồ HSQC của linalool với chín đốm. Hai đường nét đứt là hai vạch carbon không có gì đứng trên đó. Số đo: bản ghi 1138 của BMRB, do M. Nesterova, L. Clos, C. Stancic, M. Anderson và J. Markley làm, 500 MHz, trong CDCl₃; chúng tôi vẽ các đường từ tệp số liệu thô.
:::

::: example ex:crs-hang (Treo các proton lên nguyên tử carbon của chúng)
Hãy đổi chín đốm thành một bảng, và nói những nguyên tử carbon nào vẫn trống.

| Đốm, H/C | Proton | Carbon | Nó là gì |
| --- | --- | --- | --- |
| 5,91/144,79 | a, 1H | A | CH |
| 5,22/111,59 | b, 1H | D | một nửa của một $\ce{CH2}$ |
| 5,12/124,31 | c, 1H | C | CH |
| 5,07/111,66 | d, 1H | D | nửa kia |
| 2,03/22,80 | e, 2H | I | $\ce{CH2}$ |
| 1,69/25,71 | f, 3H | H | $\ce{CH3}$ |
| 1,61/17,74 | g, 3H | J | $\ce{CH3}$ |
| 1,57/41,81 | h, 2H | F | $\ce{CH2}$ |
| 1,28/27,86 | i, 3H | G | $\ce{CH3}$ |

B ở 132,01 và E ở 73,51 trống. Vậy B là nguyên tử carbon của liên kết đôi mang hai $\ce{CH3}$, và E là nguyên tử mang OH. Hydrogen của nhóm ấy ngồi trên oxygen chứ không trên carbon, nên nó không thể có đốm.

Các độ chuyển dịch của tấm bản đồ khác các số của danh sách carbon nhiều nhất khoảng 0,2 ppm. Các hàng của tấm bản đồ này cách nhau 0,16 ppm, nên một hiệu cỡ ấy không phải là mâu thuẫn.

Bên cạnh chín đốm, tấm bản đồ còn có ba dấu nhỏ: 1,28/18,4; 1,28/37,2 và 5,91/111,6, cao gấp 68, 54 và 25 lần nhiễu. Danh sách của bản ghi không có chúng, và chúng tôi không dùng chúng. Hai dấu đầu đứng đúng bên dưới tín hiệu cao i, và @sec:crs-strips kể những dấu như vậy có thể từ đâu ra.
:::

Bây giờ bụi rậm ở 1,6 ppm đã mở ra. Trong phổ proton, h nằm khuất một nửa dưới g, và trong COSY cả hai lẫn vào đám đông. Trên bản đồ HSQC, g đứng ở 17,74 và h ở 41,81, cách xa nhau. Trục thứ hai đã kéo chúng ra xa nhau, như khi ta nhìn từ bên cạnh hai người đứng người trước người sau.

*Hai đốm trên một hàng.* Hãy nhìn lại D. Một nguyên tử carbon, hai đốm, 5,22 và 5,07. Đó là dấu hiệu của một $\ce{CH2}$ có hai hydrogen khác nhau. Ở đầu một liên kết đôi, một hydrogen chỉ về phía hydrogen của láng giềng, và hydrogen kia chỉ ra xa nó.

::: figure fig:crs-two-spots {fig=a2-10-two-spots-one-carbon width=1}
Một mẩu cắt từ tấm bản đồ đo được, và đầu của phân tử ứng với nó. Hai hydrogen trên một nguyên tử carbon, ở hai chỗ khác nhau. Số đo: bản ghi 1138 của BMRB, do M. Nesterova, L. Clos, C. Stancic, M. Anderson và J. Markley làm, 500 MHz, trong CDCl₃; chúng tôi vẽ các đường từ tệp số liệu thô.
:::

Bản đồ HSQC cũng là chỗ bắt đầu tốt nhất cho mọi việc tiếp theo. Từ bây giờ, bạn có thể nói "proton a" và "carbon A" mà vẫn chỉ cùng một chỗ trong phân tử.

::: figure fig:crs-check-hsqc {fig=a2-10-check-hsqc width=1}
Cho câu hỏi bên dưới. Một bảng của bản đồ HSQC có hai chỗ trống. Các con số là tự đặt cho trang này.
:::

::: check chk:crs-hsqc
Một chất có công thức $\ce{C4H8O2}$ và bốn vạch carbon. @fig:crs-check-hsqc có các đốm trên bản đồ HSQC của nó.

1. Con số nào thuộc vào chỗ trống thứ nhất?
2. Vạch carbon ở 171,1 không có proton. Một đốm bị mất, hay đây là một manh mối?
3. Con số nào thuộc vào chỗ trống thứ hai, nếu chất này không có OH? Nếu có một OH thì bạn nhận ra bằng cách nào?
:::
