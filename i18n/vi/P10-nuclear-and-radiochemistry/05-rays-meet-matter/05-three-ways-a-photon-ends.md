---
title: Ba cách kết thúc của một photon
source: content/P10-nuclear-and-radiochemistry/05-rays-meet-matter/05-three-ways-a-photon-ends.md
source_hash: ccc002c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Đến giờ ta vẫn nói "nó kết thúc", như thể một photon cứ thế tắt đi. Không bao giờ như vậy. Năng lượng của nó phải đi đâu đó, và đà của nó cũng thế. Có ba cách, và ở cách nào cũng có một electron bay ra thật nhanh (@fig:rys-three-endings).

::: figure fig:rys-three-endings {fig=p10-05-three-endings width=1}
Ba cách một photon gặp vật chất. Bên trái, một electron lấy tất cả. Ở giữa, một electron lấy một phần, và một photon yếu hơn bay tiếp. Bên phải, gần một hạt nhân, một photon năng lượng cao biến thành một electron và một positron. Hình vẽ của chúng tôi.
:::

## Một electron lấy tất cả {#sec:rys-one-takes-all}

::: definition def:rys-photoelectric-effect (Hiệu ứng quang điện) {lean="none: một định nghĩa"}
Trong **hiệu ứng quang điện**, một electron của nguyên tử lấy toàn bộ năng lượng của một photon và rời khỏi nguyên tử. Photon không còn nữa. Electron có năng lượng của photon trừ đi cái giá của chỗ nó đã ngồi.
:::

Bạn đã thấy hiệu ứng này với ánh sáng tím chiếu lên một kim loại (@sec:lin-weak-lamp-wins). Ở đó, ánh sáng vừa đủ mạnh cho những electron lỏng lẻo nhất. Một photon gamma có thể lấy bất cứ electron nào, và nó lấy electron *sâu nhất*, nơi cái giá cao nhất. Vì sao? Một electron tự do không nuốt được một photon, vì khi ấy năng lượng và đà không thể cùng khớp. Phải có một thứ nặng nhận lấy một phần của đà, và chỉ một electron bị giữ chặt mới có một hạt nhân để chuyển phần ấy sang.

Từ đó suy ra hai điều. *Thứ nhất, một nguyên tử có nhiều proton làm việc này giỏi hơn hẳn,* vì nó giữ chặt các electron bên trong. *Thứ hai, một photon có nhiều năng lượng thấy các electron quá lỏng lẻo.* Từ 100 đến 200 keV, phần quang điện của chì giảm còn một phần sáu, và từ đó đến 662 keV còn một phần hai mươi.

Bây giờ nguyên tử có một lỗ trống gần hạt nhân. Một electron khác rơi vào đó, và một tia X mang màu của nguyên tố bay ra (@sec:nuc-two-lines-for-each-metal).

## Một electron lấy một phần {#sec:rys-one-takes-a-part}

::: definition def:rys-compton-scattering (Tán xạ Compton) {lean="none: một định nghĩa"}
Trong **tán xạ Compton**, một photon gặp một electron gần như tự do, cho nó một phần năng lượng của mình, rồi bay tiếp theo một hướng mới với phần còn lại.
:::

Chuyện diễn ra như với hai quả bóng. Trong bài diễn văn Nobel năm 1927, Arthur Compton nói rằng ông đã coi photon như một hạt va vào một electron, trong đó tổng năng lượng và tổng các đà được giữ nguyên. Khi ấy chưa ai biết các electron bị đẩy, và chỉ trong vài tháng người ta đã tìm thấy chúng [@compton1927]. Một photon chỉ sượt qua electron thì hầu như không mất gì. Một photon bị hất thẳng trở lại thì mất nhiều nhất.

