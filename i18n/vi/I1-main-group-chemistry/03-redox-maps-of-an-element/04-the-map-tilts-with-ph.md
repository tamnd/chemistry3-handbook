---
title: Tấm bản đồ nghiêng theo pH
source: content/I1-main-group-chemistry/03-redox-maps-of-an-element/04-the-map-tilts-with-ph.md
source_hash: 0e30236a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hầu như mũi tên nào trên dãy Latimer cũng cần $\ce{H+}$. Nếu bạn lấy $\ce{H+}$ đi, các bước ấy khó hơn. Mũi tên duy nhất không cần đến thì vẫn như cũ. Vậy một nguyên tố có bao nhiêu giá trị pH thì có bấy nhiêu bản đồ, và hai trong số đó nằm trong các bảng: pH 0 và pH 14.

## Hai bản đồ của một nguyên tố {#sec:fro-two-maps}

::: figure fig:fro-two-maps {fig=i1-03-acid-and-base-maps width=1 interactive=tilt-the-map}
Chlorine ở pH 0 và ở pH 14. Ba điểm bên trái được vẽ lại một lần nữa trong khung lớn hơn. Trên trang web, bạn kéo pH từ 0 đến 14.
:::

Trong @fig:fro-two-maps, cả phía bên phải đã hạ xuống. Hạ bao nhiêu? Hãy nhìn một bước cùng với hydrogen của nó:
$$ \ce{HClO + H+ + e- -> 1/2 Cl2 + H2O}. $$
Mỗi $\ce{H+}$ mà một bước cần cho một electron làm thế giảm 0,059 V khi pH tăng một đơn vị. Đó là phương trình Nernst của Tập P2 (@eq:ele-nernst). $\ce{HClO}$ cần một $\ce{H+}$. Trên pH 7,55, dạng có mặt là $\ce{ClO-}$, nó cần hai, và thế giảm nhanh gấp đôi. Ở pH 14, trong số 1,630 V chỉ còn 0,420 V.

Bước từ $\ce{Cl2}$ đến $\ce{Cl-}$ không có $\ce{H+}$, nên vẫn ở 1,360 V. Bây giờ hãy so hai bước ở hai bên của $\ce{Cl2}$:

| | bên trái $\ce{Cl2}$ | bên phải $\ce{Cl2}$ | $\ce{Cl2}$ ở |
| --- | --: | --: | --- |
| pH 0 | 1,360 V | 1,630 V | trong thung lũng |
| pH 14 | 1,360 V | 0,420 V | trên đồi |

::: example ex:fro-chlorine-in-base (Chlorine trong dung dịch base)
Ở pH 14, một nguyên tử chlorine đi xuống thành $\ce{Cl-}$ và cho 1,360 V. Nguyên tử kia đi lên thành $\ce{ClO-}$, và việc này tốn 0,420 V:
$$ \ce{Cl2 + 2 OH- -> Cl- + ClO- + H2O} \qquad E^\circ = \qty{1.360}{} - \qty{0.420}{} = \qty{0.940}{V}. $$
Một electron đi từ nguyên tử này sang nguyên tử kia. Với @eq:ele-log-k
$$ \log K = \frac{\qty{0.940}{}}{\qty{0.05916}{}} = \qty{15.9}{}, \qquad K = \qty{8e15}{}. $$
Nếu bắt đầu từ khí đã tan thay vì khí ở 1 bar thì đó là $\qty{1.3e17}{}$. Đằng nào thì cũng không còn lại chút chlorine nào mà người ta tìm thấy được.
:::

Đó là câu trả lời cho nửa thứ hai trong dự đoán của bạn. Trong nước sạch, một phần chlorine biến đổi. Trong base thì tất cả. Có acid, bản đồ nghiêng trở lại, và điểm ở giữa thành một thung lũng: ở pH 0, cũng phản ứng ấy có $\qty{1.360}{} - \qty{1.630}{} = \qty{-0.270}{V}$, nên nó chạy theo chiều kia.

## Acid hay ion? {#sec:fro-acid-or-ion}

Giữa hai bản đồ là thứ nước mà người ta uống và bơi trong đó. Ở đấy, bậc +1 có hai dạng cùng một lúc, acid và ion của nó:
$$ \ce{HClO <=> H+ + ClO-}. $$

