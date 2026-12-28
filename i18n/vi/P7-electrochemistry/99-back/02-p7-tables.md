---
title: Các bảng
source: content/P7-electrochemistry/99-back/02-p7-tables.md
source_hash: 3d840573
translator: agent:vi-2026-12
reviewed_by: ""
---

Đây là những công thức và con số trở lại trong nhiều chương. Công thức nào cũng có điều kiện để nó đúng. Nếu một dòng không nói gì khác thì nhiệt độ là 25 °C và dung môi là nước.

## Các công thức và khi nào chúng đúng {#sec:p7-table-formulas}

Hãy đọc cột cuối trước. Phần tóm tắt của các chương có nhiều công thức hơn bảng này.

**Chất lỏng và các ion của nó**

| Công thức | Số | Đúng khi |
| ---------------------------------- | -------------- | ------------------------------ |
| $\Lambda = \kappa/c$ | @eq:mob-molar | luôn luôn, sau khi bớt phần của nước |
| $\Lambda^\circ = \sum\nu_\mathrm{B}\lambda^\circ_\mathrm{B}$ | @eq:mob-sum | dung dịch loãng vô cùng |
| $\lambda_\mathrm{B} = \lvert z_\mathrm{B}\rvert F u_\mathrm{B}$ | @eq:mob-lambda | luôn luôn |
| $D_\mathrm{B} = u_\mathrm{B}RT/(\lvert z_\mathrm{B}\rvert F)$ | @eq:mob-einstein | dung dịch loãng |
| $\lambda_\mathrm{D} = \sqrt{\varepsilon_\mathrm{r}\varepsilon_0RT/(2F^2\rho I_m)}$ | @eq:com-length | luôn luôn, vì là định nghĩa |
| $\lg\gamma_\pm = -A\,\lvert z_+z_-\rvert\sqrt{I_m}$ | @eq:com-limiting-salt | đến khoảng 0,005 mol/kg |

**Điện áp lúc nghỉ**

| Công thức | Số | Đúng khi |
| ---------------------------------- | -------------- | ------------------------------ |
| $\tilde\mu_\mathrm{B} = \mu_\mathrm{B} + z_\mathrm{B}F\varphi$ | @eq:sit-sum | luôn đúng, vì chỉ là chia một tổng thành hai tên |
| $\tilde\mu_\mathrm{B}^{\,1} = \tilde\mu_\mathrm{B}^{\,2}$ | @eq:sit-equal | khi nghỉ, cho một hạt đi qua được |
| $\varphi_2 - \varphi_1 = (t_- - t_+)\frac{RT}{F}\ln\frac{c_2}{c_1}$ | @eq:sit-junction | một muối có các ion một điện tích, không có dòng điện |
| $E = E^\circ - \frac{RT}{zF}\ln\frac{a_\text{red}}{a_\text{ox}}$ | @eq:nst-one-electrode | một nửa phản ứng, nhanh cả hai chiều, đang nghỉ |
| $\Delta S = zF\,\frac{\partial E}{\partial T}$ | @eq:ent-slope | pin đang nghỉ, áp suất và thành phần không đổi |
| $E_\mathrm{tn} = -\frac{\Delta H}{zF}$ | @eq:ent-thermoneutral | một phản ứng, với một $z$ |
| $\Delta\varphi = \frac{RT}{F}\operatorname{arsinh}\frac{z_\mathrm{X}c_\mathrm{X}}{2c}$ | @eq:wal-donnan | ion có một điện tích, cả hai ion nhỏ đang nghỉ, dung dịch loãng, bên trong trung hoà |
| $E_\mathrm{abs} = \frac{\Delta_\mathrm{f}G(\mathrm{H}) + \Delta_\mathrm{ion}G + \alpha}{F}$ | @eq:abs-cycle | electron chờ, đứng yên ngay bên ngoài nước |

**Dòng điện**

