---
title: Bài tập
source: content/P6-statistical-thermodynamics/07-equilibrium-from-spectra/exercises.md
source_hash: c0a40311
translator: agent:vi-2026-12
reviewed_by: ""
---

Dùng $R = 8{,}314$ J/(mol K). Các hằng số của thiên nhiên có ở phần đầu tập sách. Các sàn được tính từ những nguyên tử rời, và $\Delta E_0$ luôn là nhiệt ở 0 K. Mọi chất khí trong các bài này chỉ có trên giấy.

## Những bước đầu tiên

::: exercise exr:keq-unequal-heaps {level=1 kind=computation}
**Đếm trước đã.** Hai thẻ HH và một thẻ DD được cắt đôi. Bạn có bốn nửa mang chữ H và hai nửa mang chữ D.

*(a)* Có bao nhiêu cách dán sáu nửa thành từng cặp?

*(b)* Trong bao nhiêu cách thì hai chữ D gặp nhau?

*(c)* Trung bình có bao nhiêu thẻ HD?

*(d)* Bây giờ lấy 60 thẻ HH và 40 thẻ DD. Bạn dự đoán mỗi loại có bao nhiêu thẻ, và hằng số là bao nhiêu? Hai chồng không bằng nhau thì có sao không?
:::

::: exercise exr:keq-chlorine {level=1 kind=context views=true}
Trong 100 nguyên tử chlorine (clo), 76 nguyên tử có khối lượng 35 và 24 nguyên tử có khối lượng 37 [@nistisotopes2015]. Khí chlorine là $\ce{Cl2}$. Một máy đo phổ khối lượng xếp các phân tử của nó theo khối lượng (@fig:keq-chlorine).

*(a)* Hãy coi đó là ba phần tư và một phần tư. Vẽ một hình vuông với nguyên tử bên trái và nguyên tử bên phải, rồi tìm phần của các khối lượng 70, 72 và 74.

*(b)* Tính hằng số của $\ce{^35Cl2 + ^37Cl2 <=> 2 ^35Cl^37Cl}$ từ các phần ấy.

*(c)* Các tổng cho 3,9999 ở 300 K. Vì sao nó gần các tấm thẻ đến thế, còn HD thì không?
:::

::: figure fig:keq-chlorine {fig=p6-07-problem-chlorine-isotopes width=1}
Ba loại phân tử chlorine, và một hình trống dành cho phần của ba khối lượng.
:::

::: exercise exr:keq-heavy-nitrogen {level=1 kind=computation}
$\ce{^14N2 + ^15N2 <=> 2 ^14N^15N}$. Khối lượng của các nguyên tử là 14,0031 và 15,0001 [@nistisotopes2015].

*(a)* Tính thừa số của các khối lượng với sáu chữ số.

*(b)* Chuyển động quay cho 3,99528, và sàn của sản phẩm nằm cao hơn 4,10 J/mol. Ở 300 K, $K$ là bao nhiêu?

*(c)* Còn ở 77,4 K? Phần của chuyển động quay vẫn như cũ.

*(d)* Ở nhiệt độ phòng, HD lệch khỏi số 4 là 0,74. Nitơ lệch bao nhiêu?
:::

::: exercise exr:keq-one-kilojoule {level=1 kind=computation}
Có người tính một hằng số, và cái sàn sai 1,0 kJ/mol.

*(a)* $K$ sai mấy lần ở 298 K, ở 1000 K và ở 2000 K?

*(b)* Bạn phải biết cái sàn chính xác đến đâu để $K$ ở 298 K sai không quá 10 %? Còn ở 1000 K?

*(c)* Một liên kết 400 kJ/mol đứt ra. Câu trả lời của bạn cho (b) ở 298 K là bao nhiêu phần của nó?
:::

## Hai ý cùng một lúc

::: exercise exr:keq-hd-fifty {level=2 kind=computation}
HD ở 50 K. Dùng các con số của @lab:keq-hd-on-one-card.

*(a)* Tính các số hạng của ba cái tổng. Bạn cần bao nhiêu số hạng?

*(b)* $K$ là bao nhiêu?