::: law law:rys-compton-edge (Phần lớn nhất mà một electron lấy được) {lean="none: một hệ quả của sự bảo toàn năng lượng và động lượng trong thuyết tương đối hẹp"}
Từ một photon có năng lượng $E$, một electron tự do lấy được nhiều nhất là
$$ E_\text{mép} = E\cdot\frac{2E/mc^2}{1+2E/mc^2} , \qquad mc^2 = 511\ \mathrm{keV} . $$ {#eq:rys-compton-edge}
:::

::: derivation der:rys-compton-edge (Thẳng trở lại) {lean="none: sự bảo toàn năng lượng và động lượng, làm trên giấy"}
Photon có năng lượng $E$ trước đó và $E'$ sau đó, và nó bị hất thẳng trở lại. Một photon có năng lượng $E$ mang động lượng $E/c$. Vậy electron nhận năng lượng $T = E - E'$ và động lượng $p$ với $pc = E + E'$. Với một electron thì $(T+mc^2)^2 = (pc)^2 + (mc^2)^2$, tức là $T^2 + 2T\,mc^2 = (pc)^2$. Hãy thay cả hai vào: $(E-E')^2 + 2(E-E')\,mc^2 = (E+E')^2$. Các bình phương triệt tiêu, chỉ còn $4EE'$, và ta được $E' = E/(1+2E/mc^2)$. Khi ấy $T = E - E'$ chính là công thức.
:::

::: example ex:rys-edge (Chỗ sườn kết thúc)
*Câu hỏi.* Một electron lấy được nhiều nhất bao nhiêu từ một photon của caesium-137 (xesi), 661,7 keV?

*Cách làm.* $2E/mc^2 = 2\times661{,}7/511{,}0 = 2{,}590$, và do đó $E_\text{mép} = 661{,}7\times2{,}590/3{,}590 = 477$ keV.

*Kiểm tra.* Photon bay trở lại có $661{,}7 - 477{,}4 = 184{,}3$ keV. Động lượng của nó là 184,3 keV$/c$ về bên trái, và electron phải có $661{,}7 + 184{,}3 = 846{,}0$ keV$/c$ về bên phải. Một electron 477,4 keV có $\sqrt{477{,}4^2 + 2\times477{,}4\times511{,}0} = 846{,}0$. Các đà khớp nhau.

*Điều đó nghĩa là gì.* Trong một cú va, một electron có thể nhận từ 0 đến 477 keV, hoặc trọn 662 nếu nó lấy cả photon. *Giữa 477 và 662 không có gì dành cho một cú va.* Trong phổ dưới đây bạn sẽ thấy khoảng trống này.
:::

Kết cục này không cần đến hạt nhân nào. Nó cần các electron, và electron của ai thì cũng được. Vì vậy ở đây một gam chì không làm được nhiều hơn một gam nước. Nó còn làm kém hơn một chút, vì mỗi gam chì có ít electron hơn.

## Hai từ một {#sec:rys-pair}

Cách thứ ba cần một photon giàu. Ở sát một hạt nhân, nó có thể biến mất và để lại một electron và một positron. Hai hạt ấy giá $2\times511 = 1022$ keV, nên một photon có ít hơn thì không bao giờ làm được, còn một photon có hơn một chút thì hiếm khi làm. Với photon của kali-40, 1461 keV, cách này chiếm một phần bảy trăm trong mọi biến cố ở nước. Trong chì, nó vượt hiệu ứng quang điện ở 2000 keV và dẫn đầu từ khoảng 5000 trở lên. Positron kết thúc như trong @sec:rys-positron: đi thêm vài milimét, rồi hai photon 511 keV bay ra hai phía.

## Ai thống trị ở đâu {#sec:rys-who-rules}

::: figure fig:rys-who-rules {fig=p10-05-who-rules-where width=1 interactive=rys-who-rules-where}
Hệ số suy giảm cho mỗi gam chì và mỗi gam nước, theo năng lượng của photon, cả hai trục chia theo bậc mười. Các đường mảnh là phần của ba kết cục. Một photon chỉ đổi hướng mà giữ nguyên năng lượng thì được tính trong đường đậm và không có đường mảnh nào. Các đường cong đi qua từng giá trị của cơ sở dữ liệu [@nistxcom2026].
:::