| Công thức | Số | Đúng khi |
| ---------------------------------- | -------------- | ------------------------------ |
| $I = C\,v$ | @eq:lay-scan | sau vài lần $RC$, không có phản ứng |
| $j = j_0[\mathrm{e}^{(1-\alpha)F\eta/RT} - \mathrm{e}^{-\alpha F\eta/RT}]$ | @eq:btv-butler-volmer | một giai đoạn, một electron, nguồn cung tốt |
| $R_\mathrm{ct} = RT/(Fj_0)$ | @eq:btv-resistance | dưới khoảng 30 mV với $\alpha = 0{,}5$ |
| $\lvert\eta\rvert = b\,\lg(\lvert j\rvert/j_0)$ | @eq:btv-tafel | trên khoảng 80 mV, nguồn cung tốt |
| $j = zFc^*\sqrt{D/(\pi t)}$ | @eq:way-cottrell | phẳng, đứng yên, nhiều muối thêm vào, ở kim loại đã vơi hết |
| $j_\mathrm{lim} = zFDc^*/\delta$ | @eq:way-limit | trạng thái dừng, có lớp đứng yên |
| $1/j = 1/j_\mathrm{k} + 1/j_\mathrm{lim}$ | @eq:way-two-waits | xa trạng thái nghỉ, $j$ tỉ lệ với $c$ ở kim loại |
| $j_\mathrm{p} = 0{,}4463\,zFc^*\sqrt{zFvD/(RT)}$ | @eq:duk-peak | nhanh, phẳng, đứng yên, nhiều muối thêm vào, hai dạng tan |
| $Z = R_\mathrm{s} + \frac{R_\mathrm{ct}}{1+\mathrm{i}\omega R_\mathrm{ct}C_\mathrm{d}}$ | @eq:imp-circle | sóng nhỏ, một bước qua, một lớp nhẵn, chất phản ứng lúc nào cũng có sẵn |

**Gỉ và những chiếc hộp**

| Công thức | Số | Đúng khi |
| ---------------------------------- | -------------- | ------------------------------ |
| $\lg\frac{j_\mathrm{corr}}{j^\ast} = \frac{A_2 - A_1}{b_1 + b_2}$ | @eq:pou-crossing | hai đường thẳng, diện tích của hai phản ứng bằng nhau |
| $d = \frac{j_\mathrm{corr}Mt}{zF\rho}$ | @eq:pou-loss | kim loại mòn đều |
| $w = zFE/\sum M$ | @eq:pwr-energy | pin làm việc chậm đến mức không mất gì |
| $U = E - \eta_\text{bước} - IR - \eta_\text{đường}$ | @eq:pwr-three-losses | pin cho dòng điện; mọi phần mất đều dương |

Lỗi hay gặp nhất với bảng này là lấy một công thức của nhóm thứ hai đem dùng cho một cái pin của nhóm thứ ba. Định luật Nernst nói về một điện cực đang nghỉ. Khi có dòng điện chạy, nó cho cái mốc mà từ đó ta đếm quá thế.

## Nhiệt đổi ra vôn {#sec:p7-table-volts-of-heat}

Dòng thứ nhất là $RT/F$ và dòng thứ hai là $(RT/F)\ln 10$, cho một electron hoặc cho một ion có một điện tích. Với hai điện tích thì lấy một nửa.

| Nhiệt độ | 0 °C | 18 °C | 25 °C | 37 °C | 60 °C | 90 °C |
| --- | --: | --: | --: | --: | --: | --: |
| $RT/F$, mV | 23,54 | 25,09 | 25,69 | 26,73 | 28,71 | 31,29 |
| cho một hệ số mười, mV | 54,20 | 57,77 | 59,16 | 61,54 | 66,10 | 72,06 |

Thêm ba cây cầu nối số vôn với phần còn lại của hoá học:

- 0,1 V đưa một mol điện tích đơn vượt qua 9,65 kJ.
- 1 mV là 4 phần trăm của một hoạt độ, với một electron.
- 1 mV cho mỗi kelvin là một entropy 96,5 J/(K mol), với một electron.

## Đám mây trong nước {#sec:p7-table-cloud}

Bảng dành cho một muối có hai ion, mỗi ion một điện tích. Các độ dài tính từ @eq:com-length, còn dòng cuối là đám mây bên cạnh một tấm không tích điện @eq:lay-cloud-capacitance.

| Nồng độ molan, mol/kg | 0,0001 | 0,001 | 0,01 | 0,1 | 1 |
| --- | --: | --: | --: | --: | --: |
| độ dài Debye, nm | 30,4 | 9,6 | 3,0 | 0,96 | 0,30 |
| điện dung của đám mây, µF/cm² | 2,3 | 7,2 | 23 | 72 | 228 |

