---
title: Hai chất bột nằm cạnh nhau
source: content/M2-solid-state-chemistry/12-making-solids/01-two-powders-side-by-side.md
source_hash: e034b821
translator: agent:vi-2026-12
reviewed_by: ""
---

Có một câu cổ bằng tiếng Latin: *corpora non agunt nisi fluida*. Các chất không tác dụng nếu chúng không lỏng. Cho đến cuối thế kỉ 19 người ta vẫn tin như thế [@mehrer2009]. Và câu ấy khớp với điều bạn thấy. Muối và đường có thể đứng chung một lọ nhiều năm. Cát và đá phấn nằm trong cùng một sa mạc, và thứ nào vẫn là thứ ấy.

Có hai cách giải thích sự im lặng này. Hoặc các chất rắn không được lợi gì khi phản ứng. Hoặc chúng sẽ được lợi, nhưng có gì đó cản đường. Nhìn từ ngoài, hai trường hợp giống hệt nhau. Để phân biệt chúng, bạn không cần thí nghiệm, chỉ cần một bảng số.

## Có được phép không? {#sec:mks-allowed}

Magnesium oxide, MgO, là một chất bột trắng. Aluminium oxide, $\ce{Al2O3}$, cũng vậy. Hai chất ấy có thể cho ra một chất rắn trắng thứ ba, là khoáng vật *spinel*. Khi tinh khiết, nó trong suốt. Khi có một ít chromium (crom), nó màu đỏ. Những viên spinel đỏ được gắn trên vương miện, và suốt nhiều thế kỉ người ta gọi chúng là ruby (hồng ngọc) [@wikipediaspinelgem2026].
$$ \ce{MgO(s) + Al2O3(s) -> MgAl2O4(s)} $$ {#eq:mks-spinel}

::: example ex:mks-spinel-heat (Bảng cân đối của spinel)
*Bên trong ranh giới:* một mol mỗi oxide ở 25 °C. *Đi qua ranh giới:* nhiệt.

Hãy lấy các enthalpy tạo thành và năng lượng Gibbs tạo thành, tính bằng kJ/mol [@robie1995].

| Chất rắn | $\Delta_\mathrm{f}H$ | $\Delta_\mathrm{f}G$ |
| --- | ---: | ---: |
| MgO | −601,6 | −569,3 |
| $\ce{Al2O3}$, corundum (corindon) | −1675,7 | −1582,3 |
| $\ce{MgAl2O4}$, spinel | −2299,1 | −2176,6 |

$$ \Delta H = -\qty{2299.1}{} - (\qty{-601.6}{} - \qty{1675.7}{}) = \qty{-21.8}{kJ/mol} $$
$$ \Delta G = -\qty{2176.6}{} - (\qty{-569.3}{} - \qty{1582.3}{}) = \qty{-25.0}{kJ/mol} $$

*Nhìn lại.* Độ không đảm bảo của $\Delta G$ là khoảng 3 kJ/mol, nên dấu của nó là chắc chắn. Phản ứng được phép xảy ra ở nhiệt độ phòng. Một gam spinel sinh ra còn toả 153 J, đủ để một gam nước nóng thêm 37 °C.

Hai con số gần nhau, và đó không phải là tình cờ. Cả ba đều là chất rắn, nên trật tự thay đổi ít, và $T\Delta S$ chỉ là 3 kJ/mol. Với một phản ứng chỉ có chất rắn tham gia, nhiệt đã cho một câu trả lời đầu tiên khá tốt.
:::

Vậy hai chất bột trắng có muốn thật. Một mol của chúng có thể mất bớt 25 kJ, thế mà chúng cứ nằm đó. Người ta gọi trường hợp này là *được phép, nhưng chậm*. Bạn đã biết một trường hợp khác: viên kim cương ở áp suất của không khí (@sec:ice-diamond).

::: figure fig:mks-allowed {fig=m2-12-allowed-but-slow width=1}
Được phép mà vẫn không chạy. Bậc đi xuống là có thật. Trong chương này bạn sẽ thấy bức tường ấy không phải là một ngọn đồi trong một phân tử. Nó là một đường đi dài với hàng nghìn ngọn đồi nhỏ.
:::

Không phải cặp nào cũng được phép. Calcium carbonate (canxi cacbonat) và thạch anh nằm cạnh nhau trong nhiều loại đá. Chúng có thể cho ra silicate $\ce{CaSiO3}$ và carbon dioxide (cacbon đioxit). Tính bằng cùng những bảng số ấy, $\Delta G$ là $+41{,}4$ kJ/mol ở 25 °C. Ở đây sự im lặng có lí do kia: không được lợi gì cả. Khi nóng lên thì khác, vì một sản phẩm là chất khí, và chất khí có nhiều entropy.

::: definition def:mks-solid-state-reaction (Phản ứng pha rắn) {lean="none: một định nghĩa, không có gì để chứng minh"}
Trong một **phản ứng pha rắn**, các chất phản ứng là chất rắn, và ít nhất một sản phẩm cũng là chất rắn. Các nguyên tử hay ion phải đi xuyên qua một tinh thể, hoặc đi dọc theo biên giới của nó, rồi mới gặp nhau được.
:::

## Nơi các hạt chạm nhau {#sec:mks-touch}

Hãy nhìn hai chất bột qua một kính hiển vi tưởng tượng. Mỗi hạt là một tinh thể nhỏ. Một hạt 10 µm rộng bằng một phần mười sợi tóc, và ngón tay bạn không sờ thấy nó. Với một ion, nó là cả một đất nước.

::: example ex:mks-cells-in-a-grain (Một hạt mịn rộng bao nhiêu?)
Một mol MgO chiếm 11,25 cm³ [@robie1995], và ô mạng của nó có bốn đơn vị công thức. Vậy ô mạng có thể tích
$$ \frac{4 \times \qty{11.25e-6}{m^3}}{\qty{6.022e23}{}} = \qty{7.47e-29}{m^3} , $$
và cạnh của nó là căn bậc ba của số này, tức 421 pm. Một hạt 10 µm rộng
$$ \frac{\qty{10e-6}{m}}{\qty{421e-12}{m}} = 24\,000 $$
ô mạng.

*Nhìn lại.* Một ion ở giữa hạt phải đi mười hai nghìn ô mạng mới ra đến bên ngoài. Nếu mỗi ô mạng là một ngôi nhà rộng 10 m, đó là một dãy nhà dài 120 km.
:::

::: figure fig:mks-cells {fig=m2-12-cells-across-a-grain width=1}
Từ một hạt đến một ô mạng. Mỗi hình là một phần nhỏ của hình trước nó, và các vạch cho thấy đó là phần nào.
:::

Mà bên ngoài thì phần lớn là không khí. Hai hạt cứng chỉ chạm nhau ở vài điểm (@fig:mks-touch). Một ion ra được đến bề mặt vẫn chưa gặp chất kia. Nó còn phải đi lang thang trên bề mặt đến một trong những điểm ấy.

::: figure fig:mks-touch {fig=m2-12-where-grains-touch width=1}
Hai chất bột đã trộn kĩ. Dấu đỏ là chỗ một hạt loại này chạm một hạt loại kia. Mọi chỗ khác là không khí.
:::

Trong phòng thí nghiệm, người ta tạo thêm những điểm như thế. Họ nghiền bột, trộn, rồi ép thành viên. (Đây không phải việc cho nhà bếp. Bụi mịn làm hại phổi, nhất là bụi thạch anh, và không ai nghiền đá ở nhà.) Tất cả những việc ấy đều có ích. Nhưng có một bức tường mà chúng không dẹp đi được, và chính phản ứng xây nên nó.

## Lớp đầu tiên {#sec:mks-first-layer}

Giả sử ở một điểm nào đó, một hạt magnesium oxide và một hạt aluminium oxide đã phản ứng. Bây giờ ở điểm ấy có spinel. Nó dày một ô mạng, rồi hai, rồi mười. Nó nằm ở đâu? Nó nằm *giữa* hai chất ban đầu.

Hãy nghĩ đến hai người bắt tay nhau, và mỗi lần bắt tay lại có ai đó đặt một tờ bìa vào giữa hai bàn tay. Sau một trăm tờ, hai bàn tay không còn chạm nhau nữa. Cái mà hai người đã làm ra bây giờ là cái ngăn họ lại.

Trong bình cầu chuyện này không xảy ra, vì chất lỏng được khuấy sẽ mang sản phẩm đi. Sản phẩm rắn thì ở lại nơi nó sinh ra. Đây là ý chính của cả chương: *trong phản ứng giữa các chất rắn, sản phẩm là bức tường.*

::: figure fig:mks-check-allowed {fig=m2-12-check-allowed width=1}
Ba cặp chất rắn, với năng lượng Gibbs tạo thành của chúng ở 25 °C. Giá trị của $\ce{Al2SiO5}$ là của khoáng vật kyanite. Số liệu: [@robie1995].
:::

::: check chk:mks-allowed
1. Tính $\Delta G$ cho ba phản ứng của @fig:mks-check-allowed. Những phản ứng nào được phép ở 25 °C?
2. Với một trong ba phản ứng, câu trả lời kém chắc chắn hơn hai câu kia. Đó là phản ứng nào, và vì sao?
3. Một người bạn nói: "Cát và magnesium oxide đứng trên kệ của tôi mười năm rồi, vậy phản ứng của chúng không được phép." Bạn trả lời thế nào?
4. Một hỗn hợp hai chất bột được phép phản ứng, và nó đứng đó một năm. Bạn ép nó thành viên. $\Delta G$ có thay đổi không? Cái gì thay đổi?
:::
