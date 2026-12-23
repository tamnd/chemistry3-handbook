---
title: Những dải
source: content/F1-mathematics-for-chemists/05-areas/01-strips.md
source_hash: 43672941
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ khối nước đá đang ở 260 K và ấm thêm mười kelvin. Trên chặng ngắn này, bao nhiêu nhiệt đi vào?

Ở đây hai người bạn của phần mở đầu gần như đồng ý với nhau. Bảng cho 36,03 J/K ở 260 K và 37,35 J/K ở 270 K. Với con số thứ nhất, nhiệt là 360 J, còn với con số thứ hai là 374 J. Sự thật nằm đâu đó ở giữa, và họ chỉ còn cãi nhau về 13 J.

Vậy cái khó không nằm ở phép nhân. Nó nằm ở độ dài của chặng đường. Qua 253 K, nhiệt dung lớn lên thành mười chín lần, còn qua mười kelvin, nó hầu như không nhúc nhích. @fig:are-heat-capacity vẽ cả bảng.

::: figure fig:are-heat-capacity {fig=f1-05-heat-capacity width=0.85}
Lượng nhiệt làm một mol nước đá ấm lên một kelvin, theo nhiệt độ của nước đá. Các điểm là giá trị của một công thức khớp với rất nhiều phép đo, chứ không phải từng phép đo riêng lẻ [@iapws2009].
:::

## Vì sao nước đá lạnh cần ít nhiệt như thế {#sec:are-cold-ice}

Các phân tử làm gì với nhiệt? Chúng ở nguyên chỗ của mình trong tinh thể và dao động quanh chỗ ấy. Có thêm nhiệt thì chúng dao động mạnh hơn. Nhưng chúng chỉ nhận năng lượng theo từng gói có cỡ cố định, như Tập P2 kể ở @sec:why-adding-up. Trong nước đá ở gần 20 K, hầu như không bao giờ có đủ năng lượng cho cả một gói ở cùng một chỗ. Vì thế đa số phân tử không tham gia được, và chỉ cần một chút nhiệt là nước đá đã ấm lên một kelvin. Nước đá càng ấm thì càng nhiều phân tử tham gia. @fig:are-ice-three-views cho thấy bước từ 260 K đến 270 K theo ba cách: điều bạn thấy, điều các phân tử làm, và một phép tính.

::: figure fig:are-ice-three-views {fig=f1-05-ice-three-views width=1}
Một bước của chặng đường, nhìn theo ba cách. Vòng tròn nét liền cho biết mỗi phân tử dao động xa đến đâu ở 260 K, vòng nét đứt là ở 270 K. Chỗ khác nhau được vẽ quá lớn so với thật, và phân tử thật dao động theo cả ba chiều.
:::

Phép tính ấy là một phép nhân có đơn vị: J/K nhân với K cho J.

## Một dải {#sec:are-one-strip}

Bây giờ hãy nhìn chính phép nhân ấy trên đồ thị. Độ cao của đường cong là nhiệt dung, tính bằng J/K. Bước sang phải là độ biến thiên của nhiệt độ, tính bằng K. Độ cao nhân với bề rộng là diện tích của một dải. Vậy *diện tích* của dải cho biết nhiệt, như trong @fig:are-one-strip.

::: figure fig:are-one-strip {fig=f1-05-one-strip width=0.85}
Hai dải rộng mười kelvin. Lấy độ cao ở đầu bên trái thì dải thứ nhất có 112 J, dải thứ hai có 360 J. Cùng một bước như nhau, nhưng khi nước đá ấm hơn thì cần nhiệt gấp ba lần.
:::

Người bạn tìm ra 9,6 kJ cũng vẽ một dải. Đó là một dải duy nhất, rộng 253 K và cao bằng *điểm cuối* của đường cong. @fig:are-rectangle cho thấy nó sai ở đâu. Cả phần diện tích nằm trên đường cong là nhiệt chưa bao giờ đi vào.

::: figure fig:are-rectangle {fig=f1-05-rectangle-too-big width=0.85}
Hình chữ nhật với giá trị cuối cùng là 9,6 kJ. Diện tích dưới đường cong là 5,4 kJ, và phần còn lại không hề có.
:::

Còn trung bình của hai giá trị, tức là lá phiếu thứ ba? Trung bình của 2,0 và 37,8 là 19,9 J/K, và nhân với 253 K thì được 5,0 kJ. Thế là gần hơn nhiều. Nhưng vẫn lệch, vì đường cong không phải là đường thẳng. Nó phồng lên trên.

## Quá nhỏ, quá lớn {#sec:are-too-small}

Vậy hãy cắt chặng đường thành những đoạn ngắn rồi cộng các dải của chúng lại. Nhưng mỗi dải cao bao nhiêu? Ngay trong một dải, nhiệt dung cũng tăng. Hãy làm cả hai cách, rồi xem chúng cách nhau bao xa.

::: example ex:are-five-strips (Năm dải với giấy và bút chì)
Đi từ 20 K đến 270 K bằng năm bước 50 K. Ở sáu đầu mút, bảng cho 2,01; 11,24; 18,40; 24,52; 30,81 và 37,35 J/K.