*(c)* Khi số nguyên tử H bằng số nguyên tử D, bao nhiêu phần của các phân tử là $\ce{HD}$?

*(d)* Ở 10 K, trong cả ba cái tổng chỉ còn lại $J = 0$. Lúc này $K$ là bao nhiêu? Ở 0 K thì điều gì xảy ra?
:::

::: exercise exr:keq-iodine-thin {level=2 kind=computation}
Iodine ở 1000 K có $K = 3{,}10\times10^{-3}$.

*(a)* Phần phân tử đã tách là bao nhiêu ở 0,1 bar, và bao nhiêu ở 0,01 bar?

*(b)* Ở áp suất nào thì đúng một nửa đã tách?

*(c)* Trong trường hợp của (b), áp suất của $\ce{I}$ và của $\ce{I2}$ là bao nhiêu? Đặt chúng vào $K$.

*(d)* Bạn thêm argon và giữ nguyên thể tích. Phần đã tách thay đổi thế nào?
:::

::: exercise exr:keq-heat-of-splitting {level=2 kind=computation}
Nhiệt của $\ce{I2 <=> 2 I}$ ở nhiệt độ cao. Ở 0 K, nó là 148,82 kJ/mol.

*(a)* Dùng @eq:keq-vant-hoff. Ở $T$, một mol nguyên tử có bao nhiêu năng lượng tính từ sàn của nó, và một mol phân tử có bao nhiêu? Coi chuyển động quay là ấm, và $\theta_\mathrm{v} = 307$ K.

*(b)* Chỉ ra rằng $\Delta H^\circ = \Delta E_0 + \tfrac32RT - U_\mathrm{vib}$. Tính nó cho 1273 K.

*(c)* Lấy các hằng số đo được ở 900 và 1100 °C trong bảng ở @sec:keq-quartz. Từ hai số ấy, bạn được nhiệt bao nhiêu?

*(d)* (b) và (c) có khớp nhau không? Tỉ số của hai hằng số phải sai bao nhiêu?
:::

::: exercise exr:keq-para-as-reaction {level=2 kind=context}
Hãy coi hydrogen para và hydrogen ortho là hai chất: $\text{para} \rightleftharpoons \text{ortho}$, với $\theta_\mathrm{r} = 85{,}35$ K.

*(a)* $\Delta E_0$ là bao nhiêu?

*(b)* Những phần nào của @eq:keq-ratio giống nhau ở cả hai?

*(c)* Tính $K$ ở 77,36 K. So với @law:oph-equilibrium-share.

*(d)* $K$ ở giới hạn nóng là bao nhiêu? Đó là một cái giá hay một con số?
:::

::: exercise exr:keq-is-it-a-test {level=2 kind=data}
**Đây có phải là một phép thử không?** Một bảng nhiệt [@cox1989] ghi cho 298,15 K:

| | nhiệt tạo thành, kJ/mol | entropy, J/(K mol) |
| ------------ | -----: | -----: |
| $\ce{HI}$ | 26,50 | 206,590 |
| khí $\ce{I2}$ | 62,42 | 260,687 |
| $\ce{H2}$ | 0 | 130,680 |

*(a)* Tính $\Delta G^\circ$ và $K$ của $\ce{H2 + I2 <=> 2 HI}$.

*(b)* Các tổng của chúng tôi cho 617. Khớp tốt đến mức nào?

*(c)* Có người viết: "Lí thuyết đã được xác nhận trong vòng một phần trăm." Bạn hỏi người ấy điều gì?

*(d)* Bạn sẽ đưa cho người ấy xem những con số nào của chương này?
:::

::: exercise exr:keq-hot-nitrogen {level=2 kind=computation}
Không khí được làm nóng đến 3000 K. Các phân tử nitơ của nó có tách ra không? $\ce{N2 <=> 2 N}$ có $\Delta E_0 = 941{,}6$ kJ/mol. Mức thấp nhất của nguyên tử có bốn trạng thái. Một phân tử có 524 trạng thái quay và 1,49 trạng thái dao động đang mở.

*(a)* Tính số trạng thái mở của một nguyên tử và của một phân tử ở 1 bar.

