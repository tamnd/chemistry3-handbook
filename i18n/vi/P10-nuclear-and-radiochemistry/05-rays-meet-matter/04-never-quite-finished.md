---
title: Không bao giờ hết hẳn
source: content/P10-nuclear-and-radiochemistry/05-rays-meet-matter/04-never-quite-finished.md
source_hash: 41e05b01
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy phóng một trăm photon 662 keV vào nước, tất cả theo cùng một đường. Sau một xentimét, 8 photon đã mất. Sau xentimét thứ hai thì mất thêm 8 nữa, bạn sẽ nói thế, và đến xentimét thứ mười ba thì chẳng còn photon nào. Hãy thử xem, và ở xentimét thứ mười ba bạn vẫn thấy 36. *Một photon không biết mình đã đi được bao xa.*

## Trò xổ số tính bằng xentimét {#sec:rys-lottery}

Một hạt nhân không có tuổi (@sec:dec-no-age). Nó phân rã trong giây tới với một xác suất cố định, và những gì có trước đó đều không quan trọng. Từ một câu ấy mà ra cả định luật phân rã (@law:clk-exponential). Một photon trong nước cũng ở vào cảnh ấy. Nó không có nhiên liệu nào cạn dần, cũng không có vết thương nào nặng thêm. Trong mỗi lớp mỏng nó có cùng một xác suất nhỏ để gặp kết cục của mình, và cho đến lúc ấy thì chưa có gì xảy ra với nó cả.

Vậy hãy lấy định luật và đổi một chữ cái. Vào chỗ của giây là xentimét.

