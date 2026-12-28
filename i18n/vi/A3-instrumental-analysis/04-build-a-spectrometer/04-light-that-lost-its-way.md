---
title: Ánh sáng đi lạc
source: content/A3-instrumental-analysis/04-build-a-spectrometer/04-light-that-lost-its-way.md
source_hash: f737cb92
translator: agent:vi-2026-12
reviewed_by: ""
---

## Vì sao đen không phải là đen? {#sec:grt-lost-light}

Hãy đặt một cốc nước đỏ vào ánh sáng rồi nhìn phổ. Màu lục và màu lam đã biến mất. Ở chỗ của chúng là một dải tối. Hãy chụp một bức ảnh và đọc dải tối ấy bằng chương trình của bạn. Con số ở đó nhỏ, nhưng không bằng 0.

Vì sao không? Có thể nước vẫn cho lọt một ít màu lục. Nhưng hãy làm nước đỏ gấp đôi, rồi lại gấp đôi. Con số giảm một lúc, rồi đứng lại. Có thứ gì đó đến được chỗ ấy mà nước không chặn được. Nó chưa bao giờ là màu lục.

::: figure fig:grt-lost {fig=a3-04-where-stray-light-comes-from width=1}
Năm cách để ánh sáng đến sai chỗ. 1: lọt dưới nắp hộp. 2: đi vòng quanh cốc. 3: từ vách trong của hộp. 4: từ bụi và vết xước trên tấm phim. 5: từ các mép của khe. Các đường nét đứt là ánh sáng đã đi lạc.
:::

Bạn biết điều này từ A1 với tên *ánh sáng lạc* (@def:bee-stray-light): ánh sáng được đếm ở một chỗ không phải của nó. @fig:grt-lost vẽ các con đường của nó. Một ít lọt vào dưới nắp. Một ít đi vòng quanh cốc chứ không đi qua cốc. Một ít đập vào vách hộp, và bìa trắng hắt nó trở lại máy ảnh. Và không tấm phim nào hoàn hảo: mỗi vết xước, mỗi hạt bụi đều gửi một ít ánh sáng đi mọi hướng.

Giả sử tỉ phần $s$ của ánh sáng đầy đủ luôn đến nơi, dù có vật gì chắn đường. Khi ấy một độ hấp thụ $A$ được đọc thành