Cột cuối chỉ để bạn thấy cỡ lớn nhỏ. Ở 1 mol/kg, đám mây mỏng hơn một ion, và lí thuyết không còn đúng nữa.

## Một electron ở một điện cực {#sec:p7-table-one-electron}

Bảng cho dòng điện chia cho dòng trao đổi, với $\alpha = 0{,}5$ và nguồn cung tốt. Ba dòng là @eq:btv-butler-volmer, @eq:btv-small và @eq:btv-tafel.

| Quá thế, mV | 5 | 10 | 20 | 50 | 100 | 200 |
| --- | --: | --: | --: | --: | --: | --: |
| cả phương trình | 0,195 | 0,392 | 0,798 | 2,27 | 6,86 | 49,0 |
| đường thẳng cho những bước nhỏ | 0,195 | 0,389 | 0,778 | 1,95 | 3,89 | 7,78 |
| đường Tafel | 1,10 | 1,22 | 1,48 | 2,65 | 7,00 | 49,0 |

Lúc nào cũng có một trong hai dạng ngắn nằm gần đường cong đầy đủ, trừ khoảng từ 30 đến 80 mV. Ở đó bạn cần cả phương trình.

## Đường đi đến một điện cực {#sec:p7-table-walk}

Một chất phản ứng có 1 mmol/L và $D = 7{,}0\times10^{-10}$ m²/s cho một electron. Điện áp nhảy đi xa đến mức ở kim loại nó phản ứng hết @eq:way-cottrell.

| Thời gian sau bước nhảy, s | 0,01 | 0,1 | 1 | 10 | 100 |
| --- | --: | --: | --: | --: | --: |
| mật độ dòng điện, µA/cm² | 1440 | 455 | 144 | 45,5 | 14,4 |
| lớp $\sqrt{\pi Dt}$, µm | 4,7 | 14,8 | 46,9 | 148 | 469 |

Trong một cái cốc thật, cột cuối cho số quá nhỏ. Sau vài chục giây, chất lỏng tự chuyển động, và dòng điện nằm cao hơn định luật (@sec:way-too-late).

## Nhiều mốc 0, một cái thang {#sec:p7-table-zeros}

Một điện thế phải có mốc 0 của nó đi kèm. Muốn đổi một điện thế đo so với điện cực trong bảng thành điện thế so với điện cực hydrogen chuẩn, hãy cộng thêm con số ở cột cuối @eq:sit-ruler.

| Đo so với | Đọc ở | Cộng thêm, V |
| ---------------------------------------------- | -------------------- | ---------------- |
| điện cực hydrogen chuẩn | @sec:sit-agreement | 0 |
| silver chloride trên bạc, potassium chloride bão hoà | @sec:sit-rulers | +0,197 |
| calomel, potassium chloride bão hoà | @sec:sit-calomel | +0,244 |
| đồng trong copper sulfate bão hoà, như với một đường ống trong đất | @sec:pou-too-much | khoảng +0,31 |
| một electron đứng yên ngay bên ngoài nước | @sec:abs-three-steps | −4,44 ± 0,02 |

Các con số của ba dòng giữa đúng cho dung dịch bão hoà ở 25 °C, và một chỗ tiếp xúc giữa hai chất lỏng có thể thêm vào vài milivôn.

## Phương pháp nào cho câu hỏi nào? {#sec:p7-table-methods}

| Bạn muốn biết | Bạn có thể dùng | Nó hỏng khi | Đọc ở |
| ---------------------------- | ---------------------------- | ---------------------------- | ------------------ |
| có bao nhiêu ion, hoặc chúng đi nhanh đến đâu | độ dẫn điện, đo bằng một điện áp đổi chiều liên tục | nhiều loại ion chia nhau dòng điện | @sec:mob-why-a-wave |
| một hoạt độ, một năng lượng Gibbs | điện áp lúc nghỉ | điện cực chậm, hoặc có phản ứng thứ hai xen vào | @sec:nst-one-step |
| một entropy, một lượng nhiệt | điện áp lúc nghỉ ở vài nhiệt độ | điện áp trôi dần trong lúc bạn làm ấm pin | @sec:ent-how-sure |
| một electron bước qua nhanh đến đâu | đường Tafel, hoặc một sóng nhỏ | quãng đường hay một điện trở làm cong đường ấy | @sec:btv-far-out, @sec:imp-read-the-circle |
| một chất phản ứng tự đi nhanh đến đâu | dòng điện sau một bước nhảy, hoặc một đĩa quay | chất lỏng tự chuyển động, hoặc lớp điện kép còn đang nạp | @sec:way-straight-line, @sec:way-disc |
| sản phẩm có trở về nguyên vẹn không | đường cong có hai đỉnh | quét quá nhanh so với electron, hoặc điện trở quá lớn | @sec:duk-tell-apart |
| phần nào của một pin chậm | tổng trở ở nhiều tần số | pin thay đổi trong lúc đo | @sec:imp-which-part |
| một kim loại có thể gỉ hay không | tấm bản đồ của Pourbaix | câu hỏi là nhanh đến đâu | @sec:pou-silent |
| nó gỉ nhanh đến đâu | hai đường cong, hoặc một cái cân và một năm | phần mất đi nằm trong vài cái hố sâu | @sec:pou-weigh-or-measure |