Trước hết, cho mỗi dải độ cao ở đầu bên *trái*. Dải nào cũng quá thấp, vì trong dải đường cong đi lên. Các độ cao cộng lại là 86,98 J/K, và
$$ \qty{50}{K} \times \qty{86.98}{J/K} = \qty{4349}{J}. $$
Bây giờ cho mỗi dải độ cao ở đầu bên *phải*. Dải nào cũng quá cao. Các độ cao cộng lại là 122,32 J/K, và
$$ \qty{50}{K} \times \qty{122.32}{J/K} = \qty{6116}{J}. $$
Nhiệt lớn hơn 4,3 kJ và nhỏ hơn 6,1 kJ.
:::

Khoảng hở còn rộng, nhưng hãy xem ta đã có gì. Ta không dùng công thức nào, và cũng không phải tin ai. Nhiệt thật *phải* nằm giữa hai con số ấy. @fig:are-left-and-right cho thấy vì sao.

::: figure fig:are-left-and-right {fig=f1-05-left-and-right width=1}
Năm dải từ 20 K đến 270 K. Trái: mỗi dải lấy độ cao ở đầu bên trái, và tổng quá nhỏ. Phải: mỗi dải lấy độ cao ở đầu bên phải, và tổng quá lớn.
:::

Làm sao để hai con số lại gần nhau hơn? Hãy lấy nhiều dải hơn. Bảng có giá trị cho mỗi 10 K, vậy hãy làm 25 dải. Tổng dưới là 5074 J, tổng trên là 5427 J. Khoảng hở lúc trước là 1767 J, bây giờ là 353 J. Dải mỏng đi năm lần thì khoảng hở nhỏ đi năm lần. Có phải tình cờ không?

::: derivation der:are-bounds (Khoảng hở giữa hai tổng)
Cho đường cong $f$ đi lên từ $f(a)$ đến $f(b)$. Cắt chặng từ $a$ đến $b$ thành những dải có cùng bề rộng $\Delta x$. Ở mỗi dải, tổng trên có thêm một ô nhỏ so với tổng dưới. Ô ấy rộng $\Delta x$, và cao bằng mức tăng của đường cong trong dải này.

