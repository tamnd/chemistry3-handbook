---
title: Đọc một phổ thế nào
source: content/P5-molecular-spectroscopy/01-what-can-a-molecule-do-with-light/05-how-to-read-a-spectrum.md
source_hash: 7656c91d
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy mở bốn cuốn sách về bốn loại phổ. Trong cuốn thứ nhất, các vạch đứng lên như cỏ. Trong cuốn thứ hai, chúng treo xuống như những cột băng, và các con số bên dưới chạy ngược. Cuốn thứ ba có một ngọn đồi rộng, và cuốn thứ tư có các đỉnh nhưng trên cả hai trục không có ánh sáng, chỉ có electron. Bốn hình ấy có thể đều là của cùng một chất khí.

Không ai định trước chuyện này. Mỗi nghề vẽ những phổ đầu tiên theo cách những chiếc máy đầu tiên của mình vẽ. Bạn sống được với nó, nếu bạn hỏi bốn câu trước khi nhìn vào bất cứ đỉnh nào.

## Lên hay xuống? {#sec:wlt-up-or-down}

Hãy bắt đầu với trục đứng. Máy so ánh sáng đi qua với ánh sáng đi vào. Phần đi qua là $I/I_0$. Với 40 photon trong 100, nó bằng 0,40, tức là 40 phần trăm. Tập A1 gọi nó là độ truyền qua (@def:bee-transmittance). Trên một đường cong như thế, vạch treo xuống.