## Những con người và việc họ làm {#sec:p7-table-people}

| Ai | Việc gì | Đọc ở |
| ---------------------------------- | ---------------------------------------- | -------------- |
| Theodor Grotthuss | 1806: một dây chuyền chuyền tay nhau hydrogen | Chương 1 |
| Friedrich Kohlrausch | nhiều năm đo các muối, và phép cộng của từng loại ion | Chương 1 |
| Svante Arrhenius | 1887: đếm ion từ một tỉ số của hai độ dẫn điện | Chương 1 |
| Luigi Galvani và Alessandro Volta | cuộc tranh cãi về con ếch, và cái cột năm 1800 | Chương 2 |
| Gilbert Lewis | 1907: hoạt độ | Chương 3 |
| Peter Debye và Erich Hückel | 1923: đám mây quanh một ion | Chương 3 |
| Hermann von Helmholtz | 1853: hai tấm điện tích ở một ranh giới | Chương 4 |
| Louis Georges Gouy, David Chapman, Otto Stern | 1910, 1913 và 1924: làn sương ion, rồi cả hai bức tranh ghép lại làm một | Chương 4 |
| Walther Nernst | 1889: các ion làm gì cho một điện áp | Chương 5 |
| Roger Bates và Vincent Bower | 1954: cái pin có hydrogen và silver chloride | Chương 5 và 6 |
| Julius Tafel | 1905: logarit của dòng điện | Chương 7 |
| John Alfred Valentine Butler; Tibor Erdey-Grúz và Max Volmer | 1924 và 1930: ngọn đồi đằng sau logarit ấy | Chương 7 |
| Frederick George Donnan | 1911: cân bằng có một ion không qua được | Chương 8 |
| David Goldman; Alan Hodgkin và Bernard Katz | 1943 và 1949: một bức tường mà vài loại ion đi qua | Chương 8 |
| Frederick Gardner Cottrell | 1903: dòng điện sau một bước nhảy | Chương 9 |
| Veniamin Grigorievich Levich | cái đĩa quay | Chương 9 |
| J. E. B. Randles và A. Ševčík | 1948: độ cao của đỉnh | Chương 10 |
| Emil Warburg | 1899: các chất phản ứng tự đi trong một dòng điện xoay chiều | Chương 11 |
| Marcel Pourbaix | tấm bản đồ của một kim loại trong nước | Chương 12 |
| William Schwerdtfeger | 1971: những đường ống nằm trong đất từ năm 1960 | Chương 12 |
| William Grove và Christian Friedrich Schönbein | khoảng 1838: một dòng điện từ hydrogen và oxygen | Chương 13 |
| Stanley Whittingham, John Goodenough, Akira Yoshino | những năm 1970, 1980 và 1985: pin lithium-ion | Chương 13 |
| Sergio Trasatti | 1986: lấy một electron đứng yên bên ngoài nước làm mốc 0, và 4,44 V | Chương 14 |

Các câu chuyện và nguồn của chúng nằm trong phần ghi chú của các chương. Về nhiều người trong bảng, chúng tôi chỉ đọc một tên bài hoặc những gì người khác viết về họ. Phần ghi chú nói rõ ở đâu là như vậy.

Gần như tất cả họ là đàn ông từ châu Âu và Bắc Mĩ. Điều đó cho biết hồi ấy ai được làm việc trong phòng thí nghiệm, và các cuốn sách đã giữ lại tên của những ai. Nó không cho biết ai làm được việc này.
