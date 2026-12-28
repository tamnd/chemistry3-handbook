---
title: Ion không qua được
source: content/P7-electrochemistry/08-walls-that-choose/02-the-ion-that-cannot-cross.md
source_hash: 6b3b3a2c
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy đặt một khối gel mềm vào nước mặn. Gel là một tấm lưới gồm những sợi dài, chứa đầy nước. Các sợi của khối gel này mang điện tích âm, và chúng buộc vào nhau nên không bơi đi được. Ion nhỏ thì ra vào tuỳ thích. Giữa gel và nước không có bức tường nào. Bạn có thể nghĩ là chẳng có gì ngăn cách hai bên. Thế nhưng sau một giờ, hai chỗ nước đã khác nhau, và giữa chúng có một điện áp.

## Hai quy tắc cãi nhau {#sec:wal-two-rules}

Gọi nồng độ của các điện tích trên sợi là $c_\mathrm{X}$, và cho mỗi điện tích số điện tích $z_\mathrm{X} = -1$. Bên ngoài là potassium chloride với nồng độ $c$.

*Quy tắc thứ nhất đến từ mục trước.* Bên trong trung hoà, trong chừng mực còn ai đếm được. Các điện tích âm của sợi cần bạn đồng hành. Vậy ở trong phải có nhiều $\ce{K+}$ hơn $\ce{Cl-}$, và hiệu của chúng là $c_\mathrm{X}$.

*Quy tắc thứ hai đến từ sự trộn lẫn.* Một ion đi đâu cũng được thì đi từ bên đông sang bên vắng thường xuyên hơn chiều ngược lại. Như thế nồng độ nào cũng sẽ bằng nhau ở trong và ở ngoài.

Cả hai không thể cùng đúng. Lối thoát là một điện áp. Vài $\ce{K+}$ rời gel nhiều hơn mức cần, như trong @ex:wal-count, và gel hơi âm. Điện áp này giữ $\ce{K+}$ lại trong gel và chặn $\ce{Cl-}$ ở ngoài. Nó tăng cho đến khi cả hai ion đều nghỉ.

::: figure fig:wal-gel-in-salt {fig=p7-08-gel-in-salt width=1}
Một khối gel có điện tích âm cố định, đặt trong nước mặn. Các sợi ở yên. Trong gel, ion potassium đông còn chloride hiếm, và tổng các điện tích bằng không ở cả hai bên. Số hạt là số chọn cho hình vẽ: 13 ion dương, 5 ion âm và 8 điện tích cố định trong gel, 8 và 8 ở bên ngoài.
:::

::: definition def:wal-donnan-equilibrium (Cân bằng Donnan) {lean="none: một định nghĩa"}
Hai dung dịch chạm nhau, và có ít nhất một ion không đi được từ bên này sang bên kia. Khi mọi ion *qua được* đều có cùng thế điện hoá ở hai bên, hai dung dịch ở trạng thái **cân bằng Donnan**. Điện áp giữa chúng là *thế Donnan*.
:::

Bức tường là một cách để giữ một ion ở yên tại chỗ. Tấm lưới bằng sợi là cách thứ hai, và một protein quá lớn so với lỗ của cái túi là cách thứ ba.

## Hai tích bằng nhau {#sec:wal-equal-products}