::: example ex:fro-half-and-half (pH mà hai bên bằng nhau)
<!-- chb:allow N007 the energies are printed in this block, from the table that it cites; the volume names no table of its own -->
Năng lượng Gibbs tạo thành là −79,9 kJ/mol cho $\ce{HClO}$ và −36,8 cho $\ce{ClO-}$ [@wagman1982]. Vậy $\Delta G^\circ = \qty{43.1}{kJ/mol}$. Một đơn vị pH đáng giá $RT\ln 10 = \qty{5.708}{kJ/mol}$, và
$$ \mathrm{p}K_\mathrm{a} = \frac{\qty{43.1}{}}{\qty{5.708}{}} = \qty{7.55}{}. $$
Ở pH 7,55, acid và ion nhiều như nhau. Ở một pH bất kì khác, phần của acid là
$$ \frac{1}{1 + 10^{\,\mathrm{pH} - \qty{7.55}{}}}. $$ {#eq:fro-share-hclo}
Ở pH 6, đó là 97 phần trăm, ở pH 9 là 3 phần trăm.
:::

::: figure fig:fro-hypochlorite-share {fig=i1-03-hypochlorite-share width=0.95}
Phần của hypochlorous acid và của ion của nó theo pH, tính bằng @eq:fro-share-hclo.
:::

Đây có phải chỉ là chuyện sổ sách không? Không. Phân tử acid nhỏ và trung hoà khử trùng tốt hơn ion. Vì thế các nhà máy nước cho chlorine vào ở một pH mà @fig:fro-hypochlorite-share vẫn còn nhiều acid, và vì thế lời khuyên là giữ dưới pH 8 [@dwichlorine2026]. Dùng điều này là việc của nhà máy nước, nơi người ta chỉnh pH của một dung dịch loãng và đo nó. Ở nhà, không ai thêm acid vào thuốc tẩy để làm nó mạnh hơn. Chính bằng cách ấy mà khí chlorine lọt vào phòng (@pit:fro-never-mix).

Bể bơi cũng có khoảng pH của mình vì cùng lí do ấy. Quy định của bang California đòi hỏi pH từ 7,2 đến 7,8 [@wilken2017]. @fig:fro-pool đặt khoảng này lên đường cong. Ở đầu dưới có 69 phần trăm là acid, ở đầu trên có 36 phần trăm. Lên cao nữa thì phần chlorine ở dạng acid càng lúc càng ít. Đầu dưới hẳn có những lí do khác, vì ở đó phần của acid lớn hơn. Bản báo cáo không nói đó là những lí do nào.

::: figure fig:fro-pool {fig=i1-03-swimming-pool-window width=0.95}
Khoảng pH của một bể bơi công cộng ở California, trên đường cong của hypochlorous acid. Khoảng ấy là một quy định, đường cong là kết quả tính toán. Nước diệt vi trùng mạnh đến đâu thì không có trên trục.
:::

## Nhãn chai nói về điều gì {#sec:fro-label}

Thuốc tẩy được bán ở dạng base. Bây giờ bạn biết vì sao. Trong base, hypochlorite không có lối quay về chlorine, vì lối ấy cần $\ce{H+}$. Base giữ cho cái chai yên ổn.

Một acid lấy mất sự che chở này. Nó mang đến $\ce{H+}$ mà @eq:fro-chlorine-water cần để chạy ngược:
$$ \ce{HClO + H+ + Cl- -> Cl2 + H2O}. $$
Chỉ còn thiếu chloride. Thuốc tẩy có sẵn nó từ đầu, vì ở nhà máy, cứ một nguyên tử đi lên thì đẩy một nguyên tử khác đi xuống (@ex:fro-chlorine-in-base). Và có một điều làm mọi chuyện tệ hơn mọi con số trên bản đồ. Chlorine là một chất khí. Nó rời chất lỏng để vào không khí trong phòng, nên cân bằng không đứng lại, và khí cứ tiếp tục sinh ra.

::: figure fig:fro-label {fig=i1-03-why-the-label-warns width=1}
Phản ứng nằm sau lời cảnh báo, và những gì đứng ở hai vế của nó. Không bao giờ trộn. Đây là hình vẽ một mối nguy, không phải hình vẽ một thí nghiệm.
:::

::: pitfall pit:fro-never-mix (Không phải thí nghiệm)
**Không bao giờ được thử điều này.** Chlorine làm hại mắt và phổi, và ở nhà không có cửa sổ nào làm cho nó an toàn. Thuốc tẩy không được gặp một sản phẩm nào khác, kể cả giấm, chất tẩy cặn vôi, nước tẩy bồn cầu và mọi thứ có ammonia (amoniac). Mỗi lần chỉ một sản phẩm, lấy từ chính chai của nó, và xả sạch rồi mới dùng sản phẩm tiếp theo (@pit:lau-one-bleach). Nếu không khí trong phòng trở nên khó chịu, hãy ra ngoài ngay và đưa những người khác ra cùng. Sau đó, từ bên ngoài, gọi trung tâm chống độc hoặc số cấp cứu. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113.
:::

Những người ngày nào cũng làm việc với các sản phẩm này cũng đã bị hại. Trong một nhà hàng ở bang New Jersey, có người mở máy rửa bát, và hơi khói bốc ra. Một sản phẩm chống cặn vôi và một loại thuốc tẩy đã gặp nhau trong máy. Người ấy bị hen, và đã qua đời [@njbleach2026].

::: figure fig:fro-accident {fig=i1-03-accident-in-a-kitchen width=1}
Hai tai nạn lấy từ hai bản báo cáo, theo từng bước [@njbleach2026; @wilken2017]. Không bản nào nói rằng có người muốn trộn thứ gì.
:::

Câu chuyện thứ hai trong @fig:fro-accident đến từ một bể bơi công cộng ở California, tháng 6 năm 2015. Hai máy bơm phục vụ một bể như thế, một máy bơm hypochlorite và một máy bơm acid, và dòng nước chảy giữ hai thứ cách xa nhau. Một đêm, nước ngừng chảy. Do một lỗi, hai máy bơm kia thì không ngừng. Khi máy bơm chính chạy lại vào buổi chiều, khí chlorine tràn vào bể, lúc ấy có khoảng 50 người trong nước. Trong số đó 34 người bị ốm, và 17 người phải vào bệnh viện [@wilken2017].

::: misconception mis:fro-two-cleaners (Hai chất tẩy rửa thì sạch hơn một)
*"Thuốc tẩy mạnh, chất tẩy cặn vôi mạnh, vậy cả hai cùng nhau thì mạnh hơn."* Chúng tôi không tìm thấy nghiên cứu nào đếm xem có bao nhiêu người nghĩ như vậy. Nhưng tai nạn vẫn xảy ra, và quy tắc đầu tiên của một trung tâm chống độc cho dịp tổng vệ sinh thì ngược hẳn lại: không bao giờ trộn các chất tẩy rửa [@poisoncontrolcleaning2026].

Hãy hỏi bản đồ. Thuốc tẩy làm sạch nhờ hypochlorite. Acid biến nó thành một chất khí bay đi mất. Chất tẩy cặn vôi có tác dụng nhờ $\ce{H+}$ của nó, và phản ứng dùng hết $\ce{H+}$ ấy. Vậy cả hai đều mất đi cái mà người ta mua chúng để dùng, còn căn phòng thì nhận về thứ không ai muốn hít thở (@sec:fro-label).
:::

::: figure fig:fro-label-and-map {fig=i1-03-check-label-and-map width=1}
Dùng cho phần tự kiểm tra: ba nhãn với tên bịa ra. Lời trên nhãn thuộc loại mà bạn gặp ở cửa hàng.
:::

::: check chk:the-map-tilts-with-ph
1. Cặp chai nào trong @fig:fro-label-and-map có lí do nằm trên bản đồ của chlorine? Các chai trong những cặp còn lại có được gặp nhau không?
2. Tính phần của $\ce{HClO}$ ở pH 8,0.
3. Bước từ $\ce{Cl2}$ đến $\ce{Cl-}$ có thế như nhau trong acid và trong base. Còn bước nào khác trên bản đồ của chlorine giữ nguyên thế của mình? Hãy tìm một bước không có $\ce{H+}$, hoặc chỉ ra rằng không có bước nào.
4. Có người nói: "Thuốc tẩy nguy hiểm vì nó không bền." Bạn sẽ hỏi lại điều gì?
:::

Tấm bản đồ đã giải thích một lời cảnh báo, và giải thích hay. Đây chính là lúc phải cẩn thận với nó. Một bản đồ nói đúng về thuốc tẩy thì dễ được tin trong mọi chuyện khác.