Trong nước, một kết cục thống trị gần hết bức tranh. Từ 30 keV đến hơn 10 000 là cú va lấy một phần. Cơ thể phần lớn là nước, nên trong các bức ảnh ở bệnh viện, photon phần lớn bị *tán xạ* chứ không bị lấy mất.

Trong chì, cả ba đều có vương quốc của mình. Phía bên trái thuộc về hiệu ứng quang điện, cho đến hơn 500 keV một chút. Bậc nhảy ở 88 keV là giá của hai electron sâu nhất: một photon 87 keV không trả nổi cho chúng, còn một photon 89 keV thì được. Ở đó hệ số nhảy từ 1,9 lên 7,7 cm²/g [@hubbell2004].

Vậy là Bảng E đã được giải thích. *Chì mạnh theo hai kiểu.* Nó nặng, nên một xentimét chì chứa số gam gấp mười một lần một xentimét nước. Điều này có ích ở mọi năng lượng. Và nó có 82 proton, điều chỉ có ích chừng nào một electron còn lấy tất cả (@fig:rys-why-lead).

::: figure fig:rys-why-lead {fig=p10-05-why-lead width=1}
Hệ số suy giảm cho mỗi gam theo số proton, với chín nguyên tố ở hai năng lượng [@hubbell2004]. Ở 100 keV, chì làm được gấp 37 lần carbon, còn ở 600 keV thì chỉ hơn được một nửa.
:::

## Đỉnh và sườn {#sec:rys-peak-and-slope}

Bây giờ bạn có thể đọc bức hình của @sec:sur-three-features từ bên trong. Một máy đếm biết đo năng lượng không thấy photon. Nó thấy những gì *electron* để lại trong tinh thể, và nó ghi một nét ở năng lượng ấy (@fig:rys-peak).

::: figure fig:rys-peak {fig=p10-05-peak-and-edge-explained width=1}
Các nét ghi của một tinh thể với photon 662 keV, một mô hình tính từ định luật của cú va lấy một phần và làm nhoè đi như một máy đếm thật làm nhoè. Ba kết cục tạo ra ba phần.
:::

- *Đỉnh ở 662 keV.* Một electron đã lấy tất cả, hoặc photon bị va vài lần mà cuối cùng vẫn kết thúc trong tinh thể. Toàn bộ năng lượng ở lại.
- *Sườn từ 0 đến 477 keV.* Một cú va lấy một phần, rồi photon yếu hơn rời tinh thể. Nét ghi nằm ở phần mà electron nhận được.
- *Khoảng trống giữa chúng.* Không cú va đơn lẻ nào cho được nhiều đến thế. Những gì có ở đó đến từ hai hay ba cú va.

Một tinh thể lớn hơn có đỉnh cao hơn và sườn thấp hơn, vì ít photon thoát ra hơn. Một hạt nhân luôn phát ra cùng một photon. *Sườn là do máy đếm tạo ra, và chỉ có đỉnh là tên của hạt nhân.*

:::: check chk:rys-which-ending
::: figure fig:rys-check-ending {fig=p10-05-check-which-ending width=1}
Bốn photon trong hai vật liệu. Cột cuối còn trống.
:::

1. Hãy điền vào cột cuối của @fig:rys-check-ending kết cục hay gặp nhất. Hãy dùng @fig:rys-who-rules.
2. Một photon 900 keV kết thúc trong chì. Có thể có một positron bay ra không?
3. Xương chứa nhiều calcium (canxi), có 20 proton. Ở 60 keV, xương nổi rõ trong ảnh, còn ở 600 keV thì hầu như không. Vì sao?
4. Hãy tính mép cho photon 1461 keV của kali-40.
::::