Cách chọn kia là độ hấp thụ (@def:sol-absorbance),
$$ A = -\log_{10}\frac{I}{I_0}, $$ {#eq:wlt-absorbance}
và trên đường cong này, chính vạch ấy đứng lên. Với 40 phần trăm, độ hấp thụ bằng 0,40, đó chỉ là sự tình cờ của con số. Với 10 phần trăm nó bằng 1, với 1 phần trăm nó bằng 2.

::: figure fig:wlt-transmittance-and-absorbance {fig=p5-01-transmittance-and-absorbance width=1}
Cùng ba vạch, vẽ hai lần. Ở trên là phần đi qua. Ở dưới là độ hấp thụ. Vạch thứ ba có số phân tử trong ánh sáng nhiều gấp mười vạch thứ hai, và chỉ đường cong ở dưới nói điều đó. Các vạch là tự nghĩ ra.
:::

Cách nào tốt hơn? Đường ở trên cho thấy điều mà đầu dò thấy. Nhưng số phân tử gấp đôi không lấy lượng ánh sáng gấp đôi, vì nửa thứ hai đứng trong bóng của nửa thứ nhất. Lôgarit sửa chuyện ấy: số phân tử gấp đôi, độ hấp thụ gấp đôi. Vì vậy, từ đây về sau, tập sách này vẽ các dải hồng ngoại đứng lên, theo độ hấp thụ.

Có một giới hạn, và máy giấu nó đi. Ở độ hấp thụ 3, chỉ một photon trong một nghìn đi qua. Khi ấy đầu dò thấy chủ yếu là nhiễu của chính nó và ánh sáng đi lạc (@def:bee-stray-light), và ngọn của một đỉnh như thế không nói gì với bạn.

## Cái bóng của một phân tử {#sec:wlt-shadow}

Độ hấp thụ thuộc về một cái ống có ít khí bên trong. Lấy ống dài hơn thì nó thay đổi. Vậy cái gì thuộc về chính phân tử?

Hãy nghĩ mỗi phân tử là một cái đĩa đen nhỏ trong chùm sáng. Nếu có ít đĩa thì phần ánh sáng mà chúng lấy là phần diện tích mà chúng che. Diện tích này là một con số cho một phân tử.

::: definition def:wlt-cross-section (Tiết diện hấp thụ) {lean="none: một định nghĩa"}
**Tiết diện hấp thụ** $\sigma$ của một phân tử, với ánh sáng có đúng một giá trị số sóng, là diện tích của cái bóng sẽ lấy lượng ánh sáng bằng lượng mà phân tử lấy. Đơn vị của nó là cm² cho mỗi phân tử. Với $n$ phân tử trong mỗi xentimét khối và một quãng đi dài $l$ xentimét,
$$ I = I_0\,\mathrm{e}^{-n\sigma l}. $$ {#eq:wlt-cross-section}
:::

Đây là định luật Beer và Lambert (@law:bee-beer-lambert) dành cho những người đếm phân tử thay vì đếm mol. Muốn đổi qua lại, hãy so hai định luật. Một mol trong một lít là $6{,}022\times 10^{20}$ phân tử trong một xentimét khối, và giữa hai loại lôgarit có hệ số $\ln 10 = 2{,}303$. Vậy
$$ \sigma = \frac{1000\,\ln 10}{N_\mathrm{A}}\;\varepsilon = \qty{3.82e-21}{}\,\varepsilon , $$ {#eq:wlt-shadow}
với $\sigma$ tính bằng cm² và $\varepsilon$ tính bằng L/(mol cm).

::: example ex:wlt-shadow-of-a-molecule (Cái bóng của một chất nhuộm)
Một chất nhuộm mạnh có $\varepsilon = 10^5$ L/(mol cm) ở đỉnh dải của nó. Cái bóng của nó lớn bao nhiêu, và có lớn bằng phân tử không?

*Cái bóng.* $\sigma = 3{,}82\times 10^{-21} \times 10^5 = 3{,}82\times 10^{-16}$ cm². Một ångström là $10^{-8}$ cm, vậy một ångström vuông là $10^{-16}$ cm², và cái bóng là 3,8 Å². Một cái đĩa tròn có diện tích ấy có bán kính 1,1 Å.

*Phân tử.* Một vòng phẳng gồm sáu nguyên tử carbon đã che nhiều hơn thế, mà một chất nhuộm có vài vòng. Vậy ngay cả một chất nhuộm mạnh cũng chỉ bắt được một phần ánh sáng đi qua diện tích của chính nó.

*Cùng con số ấy theo cách thứ hai.* Hãy lấy một lớp có $n\sigma l$ bằng 0,916, tức là $-\ln 0{,}40$. Nó cho 40 phần trăm đi qua. Độ hấp thụ của nó là $0{,}916/2{,}303 = 0{,}398$, và $-\log_{10} 0{,}40 = 0{,}398$. Hai định luật khớp nhau.
:::

Cái đĩa chỉ là một hình ảnh. Sóng của ánh sáng xanh lục dài gấp vài trăm lần phân tử, và ở ánh sáng không có gì sắc nét như mép của một cái đĩa. Hơn nữa, cái bóng không có kích thước cố định. Nó có thể lớn ở số sóng này, mà chỉ cách một vạch sắc nét 0,01 cm⁻¹ thì đã gần bằng 0. Với một vạch hẹp trong một chất khí loãng, cái bóng ở đỉnh vạch có thể lớn hơn chính phân tử. Chương 2 hỏi *diện tích dưới* cả đường cong nói gì, và đó là câu hỏi hay hơn.

## Trái hay phải? {#sec:wlt-left-or-right}

Bây giờ đến trục nằm ngang. Nó có thể ghi nanômét, micrômét, số sóng, gigahéc hay electronvolt. Bạn đổi được tất cả sang nhau. Nhưng trước hết hãy tìm đầu trục có các photon giàu năng lượng.

- Trên trục ghi bước sóng, photon giàu nằm ở các số *nhỏ*, tức là bên trái.
- Trên trục ghi tần số, số sóng hay năng lượng, photon giàu nằm ở các số *lớn*.
- Trong phổ hồng ngoại thường dùng trong thực tế, số sóng chạy từ phải sang trái, từ 4000 ở bên trái đến 400 ở bên phải. Vậy ở đây photon giàu cũng nằm bên trái. Những chiếc máy đầu tiên có thang bước sóng, và thói quen ấy ở lại.

::: figure fig:wlt-axis-that-runs-backwards {fig=p5-01-axis-that-runs-backwards width=1}
Chiếc lược của carbon monoxide trên ba trục, kèm một mũi tên chỉ về phía nhiều năng lượng hơn. Ở trên, vẽ theo bước sóng. Ở giữa, vẽ theo số sóng từ phải sang trái, như trong thực tế. Ở dưới, vẽ theo số sóng từ trái sang phải, như trong những hình của tập sách này dùng để giải thích một định luật. Các vị trí là số đo [@plyler1960], còn độ sâu và chín vị trí mà bảng bỏ qua là tính ra.
:::

Trong tập sách này, mỗi trục loại ấy có một mũi tên kèm chữ "nhiều năng lượng hơn". Các sách khác không có, vậy hãy tự vẽ thêm bằng bút chì.

Có một cái bẫy đáng được cảnh báo. Những bước bằng nhau trên thang bước sóng không phải là những bước bằng nhau của năng lượng. Một dải trông hẹp ở 200 nm có thể rộng hơn, tính theo năng lượng, so với một dải trông rộng ở 800 nm. Khi muốn so các bề rộng hay các khoảng cách, trước hết hãy đổi sang số sóng.

## Máy đo gì, và máy tính gì? {#sec:wlt-what-the-machine-did}

Chưa đầu dò nào từng đo độ hấp thụ. Nó đo xem có bao nhiêu ánh sáng đến nơi. Đường cong ấy xấu xí: nó có ngọn đồi của đèn, những chỗ lõm của thuỷ tinh hay của gương, và các vạch của nước và carbon dioxide (cacbon đioxit) trong không khí của căn phòng. Máy ghi một đường cong như thế hai lần, một lần không có mẫu và một lần có mẫu. Rồi nó chia, và mọi thứ chung cho cả hai lần đều triệt tiêu (@fig:wlt-what-the-machine-did).

::: figure fig:wlt-what-the-machine-did {fig=p5-01-what-the-machine-did width=1}
Từ hai đường cong xấu xí đến một đường cong sạch. Hai đường cong thô là đo được, còn phần đi qua và độ hấp thụ là tính từ chúng. Các đường cong là tự nghĩ ra.
:::

Vậy một phổ là một thương. Nếu có thứ gì trong chùm sáng thay đổi giữa hai lần chạy, nó ở lại trong kết quả thành một vạch giả. Hơi thở trước máy là đủ, và nó thậm chí có thể cho một đỉnh quay sai chiều. Khi thấy một vạch lạ, hãy hỏi xin hai đường cong thô.

Ngay cả đường cong thô cũng có thể là một tổng do máy tính cộng lại. Trong phần lớn máy hồng ngoại ngày nay, đầu dò không thấy màu nào cả, chỉ thấy một tín hiệu thay đổi khi một tấm gương di chuyển. Chương 12 kể làm sao một phổ đi ra từ đó.

Không phải phổ nào cũng cần một lần chạy không có mẫu. Một ngọn đèn hay một ngọn lửa được đo bằng chính ánh sáng của nó. Và khi ánh sáng đánh bật electron, máy xếp các electron theo tốc độ rồi đếm chúng.

## Bốn phổ của một chất khí {#sec:wlt-four-spectra}

Bây giờ hãy đọc. Đây là bốn phổ của carbon monoxide, mỗi việc một phổ.

::: figure fig:wlt-four-spectra {fig=p5-01-four-spectra-one-page width=1}
Bốn việc của một phân tử, mỗi việc vẽ trên các trục của nghề mình. Các vạch quay được tính từ các hằng số, các vị trí của chiếc lược là số đo [@plyler1960], trừ chín vị trí tính ra, còn các bậc ở tử ngoại xa và ba năng lượng của electron bị mất được vẽ từ các hằng số và giá trị của [@nistwebbookco2026]. Các độ cao chỉ là vẽ ra, không phải đo được.
:::

*Phổ thứ nhất* ghi gigahéc ở dưới. Các vạch đứng lên và cách đều nhau 115 GHz. Đó là 3,845 cm⁻¹, vậy phân tử quay. Photon giàu nằm bên phải.

*Phổ thứ hai* ghi số sóng chạy ngược, và các vạch treo xuống. Ở giữa là 2143, vậy phân tử dao động, và các răng nói rằng nó cũng quay.

*Phổ thứ ba* ghi nanômét. Dải bắt đầu ở bên phải, tại 154,4 nm, và các bậc của nó đi sang trái: 151,0; 147,8; 144,8. Một electron được nâng lên, và các bậc là dao động ở trạng thái trên. Photon giàu nằm bên trái.

*Phổ thứ tư* ghi electronvolt ở dưới, và máy đếm electron. Mọi ánh sáng có cùng một năng lượng, 21,22 eV, từ một ngọn đèn chứa helium (heli). Phần còn lại của một gói sau khi đánh bật một electron là năng lượng chuyển động của electron ấy. Máy đo nó rồi làm phép trừ. Vậy 14,01; 16,54 và 19,67 eV là những năng lượng cần để kéo ba electron khác nhau ra. Trong bốn phổ, chỉ ở phổ này ánh sáng lúc nào cũng khớp.

::: figure fig:wlt-check-read-the-axes {fig=p5-01-check-read-the-axes width=1}
Dùng cho câu hỏi 1. Một phổ không có lời nào nói nó là gì.
:::

Đây là bốn câu hỏi cho mọi phổ mà bạn sẽ gặp:

1. Dưới trục ghi gì, và photon giàu nằm ở đầu nào?
2. Vạch đứng lên hay treo xuống, và độ cao là một tỉ lệ hay một lôgarit?
3. Cái gì được so với cái gì?
4. Trong bốn việc, việc nào có gói cỡ này?

::: check chk:how-to-read-a-spectrum
1. Hãy hỏi bốn câu ấy với @fig:wlt-check-read-the-axes. Bạn đã gặp chất khí này. Nó là khí nào?
2. Hai đỉnh trong một phổ có độ hấp thụ 0,5 và 1,0. Bao nhiêu phần ánh sáng đi qua ở mỗi đỉnh? Đỉnh thứ hai cần số phân tử nhiều gấp mấy, nếu cả hai thuộc cùng một vạch?
3. Buổi sáng, một chiếc máy đo lần chạy không có mẫu. Đến trưa, không khí trong phòng ẩm hơn, và có người đo một mẫu. Phổ sẽ cho thấy điều gì mà mẫu không có?
4. Một dải đi từ 200 đến 210 nm, và một dải khác từ 800 đến 850 nm. Dải nào rộng hơn tính theo năng lượng?
:::