::: law law:rys-attenuation (Một chùm tia sau một lớp chắn) {lean="none: định luật mũ của phân rã với độ sâu thay cho thời gian"}
Trong một chùm hẹp gồm các photon cùng một năng lượng, mỗi giây có $I_0$ photon, số photon đi qua một lớp dày $x$ mà không gặp biến cố nào là
$$ I = I_0\,e^{-\mu x} = I_0\,e^{-(\mu/\rho)\,\rho x} . $$ {#eq:rys-attenuation}
$\mu$ là *hệ số suy giảm*, tức là xác suất có một biến cố trên mỗi xentimét trong một lớp mỏng. $\rho$ là khối lượng riêng. $\mu/\rho$ thuộc về nguyên tố và về năng lượng của photon, và nó không hỏi vật liệu là bột, là chất lỏng hay là một khối đặc.
:::

::: proof
Hãy cắt lớp ấy thành $n$ lớp mỏng, mỗi lớp dày $x/n$. Trong mỗi lớp, xác suất có một biến cố là $\mu x/n$, và xác suất để đi qua là $1-\mu x/n$. Photon phải qua hết các lớp, nên xác suất của nó là $(1-\mu x/n)^n$. Với các lớp mỗi lúc một mỏng hơn, biểu thức này thành $e^{-\mu x}$.
:::

Bạn biết định luật này từ nước màu. Ở đó, một cốc phẩm màu lấy đi một phần ánh sáng, và cốc thứ hai lấy đi cùng một phần của chỗ còn lại (@law:bee-beer-lambert). Đó cũng là trò xổ số ấy với các photon có năng lượng khác. Còn vì sao ta viết $\mu/\rho$ rồi lại viết một khối lượng riêng theo sau? Vì lí do ở @sec:rys-straight-on. Một gam đón chùm tia với cùng số electron, dù nó được trải rộng ra hay nén chặt lại.

## Lớp làm giảm một nửa {#sec:rys-half-layer}

::: definition def:rys-half-value-layer (Bề dày giảm một nửa) {lean="none: một định nghĩa"}
**Bề dày giảm một nửa** $d_{1/2}$ là bề dày của một vật liệu cho một nửa chùm hẹp đi qua. Nó bằng
$$ d_{1/2} = \frac{\ln 2}{\mu} . $$ {#eq:rys-half-layer}
:::

Chúng tôi gọi tắt là *lớp giảm nửa*. Đó là chu kì bán rã của photon, đo bằng thước kẻ. @fig:rys-hundred cho thấy một trăm photon ở bốn lớp giảm nửa đầu tiên của chúng.

::: figure fig:rys-hundred {fig=p10-05-photons-in-layers width=1 interactive=rys-photons-in-layers}
Một trăm photon trước bốn lớp, mỗi lớp dày đúng một lớp giảm nửa. Sự ngẫu nhiên đã quyết định cho từng photon, trong một mô hình có số khởi đầu cố định. Bạn chờ đợi 50, 25, 12 hoặc 13 và 6 photon sau các lớp, và sự ngẫu nhiên cho những con số gần như thế.
:::

::: figure fig:rys-half-layers {fig=p10-05-half-layers-of-two-materials width=1}
Lớp giảm nửa của nước và của chì với các photon có bốn năng lượng, trên một thang chia theo bậc mười. Tính từ Bảng E.
:::

| Photon từ | Năng lượng, keV | $\mu/\rho$, nước | lớp giảm nửa | $\mu/\rho$, chì | lớp giảm nửa |
| :-- | ---: | ---: | ---: | ---: | ---: |
| technetium-99m | 140,5 | 0,154 | 4,5 cm | 2,37 | 0,26 mm |
| một positron lúc kết thúc | 511 | 0,0960 | 7,2 cm | 0,156 | 3,9 mm |
| caesium-137 (xesi) | 661,7 | 0,0858 | 8,1 cm | 0,110 | 5,5 mm |
| kali-40 | 1461 | 0,0583 | 11,9 cm | 0,0530 | 11,5 mm |

Table: *Bảng E.* $\mu/\rho$ tính bằng cm²/g, từng giá trị tra từ cơ sở dữ liệu của Viện Tiêu chuẩn và Công nghệ Quốc gia của Mỹ [@nistxcom2026], và các lớp giảm nửa với nước 1,00 g/cm³ và chì 11,35 g/cm³ [@hubbell2004].

Hãy đọc bảng từ trên xuống. Một photon có nhiều năng lượng hơn thì đi xa hơn, trong cả hai vật liệu. Bây giờ hãy đọc từ trái sang phải. Với photon của kali, một gam nước và một gam chì làm được gần như nhau. Với photon của technetium, một gam chì làm được gấp mười lăm lần. @sec:rys-who-rules sẽ nói vì sao.

::: example ex:rys-ten-centimetres (Qua mười xentimét nước)
*Câu hỏi.* Phần nào của một chùm hẹp 140,5 keV qua được 10 cm nước, và phần nào của một chùm 511 keV qua được 20 cm?

*Cách làm.* Với chùm thứ nhất, $\mu x = 0{,}154\times1{,}00\times10 = 1{,}54$, và $e^{-1{,}54} = 0{,}21$. Với chùm thứ hai, $\mu x = 0{,}0960\times20 = 1{,}92$, và $e^{-1{,}92} = 0{,}15$.

*Kiểm tra.* Hãy đếm các lớp giảm nửa. Mười xentimét là $10/4{,}5 = 2{,}2$ lớp, và $0{,}5^{2{,}2} = 0{,}22$. Hai mươi xentimét là $20/7{,}2 = 2{,}8$ lớp, và $0{,}5^{2{,}8} = 0{,}14$. Những chênh lệch nhỏ là do làm tròn.

*Điều đó nghĩa là gì.* Đây chính là câu hỏi ở trang đầu. *Khoảng một phần năm.* Cơ thể phần lớn là nước, nên một bức ảnh chụp từ bên trong được dựng bằng số ít photon đã ra ngoài như thể chẳng có gì xảy ra. Thế là đủ. Nếu bạn đoán "không còn gì" thì bạn đã nghĩ đến hạt alpha.
:::

::: example ex:rys-lead (Sau một xentimét chì, và sau năm xentimét)
*Câu hỏi.* Bao nhiêu photon 662 keV của caesium-137 qua được 1 cm chì, và bao nhiêu qua được 5 cm?

*Cách làm.* $\mu = 0{,}110\ \mathrm{cm^2/g}\times\qty{11.35}{g/cm^3} = 1{,}25$ trên mỗi xentimét. Sau một xentimét còn $e^{-1{,}25} = 0{,}29$ của chúng. Sau năm xentimét còn $0{,}29^5 = 0{,}0019$, tức là 0,19 phần trăm.

*Kiểm tra.* Năm xentimét là $50/5{,}5 = 9{,}1$ lớp giảm nửa, và $0{,}5^{9{,}1} = 0{,}0018$.

*Điều đó nghĩa là gì.* Năm xentimét chì chặn 99,8 phần trăm. Hai phần nghìn vẫn đi qua, và không bề dày nào làm cho con số này bằng không.
:::

## Bức tường hay trò xổ số {#sec:rys-wall-or-lottery}

::: figure fig:rys-wall {fig=p10-05-wall-or-lottery width=1 interactive=rys-wall-or-lottery}
Số hạt còn lại ở từng độ sâu trong nước, với hạt alpha 5,49 MeV và với photon 662 keV. Hai thang khác nhau: một bên là micrômét, bên kia là xentimét.
:::

Cả hai đường cong của @fig:rys-wall đều bắt đầu ở một trăm phần trăm. Đường thứ nhất giữ nguyên ở đó rồi rơi thẳng xuống như mép bàn. Với hạt alpha, từ *quãng chạy* có nghĩa: quá chỗ ấy thì không còn gì. Đường thứ hai bắt đầu giảm ngay lập tức và không bao giờ chạm đất. Sau mười lớp giảm nửa còn một phần nghìn, sau hai mươi lớp còn một phần triệu. Giữa "một phần triệu" và "không còn gì" có một khác biệt, và đó là khác biệt giữa một câu trung thực về một lớp chắn và một câu nghe cho yên lòng.

:::: misconception mis:rys-thick-enough (Sau lớp chì đủ dày thì không còn gì đi qua)
*"Bức tường đủ dày rồi, nên phía sau nó con số bằng không."*

::: figure fig:rys-thick-enough {fig=p10-05-error-thick-enough width=1}
Hai tấm biển sau cùng một bức tường dày mười lớp giảm nửa. Chỉ tấm dưới nói đúng.
:::

Đây là ý nghĩ về một bức tường và một quả bóng. Với alpha thì nó đúng (@sec:rys-wall-or-lottery). Với photon, hãy hỏi *phần nào* đi qua, rồi hỏi *ít như thế thì có đáng kể không*. Nếu nền mang đến một trăm số đếm trong cùng thời gian, thì thêm một số đếm nữa sẽ chìm mất trong đó. Đó là một lí do tốt để không xây thêm. "Bằng không" thì chẳng phải là lí do.
::::

::: misconception mis:rys-strong-one (Cái gì chặn được kẻ mạnh thì chặn được kẻ yếu)
*"Giấy chặn được tia 5,49 MeV, vậy chắc chắn nó chặn được tia 0,66 MeV."* Năng lượng nói một tia *có* bao nhiêu. Nó không nói tia ấy *tiêu* nhanh đến đâu. Một hạt alpha trả khoảng 0,9 MeV cho xentimét không khí đầu tiên. Một photon 662 keV thì ở đó chỉ có xác suất 1 trên 11 000 để phải trả một khoản nào đó. Trước khi so sánh hai tia, trước hết hãy hỏi chúng có điện tích không (@sec:rys-and-the-photon).
:::

## Hẹp và rộng {#sec:rys-narrow-and-broad}

Trong @law:rys-attenuation có hai chỗ dễ đọc lướt qua: *hẹp* và *không gặp biến cố nào*. Một photon gặp biến cố không phải lúc nào cũng mất. Nhiều khi nó chỉ đổi hướng và mất một phần năng lượng, rồi bay tiếp (@fig:rys-narrow).

::: figure fig:rys-narrow {fig=p10-05-narrow-and-broad width=1}
Bên trái là một chùm hẹp. Photon bị hất sang bên thì đi trượt máy đếm. Bên phải là một chùm rộng. Cứ mỗi photon bị hất khỏi đường đi của nó thì có một photon khác bị hất vào đường ấy.
:::

Với chùm hẹp, nó rời khỏi đường thẳng và không bao giờ đến được máy đếm. Sau một bức tường rộng trong một chùm rộng, nó vẫn có thể ló ra ở phía sau, tại một chỗ khác, và trúng vào ai đó ở đấy. Chúng tôi đã cho chạy thử chuyện này trong một mô hình, với 60 000 photon 662 keV đi vào một tấm nước rộng:

| Nước | Không gặp biến cố nào | Tất cả những photon ló ra phía sau |
| ---: | ---: | ---: |
| một lớp giảm nửa, 8,1 cm | 50 phần trăm | 82 phần trăm |
| hai lớp, 16,2 cm | 25 phần trăm | 64 phần trăm |
| bốn lớp, 32,3 cm | 6 phần trăm | 33 phần trăm |

Table: Một mô hình ngẫu nhiên, với các photon bị tán xạ hoặc bị lấy mất như trong @sec:rys-one-takes-a-part.

*Sau bốn lớp giảm nửa, số photon nhiều gấp năm lần con số mà công thức nói.* Đó là những photon yếu hơn, năng lượng trung bình chưa bằng một nửa. Nhưng chúng có đó. Ai tính bức tường của một căn phòng bằng @law:rys-attenuation thì tính ra quá mỏng. Đây là một lí do, và không phải là lí do duy nhất, vì sao những lớp chắn thật là công việc của những người đã qua đào tạo với các bảng số đo được.

:::: check chk:rys-how-much
::: figure fig:rys-check-share {fig=p10-05-check-how-much-passes width=1}
Phần còn lại của một chùm hẹp sau một lớp chắn, với hai vật liệu. Thang đứng chia theo bậc mười.
:::

1. Hãy đọc cả hai lớp giảm nửa trong @fig:rys-check-share.
2. Một lớp vật liệu A phải dày bao nhiêu để một phần trăm đi qua?
3. Một lớp chắn cho 10 phần trăm đi qua. Bạn đặt thêm sau nó một lớp chắn y như thế. Bao nhiêu qua được cả hai?
4. Có người đo lớp giảm nửa trong một chùm rộng. Kết quả sẽ quá lớn hay quá nhỏ?
::::