$$ A_\text{đọc} = -\log_{10}\!\left((1-s)\,10^{-A} + s\right) . $$ {#eq:grt-stray}

::: example ex:grt-one-percent (Một phần trăm làm gì?)
Một máy có 1 phần trăm ánh sáng lạc. Nó cho thấy gì khi độ hấp thụ thật là 1, 2 và 3?

*Với 1*, ánh sáng là $0{,}99 \times 0{,}100 + 0{,}01 = 0{,}109$, và số đọc là 0,963.

*Với 2*, nó là $0{,}99 \times 0{,}0100 + 0{,}01 = 0{,}0199$, và số đọc là 1,70.

*Với 3*, số đọc là 1,96.

*Khi màu cứ đậm mãi*, phần thứ nhất tiến về 0. Ánh sáng dừng ở 0,01 và số đọc dừng ở 2,00.

*Có hợp lí không?* Từ 2 đến 3, ánh sáng thật giảm còn một phần mười, mà số đọc chỉ nhích một phần tư. Máy đã gần như mù, vậy mà nó vẫn in ra ba chữ số.
:::

::: figure fig:grt-roof {fig=a3-04-roof-of-the-absorbance width=1}
Độ hấp thụ mà một máy cho thấy, theo độ hấp thụ thật, với ba tỉ phần ánh sáng lạc. Đường cong nào cũng rời đường thẳng từ sớm và kết thúc dưới một cái trần. Tính từ @eq:grt-stray.
:::

| Ánh sáng lạc | $A=0{,}5$ | $A=1$ | $A=1{,}5$ | $A=2$ | $A=3$ | Trần |
| --- | --: | --: | --: | --: | --: | --: |
| 0,1 phần trăm | 0,499 | 0,996 | 1,487 | 1,959 | 2,70 | 3,0 |
| 1 phần trăm | 0,491 | 0,963 | 1,384 | 1,701 | 1,96 | 2,0 |
| 5 phần trăm | 0,455 | 0,839 | 1,097 | 1,225 | 1,29 | 1,3 |

Trần nằm ở $-\log_{10} s$, và hễ biết $s$ là bạn biết trần cao bao nhiêu. Khoảng dưới trần còn quan trọng hơn. Với 5 phần trăm, như trong một cái hộp có nắp không kín, độ hấp thụ 1 đã bị đọc thành 0,84. Đường chuẩn cong đi, và nó luôn cong xuống.

Cái gì giúp được? Bóng tối. Hãy sơn đen bên trong hộp, hoặc lót giấy đen. Dán băng dính lên mọi kẽ hở. Đặt một khung bìa đen quanh cốc, để ánh sáng buộc phải đi qua nước. Đừng chạm ngón tay vào tấm phim. Chẳng việc nào trong số này tốn tiền, và với một dải tối thì chúng giúp được nhiều hơn bất cứ máy ảnh nào.

## Hai màu ở cùng một chỗ {#sec:grt-second-order}

Có một loại ánh sáng sai chỗ mà không lớp sơn đen nào chặn được. Nó đến từ chính cách tử, và nó theo đúng quy tắc.

Hãy nhìn lại quy tắc: $d\sin\theta = m\lambda$. Một hướng không xác định một bước sóng. Nó xác định tích $m\lambda$. Ánh sáng đỏ 700 nm ở bậc một có tích 700. Ánh sáng 350 nm ở bậc hai cũng thế. Chúng rời cách tử theo cùng một hướng và rơi vào cùng một chỗ.

::: example ex:grt-second-order (Vị khách ở bậc hai)
Một máy đọc từ 400 đến 1000 nm với một cách tử có 500 vạch trong một milimét. Nó đang đặt ở 800 nm. Ánh sáng nào khác cũng đến đó, và có thể làm gì?

*Vị khách.* Ở bậc hai $2\lambda = 800$ nm, vậy $\lambda = 400$ nm. Ở bậc ba thì là 267 nm. Cả hai đều rời đi ở góc có $\sin\theta = 800/2000 = 0{,}4$, tức 23,6°.

*Có thể làm gì.* Hai ánh sáng có cùng hướng nhưng không cùng màu. Vậy một tấm lọc tách được chúng: một miếng kính cam cho 800 nm đi qua và chặn 400 nm (@fig:grt-second-order).

*Có hợp lí không?* Trong cái hộp của bạn, bậc hai bắt đầu ở 131 mm, nơi có ánh sáng tím 400 nm. Thang đo của bạn hết ở 130 mm. Với mắt người, vốn nhìn được từ 400 đến 700 nm, bậc một không có khách.
:::

::: figure fig:grt-second-order {fig=a3-04-second-order-on-first width=1}
Trên: ánh sáng 400 nm ở bậc hai chồng lên ánh sáng hồng ngoại 800 nm ở bậc một. Dưới: một tấm lọc cam đặt trước cách tử lấy ánh sáng 400 nm đi, và chỉ còn một thứ ánh sáng. Các hướng được tính cho khoảng cách khe 2000 nm.
:::

Một máy đi quá 700 nm có sẵn những tấm lọc như thế bên trong, gắn trên một cái bánh xe nhỏ. Khi máy chạy qua một phổ, bạn có thể nghe một tiếng tách. Nó vừa đưa tấm lọc tiếp theo vào ánh sáng. Nếu tấm lọc thiếu hoặc đã cũ, máy cho thấy một dải ở chỗ mà chất không có dải nào.

::: check chk:grt-guest
Một máy không có tấm lọc đang đặt ở 760 nm. Đèn phát ra ánh sáng từ 350 nm trở lên. Bước sóng nào khác cũng đến? Mẫu lấy đi mọi ánh sáng dưới 450 nm. Số đọc ở 760 nm có vì thế mà thay đổi không?
:::

## Tìm ánh sáng lạc của chính bạn {#sec:grt-find-stray}

Làm sao tìm tỉ phần $s$ của một máy? Hãy bảo nó đo một thứ đen với một màu và trong với các màu khác. Khi ấy mọi ánh sáng đến ở màu này đều là ánh sáng lạc.

::: figure fig:grt-dark-cup {fig=a3-04-test-with-a-dark-cup width=1}
Phép thử. Bên trái là một cốc nước trong: ánh sáng ở một chỗ của thang đo được gọi là 100 phần trăm. Bên phải là một cốc có nhiều màu thực phẩm đỏ đến mức màu lục không đi qua được. Thứ mà chỗ ấy vẫn cho thấy là ánh sáng lạc. Một mô hình với 2 phần trăm.
:::

Trong hộp của bạn, màu thực phẩm đỏ thật đậm làm việc này cho màu lục (@fig:grt-dark-cup). Hãy đọc chỗ tối nhất của dải, đổi giá trị ra phần ánh sáng, rồi chia cho cùng chỗ ấy trong ảnh của nước trong. Nếu bạn được 0,02 thì ở đó cái hộp có 2 phần trăm ánh sáng lạc, và nó không bao giờ cho thấy quá 1,7.

Làm sao biết cốc đã đủ tối? Bằng phép thử ở mục đầu: thêm màu. Nếu con số không đổi nữa, màu đã làm hết những gì nó làm được.

Đừng thử bằng một miếng bìa đen chắn trước khe. Khi ấy *không* ánh sáng nào vào, cả màu đỏ cũng không, mà chính màu đỏ mới là thứ đi lạc và rơi vào chỗ của màu lục. Với miếng bìa, bạn chỉ tìm được phần lọt vào dưới nắp. Biết điều đó cũng có ích. Nếu làm cả hai phép thử, bạn biết phần nào do cái nắp và phần nào do tấm phim và các vách.

::: check chk:grt-dark-or-stray
@fig:grt-check-dark cho thấy ánh sáng mà hai cái cốc để đi qua. Ở một cốc, dải có đáy phẳng. Đó là cốc nào, và cái đáy ấy cho bạn biết điều gì? Bạn sẽ tìm độ hấp thụ thật của cốc này bằng cách nào?
:::

::: figure fig:grt-check-dark {fig=a3-04-check-dark-or-stray width=1}
Dùng cho @chk:grt-dark-or-stray. Cả hai cốc được đo bằng cùng một máy mô hình.
:::