Bây giờ hãy theo dõi hai ion nhỏ. Cả hai đều qua được, và cả hai đều nghỉ. Vậy mỗi ion tự nó đã khớp với điện áp @eq:pot-balance-voltage. Hãy dùng kí hiệu ngắn
$$ u = \frac{F\,\Delta\varphi}{RT}, $$ {#eq:wal-u}
tức là điện áp đếm theo từng bước $RT/F$, 25,7 mV ở 25 °C. Khi đó
$$ c_{\ce{K}}^\mathrm{in} = c\,\mathrm{e}^{-u}, \qquad c_{\ce{Cl}}^\mathrm{in} = c\,\mathrm{e}^{u}. $$ {#eq:wal-two-ions}
Hãy nhìn các dấu. Nếu gel âm thì $u < 0$. Hàm mũ thứ nhất lớn hơn 1, hàm mũ thứ hai nhỏ hơn 1. Nhân hai cái với nhau, và điện áp biến mất:
$$ c_{\ce{K}}^\mathrm{in}\,c_{\ce{Cl}}^\mathrm{in} = c^2. $$ {#eq:wal-products}
*Tích của hai nồng độ ở bên trong và ở bên ngoài như nhau.*

::: figure fig:wal-products-are-equal {fig=p7-08-products-are-equal width=1}
Mọi cặp nồng độ có cùng tích với nước mặn ở ngoài, nơi mỗi loại có 0,1 mol/L. Các đường thẳng là những cặp trung hoà cùng với điện tích cố định. Gel nằm ở chỗ đường thẳng của nó gặp đường cong. Tính cho 25 °C.
:::

Hai điều kiện, hai nồng độ chưa biết. @fig:wal-products-are-equal giải bài toán bằng bút chì. Vài dòng dưới đây giải bằng chữ.

::: derivation der:wal-donnan (Điện áp của một khối gel) {lean="none: hai cân bằng và một tổng điện tích, với dung dịch loãng"}
*Điều cần tìm:* $\Delta\varphi$ và các nồng độ ở trong, từ $c$, $c_\mathrm{X}$ và $z_\mathrm{X}$.

*Bên trong trung hoà.* Tổng mọi điện tích bằng không:
$$ c_{\ce{K}}^\mathrm{in} - c_{\ce{Cl}}^\mathrm{in} + z_\mathrm{X}c_\mathrm{X} = 0. $$

*Đưa hai cân bằng vào*, @eq:wal-two-ions:
$$ c\,(\mathrm{e}^{u} - \mathrm{e}^{-u}) = z_\mathrm{X}c_\mathrm{X}. $$
Dấu ngoặc là $2\sinh u$, và đó chỉ là một cái tên cho hiệu này. Hàm làm ngược lại nó có tên là arsinh. Vậy $u = \operatorname{arsinh}(z_\mathrm{X}c_\mathrm{X}/2c)$, và
$$ \Delta\varphi = \frac{RT}{F}\,\operatorname{arsinh}\frac{z_\mathrm{X}c_\mathrm{X}}{2c}. $$ {#eq:wal-donnan}
Có $u$ rồi, bạn lấy cả hai nồng độ từ @eq:wal-two-ions.

*Ta đã giả thiết gì.* Các dung dịch loãng, nên nồng độ thay được cho hoạt độ. Mỗi ion của muối có một điện tích. Phần giữa của gel trung hoà: chỉ một lớp mỏng ở mép thì không.
:::

::: figure fig:wal-path-to-arsinh {fig=p7-08-path-to-arsinh width=1}
Con đường của phép suy luận: hai ion đang nghỉ và một tổng điện tích cho ra một điện áp và hai nồng độ.
:::

Nếu máy tính của bạn không có arsinh, hãy dùng $\operatorname{arsinh}x = \ln(x + \sqrt{x^2+1})$.

::: example ex:wal-donnan (Một khối gel trong hai chỗ nước)
Một khối gel có 0,10 mol/L điện tích âm cố định. Nó nằm trong potassium chloride 0,10 mol/L ở 25 °C, rồi trong dung dịch 0,010 mol/L. Hãy tìm điện áp và các ion bên trong.

*Chỗ nước thứ nhất.* $z_\mathrm{X}c_\mathrm{X}/2c = -0{,}50$, và $u = \operatorname{arsinh}(-0{,}50) = -0{,}481$. Vậy $\Delta\varphi = 25{,}69 \times (-0{,}481) = \qty{-12.4}{mV}$. Bên trong có $0{,}10\,\mathrm{e}^{0{,}481} = 0{,}162$ mol/L $\ce{K+}$ và $0{,}10\,\mathrm{e}^{-0{,}481} = 0{,}062$ mol/L $\ce{Cl-}$.

*Kiểm tra.* $0{,}162 - 0{,}062 = 0{,}100$, vậy là trung hoà. $0{,}162 \times 0{,}062 = 0{,}0100$, đúng bằng tích ở bên ngoài.

*Chỗ nước thứ hai.* $u = \operatorname{arsinh}(-5{,}0) = -2{,}312$, vậy $\Delta\varphi = \qty{-59.4}{mV}$. Bên trong có 0,101 mol/L $\ce{K+}$ và chỉ 0,00099 mol/L $\ce{Cl-}$.
:::

Cùng khối gel ấy mà ở chỗ nước loãng hơn có điện áp gấp năm lần. Nhiều người ngạc nhiên, vì "ít muối hơn" nghe như "ít tác dụng hơn". Nhưng cái đáng kể là tỉ số giữa điện tích cố định và muối. Nhiều muối thì che mất các sợi. Ít muối thì mỗi điện tích trên sợi chẳng còn mấy ai ngoài chính bạn đồng hành của nó.

::: figure fig:wal-donnan-dial {fig=p7-08-donnan-dial width=1 interactive=p7-donnan-dial}
Điện áp của một khối gel có 0,10 mol/L điện tích âm cố định, vẽ theo lượng muối ở ngoài. Khi nhiều muối, nó gần bằng không. Khi ít muối, nó theo một đường thẳng, 59 mV cho mỗi hệ số mười. Tính cho 25 °C.
:::

Hãy nhìn hai đầu của @fig:wal-donnan-dial. Bên trái, khi ít muối, gel cư xử như một bức tường chỉ cho $\ce{K+}$ qua, và điện áp theo @eq:pot-balance-voltage. Bên phải, nó chẳng chọn gì. Chỗ chuyển từ bên này sang bên kia nằm ở nơi $c$ và $c_\mathrm{X}$ cùng cỡ.

## Tấm màng cho điện tích dương qua {#sec:wal-exchange-sheet}

Hãy làm khối gel thành một tấm mỏng, dồn điện tích cố định lên đến 1 mol/L hoặc hơn, và đặt nó giữa hai chỗ nước. Đó là một màng trao đổi ion. Người ta dùng những tấm như vậy trong pin nhiên liệu và để lấy muối ra khỏi nước [@wikipediaionmembrane2026]. Một loại nổi tiếng, Nafion, có những sợi giống sợi của Teflon, với các nhóm $\ce{-SO3^-}$ trên các mạch bên [@wikipedianafion2026].

Khi hai bên là nước có 0,010 mol/L muối, một tấm có 1 mol/L điện tích cố định giữ 1,0 mol/L ion dương và 0,0001 mol/L ion âm. Cứ một ion âm thì có mười nghìn ion dương. Bây giờ hãy cho một dòng điện chạy qua. Ai chở nó? Những ion có mặt ở đó (@def:mob-transport-number). Vậy gần như cả dòng điện là ion dương, dù lỗ của tấm màng đủ rộng cho cả hai loại. *Tấm màng không lựa theo kích thước. Nó lựa theo điện tích.*

::: figure fig:wal-plus-goes-through {fig=p7-08-why-a-membrane-lets-plus-through width=1}
Một tấm màng có điện tích âm cố định đứng giữa hai chỗ nước. Ion dương đi từ điện tích cố định này sang điện tích cố định kế tiếp. Ion âm gần như không vào được. Số hạt là do chúng tôi tự nghĩ ra.
:::

Sự lựa chọn ấy có giới hạn. Hãy đặt chính tấm màng ấy vào nước mặn 3 mol/L. Bây giờ bên trong có 3,5 mol/L ion dương và 2,5 mol/L ion âm, và tấm màng gần như thôi không chọn nữa. Vì thế, một tấm màng làm việc tốt trong nước máy có thể hỏng việc trong acid đặc hay kiềm đặc.

## Nước đi theo {#sec:wal-water-follows}

Hãy đếm tất cả các ion nhỏ, chứ không chỉ đếm điện tích. Ở chỗ nước thứ nhất của @ex:wal-donnan, gel giữ $0{,}162 + 0{,}062 = 0{,}224$ mol/L, còn bên ngoài là 0,200. Gel đặc hơn 0,024 mol/L. Vậy nước đi vào, và gel trương lên (@fig:wal-swollen-gel). Với @eq:osm-van-t-hoff, áp suất là
$$ \Pi = RT\,\Delta c = 2479\ \text{J/mol} \times \qty{23.6}{}\ \text{mol/m}^3 = \qty{5.9e4}{Pa}, $$
hơn một nửa áp suất của không khí. Trong nước loãng hơn, nó là $2{,}0\times10^5$ Pa. Các sợi giãn ra cho đến khi chúng kéo lại mạnh bằng chừng ấy.

::: figure fig:wal-swollen-gel {fig=p7-08-swollen-gel width=1}
Cùng một khối gel trong nước mặn đậm và trong nước mặn nhạt. Trong nước mặn nhạt, nó có nhiều ion hơn chỗ nước bên cạnh, nước đi vào, và nó to ra. Kích thước là do chúng tôi tự nghĩ ra.
:::

Vậy kích thước của một khối gel là một kiểu máy đo cho lượng muối quanh nó. Máy này không cần dây.

::: figure fig:wal-check-protein-bag {fig=p7-08-check-protein-bag width=1}
Cho câu hỏi 2. Những cái túi có lỗ nhỏ, đặt trong nước mặn. Một ion lớn trong túi không ra được.
:::

::: check chk:the-ion-that-cannot-cross
1. Một khối gel có điện tích *dương* cố định. $\Delta\varphi$ mang dấu gì? Ion nhỏ nào đông ở bên trong?
2. Trong túi nào của @fig:wal-check-protein-bag thì $\ce{Cl-}$ hiếm nhất so với nước bên ngoài? Ở túi nào không có điện áp?
3. Bạn cho thêm muối vào bên ngoài cho đến khi $c$ bằng một trăm lần $c_\mathrm{X}$. Hãy dùng $\operatorname{arsinh}x \approx x$ để ước lượng điện áp ở 25 °C.
4. Một khối gel ở cân bằng Donnan giống một viên pin đã cạn hay một viên pin còn đầy? Hãy nghĩ xem chuyện gì xảy ra nếu bạn chờ một năm.
:::

Trong mục này, mọi ion nhỏ đều đến được chỗ nghỉ. Một điện áp hợp với từng ion một. Trong tế bào sống thì không như vậy. Ion potassium sẽ nghỉ ở −86 mV, còn ion sodium ở +67. Không điện áp nào để cho cả hai cùng nghỉ.