Hãy đẩy ngang tất cả các ô ấy cho đến khi chúng xếp chồng lên nhau, như trong @fig:are-more-strips. Chúng rộng bằng nhau, nên chúng làm thành một cột. Độ cao của cột là tổng của mọi mức tăng. Đó là mức tăng của đường cong từ đầu này đến đầu kia:
$$ \text{khoảng hở} = \Delta x\,\bigl(f(b) - f(a)\bigr). $$ {#eq:are-gap}
Độ cao của cột không phụ thuộc vào các dải. Bề rộng của nó thì có. Dải mỏng cho cột mỏng.
:::

::: lean der:are-bounds
**Một máy tính đã kiểm tra điều này.** Lean đã kiểm tra @eq:are-gap cho mọi đường cong và mọi số dải. Với một đường cong không bao giờ đi xuống giữa $a$ và $b$, Lean còn kiểm tra rằng diện tích ít nhất bằng tổng dưới và nhiều nhất bằng tổng trên. Đường cong được phép cong, và được phép cả nhảy.
:::

::: figure fig:are-more-strips {fig=f1-05-more-strips width=1 interactive=ice-strips}
Cùng một chặng đường với 5, 10 và 25 dải. Các ô sẫm là khoảng hở giữa tổng dưới và tổng trên. Ở bên phải của mỗi hình, chúng xếp thành một cột. Cột ấy giữ nguyên độ cao và mỏng dần đi.
:::

Hãy thử lại. Đường cong đi lên 37,35 − 2,01 = 35,34 J/K. Nhân với 50 K được 1767 J, nhân với 10 K được 353 J, đúng như ta đã thấy. Bạn muốn biết nhiệt chính xác đến 1 J? Vậy các dải phải rộng khoảng 1/35 kelvin. Như thế là nhiều việc, nhưng không có gì mới, và bạn biết trước rằng sẽ đủ. Với một đường cong đi xuống, mọi điều vẫn đúng như vậy, chỉ là hai tổng đổi chỗ cho nhau. Đường cong nào lúc lên lúc xuống thì trước hết hãy cắt nó ở các đỉnh và các đáy, để mỗi đoạn chỉ đi lên hoặc chỉ đi xuống.

## Một dấu cho tổng {#sec:are-integral}

Các tổng dưới leo lên, các tổng trên hạ xuống, và khoảng hở mất dần. Chỉ có một con số nằm giữa tất cả. Con số ấy có tên.

::: definition def:are-integral (Diện tích là một con số) {lean="none: một định nghĩa, không có gì để chứng minh"}
Cho $f$ là một đại lượng phụ thuộc vào $x$. Cắt chặng từ $a$ đến $b$ thành những dải rộng $\Delta x$, rồi cộng các tích độ cao nhân bề rộng. **Tích phân** của $f$ từ $a$ đến $b$ là con số mà tổng này tiến lại gần bao nhiêu tuỳ ý, khi các dải đủ mỏng. Người ta viết nó là
$$ \int_a^b f\,\mathrm{d}x. $$ {#eq:are-integral}
:::

Hãy đọc từ trái sang phải. Dấu $\int$ là một chữ S kéo dài, chữ đầu của từ "summa" trong tiếng Latin, nghĩa là tổng. Phía dưới nó là chỗ bạn bắt đầu, phía trên là chỗ bạn dừng. Rồi đến độ cao của một dải, $f$, và bề rộng của dải, $\mathrm{d}x$. Hãy nói "tổng của f nhân đê x, từ a đến b". Chữ d đứng thẳng có cùng nghĩa như trong độ dốc: một bước, nhưng đã nhỏ đến mức nào tuỳ ý bạn.

Với khối nước đá, độ cao là $C_p$, nhiệt dung ở áp suất không đổi, và bề rộng là một bước nhiệt độ:

$$ q = \int_{T_1}^{T_2} C_p\,\mathrm{d}T. $$ {#eq:are-heat}

::: example ex:are-ice (Câu trả lời cho phần mở đầu)
25 dải từ 20 K đến 270 K để nhiệt nằm giữa 5074 J và 5427 J. Điểm giữa là 5250 J. Dải cuối cùng chỉ rộng 3,15 K. Hai độ cao của nó là 37,35 và 37,77 J/K, nên nó có từ 117,7 đến 119,0 J. Cộng lại:
$$ q = \qty{5250}{J} + \qty{118}{J} = \qty{5368}{J}. $$
Giá trị thật cho đường cong này nằm giữa 5191 và 5546 J, và gần điểm giữa.
:::

Vậy câu trả lời là 5,4 kJ. Hình chữ nhật của người bạn thứ nhất lớn quá 78 phần trăm. Và có một điều bất ngờ. Muốn làm *tan* chính khối ấy ở 0 °C thì cần 6,0 kJ [@feistel2006, table 19]. Bước từ nước đá sang nước, ở một nhiệt độ duy nhất, cần nhiều nhiệt hơn cả chặng đường đi lên từ 20 K.

::: remark rem:are-new (Nếu điều này còn mới với bạn)
Có lẽ bạn đã học rằng $\int$ là một mệnh lệnh: hãy đi tìm công thức. Hãy quên điều đó trong một mục thôi. Trong @ex:are-ice không có công thức nào. Ở đó có một cái bảng 27 hàng, mỗi hàng một phép nhân, và một phép cộng. Một thiết bị đo nhiệt cũng làm đúng như vậy. Các công thức sẽ đến ở @sec:a-small-table. Chúng đỡ việc cho bạn, còn ý nghĩa thì không đổi.
:::

## Diện tích là gì {#sec:are-units}

Diện tích trên trang giấy có đơn vị xentimét vuông. Diện tích dưới đường cong của nước đá có đơn vị jun. Cái nào đúng? Bạn có thể đếm ô vuông trên giấy, nhưng giấy có ô lớn hơn sẽ cho một con số khác cho cùng lượng nhiệt ấy. Điều đáng kể là điều các trục nói: *đơn vị của độ cao nhân với đơn vị của bề rộng*. @fig:are-units-of-areas có sáu cặp mà bạn sẽ gặp.

::: figure fig:are-units-of-areas {fig=f1-05-units-of-areas width=1}
Sáu đồ thị của hoá học, và diện tích dưới mỗi đường là gì.
:::

Hãy đọc hàng thứ ba. Tốc độ có đơn vị mol/(L s). Nhân với giây thì giây giản ước, còn lại mol/L: nồng độ đã phản ứng. Bằng cách ấy, nhiều khi bạn đoán được diện tích có nghĩa gì trước cả khi hiểu đồ thị. Và nếu tích của hai đơn vị không có nghĩa thì diện tích cũng không có nghĩa. Diện tích dưới đồ thị pH theo thời gian có đơn vị thời gian, và không có gì trong dung dịch ứng với nó.

::: check chk:strips
1. Nhiệt dung của khối nước đá là 28,25 J/K ở 200 K và 29,52 J/K ở 210 K. Nhiệt cho bước này nằm giữa hai con số nào?
2. Bạn muốn biết nhiệt từ 20 K đến 270 K, với khoảng hở nhỏ hơn 100 J. Bạn cần bao nhiêu dải? Hãy dùng @eq:are-gap.
3. Một bộ pin cho dòng điện giảm từ 2,0 A xuống 0,5 A trong 3 giờ. Điện tích đi qua nhiều nhất có thể là bao nhiêu, và ít nhất là bao nhiêu? Diện tích dưới đường cong cho biết điều gì?
4. Một người bạn vẽ đường cong của nước đá ra giấy lớn gấp đôi theo cả hai chiều. Diện tích tính bằng xentimét vuông thay đổi thế nào? Còn nhiệt?
:::

Giờ bạn đã đi được từ độ cao đến diện tích, từng dải một. Còn từ diện tích trở về độ cao? Đường ấy ngắn, và nhờ nó mà phần lớn các dải trở nên không cần thiết.