*(b)* $K$ là bao nhiêu?

*(c)* Nitơ có áp suất 0,8 bar. Bao nhiêu phần đã tách?

*(d)* Ở 6000 K, $K$ là 0,054. Nó đã tăng bao nhiêu lần? Phần nào trong hai phần của nó đã làm việc ấy?
:::

::: exercise exr:keq-stiff-and-loose {level=2 kind=context views=true}
Một phân tử có một dạng cứng X và một dạng lỏng lẻo Y. Y nằm cao hơn 2,0 kJ/mol. Một chuyển động khác nhau ở hai dạng: các bậc của nó là 200 cm⁻¹ trong X và 50 cm⁻¹ trong Y, và cả hai là lò xo. (Các con số do chúng tôi đặt ra.)

*(a)* Vẽ hai cái thang trên cùng một cái sàn, đến 800 cm⁻¹.

*(b)* Tính phần của Y ở 100 K và ở 300 K. Một cm⁻¹ là 1,4388 K.

*(c)* Ở giới hạn nóng, phần của Y là bao nhiêu?

*(d)* Vẽ một trăm phân tử ở 100 K và ở 300 K bằng những chấm có hai màu.
:::

## Cho một buổi tối dài

::: exercise exr:keq-four {level=3 kind=derivation}
Vì sao giới hạn nóng là số 4. Lấy các phân tử AB có độ dài liên kết $r$ và hằng số lực $k_\mathrm{f}$. Cả hai đều như nhau với mọi đồng vị.

*(a)* Viết giới hạn nóng của chuyển động bay, quay và dao động, và chỉ giữ lại những gì phụ thuộc vào các khối lượng $m_\mathrm{A}$ và $m_\mathrm{B}$. Khối lượng chung là $M = m_\mathrm{A} + m_\mathrm{B}$, còn khối lượng rút gọn của cặp là $\mu = m_\mathrm{A}m_\mathrm{B}/M$.

*(b)* Nhân lại. Chỉ ra rằng $q$ tăng theo $(m_\mathrm{A}m_\mathrm{B})^{3/2}/s$.

*(c)* Đặt điều này vào $K$ của $\ce{A2 + B2 <=> 2 AB}$. Còn lại gì?

*(d)* Bạn đã không dùng phần nào của @eq:keq-ratio, và vì sao?

*(e)* Các định luật Newton nói rằng khối lượng không ảnh hưởng đến *chỗ đứng* của các nguyên tử. Ở đây bạn thấy điều đó ở đâu?
:::

::: exercise exr:keq-three-hydrogens {level=3 kind=derivation}
Những phân tử lớn hơn, trên các tấm thẻ.

*(a)* Nước và nước nặng: $\ce{H2O + D2O <=> 2 HDO}$. Tìm giới hạn nóng bằng @eq:keq-hot-limit, rồi làm lại bằng các tấm thẻ.

*(b)* Ammonia (amoniac) có ba chỗ: $\ce{NH3 + ND3 <=> NH2D + NHD2}$. Hãy cắt và xáo các chữ cái. HHD đến thường xuyên gấp mấy lần HHH? Giới hạn nóng là bao nhiêu?

*(c)* Ba chữ cái A, B và C, mỗi phân tử có hai chỗ: $\text{AB} + \text{AC} \rightleftharpoons \text{AA} + \text{BC}$. Hằng số của các tấm thẻ là bao nhiêu?

*(d)* Có người nói: "Phân tử đối xứng hiếm hơn, vì thiên nhiên không thích đối xứng." Hãy sửa câu này.
:::

::: exercise exr:keq-floor-from-bulbs {level=3 kind=data}
Hãy dùng các bình của Bodenstein để tìm cái sàn của hydrogen iodide. Các tổng của chúng tôi cho tỉ số các trạng thái mở của $\ce{H2 + I2 <=> 2 HI}$, có kể khối lượng, và không kể cái sàn:

| °C | 283 | 328 | 356 | 393 | 427 | 443 | 508 |
| --------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $K$ đo được | 84,5 | 74,1 | 68,5 | 59,6 | 52,9 | 50,4 | 39,8 |
| tỉ số các trạng thái | 15,73 | 14,91 | 14,44 | 13,88 | 13,41 | 13,20 | 12,45 |

*(a)* Mỗi nhiệt độ cho một $\Delta E_0$ riêng. Hãy tính bảy giá trị ấy.

*(b)* Nếu cả lí thuyết lẫn phép đo đều hoàn hảo thì chúng phải thế nào? Thực ra chúng thế nào?

*(c)* Hãy nêu một giá trị với một sai số thành thật, rồi so với −8,15 kJ/mol trong bảng nhiệt.

*(d)* Bạn cũng có thể vẽ $\ln K$ theo $1/T$ rồi lấy độ dốc. Cách nào dùng được nhiều hơn những gì bạn biết?
:::

::: exercise exr:keq-left-of-the-atoms {level=3 kind=derivation}
Ở giới hạn nóng, các khối lượng cũng triệt tiêu khi có liên kết *mới* sinh ra. Khi ấy còn lại các độ dài $r$ và các hằng số lực $k_\mathrm{f}$.

*(a)* Đi tiếp từ @exr:keq-four và chỉ ra rằng với $\ce{H2 + I2 <=> 2 HI}$
$$ K_\text{nóng} = 4\;\frac{r_\mathrm{HI}^4}{r_\mathrm{H_2}^2\,r_\mathrm{I_2}^2}\;\frac{\sqrt{k_\mathrm{H_2}k_\mathrm{I_2}}}{k_\mathrm{HI}}. $$ {#eq:keq-left}

*(b)* Phổ cho các độ dài 74,1; 266,6 và 160,9 pm, và cho các lò xo 575; 172 và 314 N/m, theo thứ tự $\ce{H2}$, $\ce{I2}$, $\ce{HI}$. $K_\text{nóng}$ là bao nhiêu?

*(c)* Phần nào trong con số của bạn làm nó lớn hơn 4?

*(d)* Ở 700 K, $K$ là 54. Phần còn lại từ đâu ra? Hãy nêu hai lí do.

*(e)* Bạn có tìm thấy con số này trong một cái bình ở 20 000 K không?
:::

::: exercise exr:keq-sodium-star {level=3 kind=estimation}
Trong chất khí của một ngôi sao nóng, một nguyên tử natri có thể mất electron: $\ce{Na <=> Na+ + e-}$. Cái giá là 5,139 eV [@linstrom2026]. Hãy coi các electron là một chất khí nữa. Electron có khối lượng $5{,}486\times10^{-4}$ u và hai trạng thái spin. Mức thấp nhất của nguyên tử có hai trạng thái, của ion có một.

*(a)* Những phần nào của @eq:keq-ratio triệt tiêu? Còn lại gì?

*(b)* Tính $K$ ở 5000 K và ở 6000 K.

*(c)* Trong một lớp của ngôi sao, các electron có áp suất $1\times10^{-5}$ bar. (Con số này do chúng tôi đặt ra.) Cứ một nguyên tử thì có bao nhiêu ion, ở 5000 K và ở 6000 K?

*(d)* Ở 6000 K, $kT$ bằng một phần mười cái giá. Vì sao gần như mọi nguyên tử đều đã thành ion?
:::

::: exercise exr:keq-frozen-gas {level=3 kind=estimation}
Một cái bình trên giấy đến từ một nơi không rõ. Trong bình có số nguyên tử H bằng số nguyên tử D, và 45,9 % số phân tử là HD. (Con số này do chúng tôi đặt ra.)

*(a)* $K$ là bao nhiêu, và chất khí này đã yên ở nhiệt độ nào? Dùng bảng ở @sec:keq-cold-and-hot.

*(b)* Phần HD được biết đến $\pm0{,}5$ %. Bạn biết nhiệt độ chính xác đến đâu?

*(c)* Một bình khác có 49,8 %. Bạn nói được gì?

*(d)* Muốn cái nhiệt kế này chạy đúng thì ba điều gì phải đúng?

*(e)* Bạn sẽ dùng nó giữa những nhiệt độ nào?
:::
