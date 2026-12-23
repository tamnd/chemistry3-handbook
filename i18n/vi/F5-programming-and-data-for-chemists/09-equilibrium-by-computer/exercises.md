---
title: Bài tập
source: content/F5-programming-and-data-for-chemists/09-equilibrium-by-computer/exercises.md
source_hash: f6ae6840
translator: agent:vi-2026-12
reviewed_by: ""
---

Một cây bút chì và một bảng logarit, hoặc một máy tính bỏ túi, là đủ cho mọi bài, chỉ trừ một bài. @exr:eqc-lemon-with-soda dùng một chương trình, và kết quả của nó được in sẵn ở đó cho ai không có máy tính. Nếu một bài cần một hằng số mà đề không cho, hãy lấy ở @fig:eqc-table.

## Những bước đầu tiên

::: exercise exr:eqc-five-rows {level=1 kind=computation}
Một thứ nước có magnesium, carbonate và sulfate. Hãy lấy các viên gạch $\ce{H+}$, $\ce{Mg^{2+}}$, $\ce{CO3^{2-}}$ và $\ce{SO4^{2-}}$.

(a) Viết hàng của $\ce{MgOH+}$, $\ce{HSO4-}$, $\ce{CO2}$, $\ce{MgHCO3+}$ và $\ce{MgSO4}$. Kiểm tra điện tích của từng dạng.

(b) Hàng nào trong năm hàng có một số nhỏ hơn không, và vì sao?

(c) Một bảng cho $\lg K = 1{,}07$ với $\ce{Mg^{2+} + HCO3- <=> MgHCO3+}$. Ở cột cuối của hàng bạn viết phải ghi gì?
:::

::: exercise exr:eqc-three-totals {level=1 kind=computation}
Các tổng trong ba cái chai này là bao nhiêu? Mỗi chai chứa một lít. Các viên gạch là $\ce{H+}$ và $\ce{Ac-}$ cho A và B, $\ce{H+}$ và $\ce{CO3^{2-}}$ cho C.

(a) A: 10 mmol acetic acid, $\ce{HAc}$.

(b) B: 10 mmol sodium acetate, $\ce{NaAc}$, và 4 mmol $\ce{HCl}$.

(c) C: 5 mmol $\ce{Na2CO3}$ và 2 mmol $\ce{CO2}$.

(d) Vì sao sodium và chloride không có mặt trong đáp án của bạn?
:::

::: exercise exr:eqc-read-the-shares {level=1 kind=data}
Hãy nhìn @fig:eqc-phosphate-shares.

(a) Phosphate nào nhiều nhất ở pH 4, ở pH 8 và ở pH 13?

(b) Ở pH nào thì lượng $\ce{H2PO4-}$ và lượng $\ce{HPO4^{2-}}$ bằng nhau? Hai hàng nào của @fig:eqc-table cho bạn con số này?

(c) Máu có pH 7,4. Theo các hằng số của ta, $\ce{HPO4^{2-}}$ nhiều gấp mấy lần $\ce{H2PO4-}$? Hãy tính rồi so với hình.
:::

::: exercise exr:eqc-minus-two {level=1 kind=context views=true}
Tổng của $\ce{H+}$ trong một cái chai là $-2$ mmol/L.

(a) *Điều bạn thấy:* nước trong. Hãy nêu hai công thức pha cho ra tổng này, một với $\ce{NaOH}$ và một với $\ce{Ca(OH)2}$.

(b) *Các hạt:* ion nào có mặt với lượng gần 2 mmol/L, và có bao nhiêu $\ce{H+}$ đi cùng nó? pH là bao nhiêu?

(c) *Ngôn ngữ:* một người bạn hoà tan 1 mmol $\ce{Na2CO3}$ vào một lít nước. Nước trở nên có tính base. Bạn ấy nói rằng vậy thì tổng của $\ce{H+}$ ở đây chắc cũng nhỏ hơn không. Nói thế có đúng không?
:::

## Thêm một ý nữa

::: exercise exr:eqc-weak-acid-by-stones {level=2 kind=derivation}
Một lít nước chứa $C$ mol một acid yếu $\ce{HA}$, với $\lg K$ cho $\ce{H+ + A- <=> HA}$.

(a) Viết hai cuốn sổ với hai ẩn số $h = [\ce{H+}]$ và $a = [\ce{A-}]$. Đừng bỏ $\ce{OH-}$ ra ngoài.

(b) Trừ cuốn này cho cuốn kia. Bạn được gì, và nó nói gì về điện tích?

(c) Khi nào được bỏ $\ce{OH-}$ ra ngoài? Hãy chỉ ra rằng khi ấy $h + K h^2 = C$, chính là phương trình của @ex:eqc-one-acid.
:::

::: exercise exr:eqc-one-step-benzoic {level=2 kind=computation}
Benzoic acid giữ cho một số loại nước chanh khỏi hỏng. Hằng số của nó là $\lg K = 4{,}20$. Hãy lấy 0,010 mol/L và làm hai bước trên giấy, như trong @ex:eqc-one-acid. Bắt đầu với $x = -3$.

(a) Tính $\ce{H+}$, $\ce{HA}$, tổng của chúng, phần còn lệch, độ dốc và bước.

(b) Làm lại từ $x$ mới.

(c) Đáp án đúng là pH 3,117. Giá trị thứ hai của bạn còn cách nó bao nhiêu? Theo bạn, bước thứ ba sẽ cho gì?
:::

::: exercise exr:eqc-forgotten-sulfate {level=2 kind=context}
Lần phân tích thứ hai tìm thấy trong nước giếng 1,0 mmol/L sulfate. Sodium cân bằng điện tích của nó. Cặp $\ce{Ca^{2+} + SO4^{2-} <=> CaSO4}$ có $\lg K = 2{,}30$. Khi thêm cặp này, chương trình cho 0,244 mmol/L $\ce{CaSO4}$, 1,617 mmol/L $\ce{Ca^{2+}}$ tự do và pH 7,609.

(a) Kiểm tra lượng $\ce{CaSO4}$ bằng bút chì. Có bao nhiêu $\ce{SO4^{2-}}$ tự do?

(b) Bây giờ bao nhiêu phần calcium có bạn đi cùng? Các cặp khác có calcium là 0,080, 0,020 và 0,039 mmol/L.

(c) Có bài kiểm thử nào của lần tính đầu cho bạn biết rằng thiếu sulfate không? Phép đo nào thì cho biết?
:::

::: exercise exr:eqc-gas-in-the-water {level=2 kind=estimation}
Hãy nhìn @fig:eqc-drip, hoặc dùng các hằng số.

(a) Ước lượng mà không dùng máy tính bỏ túi: ở pH nào thì $\ce{CO2}$ và $\ce{HCO3-}$ nhiều bằng nhau?

(b) Ở pH 7,0, $\ce{CO2}$ chiếm bao nhiêu phần trong hai thứ ấy? Hãy nói một con số trước, rồi mới tính.

(c) Nước giếng nhận bao nhiêu acid thì xuống đến pH 7,0? Đọc trên hình, hoặc suy ra từ câu (b).

(d) Bây giờ cái chai để mở, và $\ce{CO2}$ bay ra không khí. Với lượng acid như nhau, pH cao hơn hay thấp hơn so với trong chai kín?
:::

::: exercise exr:eqc-change-the-stones {level=2 kind=derivation views=true}
Hãy lấy $\ce{HCO3-}$ và $\ce{CO2}$, và không gì khác, làm viên gạch cho một thứ nước có carbonate.

(a) *Ngôn ngữ:* viết $\ce{H+}$, $\ce{OH-}$ và $\ce{CO3^{2-}}$ bằng hai viên gạch này. Nhớ rằng nước không được đếm. Kiểm tra các điện tích.

(b) Tìm ba hằng số từ những hằng số trong @fig:eqc-table.

(c) *Các hạt:* vì sao cách chọn này tiện cho một cái giếng, còn cách cũ thì tiện cho một bảng có nhiều người dùng?

(d) *Điều bạn đo được:* hai lượng là 3,862 và 0,2176 mmol/L. Hãy tính $\ce{H+}$ bằng hàng của bạn. Nó có bằng lúc trước không?
:::

::: exercise exr:eqc-which-test-sees-it {level=2 kind=data}
Có năm lỗi gõ phím, mỗi lỗi ở một lần chạy khác nhau của nước giếng.

| Lần chạy | Lỗi |
| --- | ------------------------------------------------------- |
| 1 | $\ce{HPO4^{2-}}$ bị ghi điện tích $-1$ |
| 2 | $\lg K$ của $\ce{HCO3-}$ là 10,392 chứ không phải 10,329 |
| 3 | công thức pha ghi 0,02 mmol/L $\ce{NH4+}$ chứ không phải 0,2 |
| 4 | thiếu hàng của $\ce{CaHPO4}$ |
| 5 | $\lg K$ của $\ce{CaCO3}$ là 32,24 chứ không phải 3,224 |

Ta có bốn cách kiểm tra: điện tích của từng hàng, tổng của mọi điện tích, nhìn đáp án bằng con mắt của nhà hoá học, và một bảng thứ hai để so.

(a) Cách nào nhìn ra lỗi nào trước tiên?

(b) Ở lần chạy 2, pH là 7,557 chứ không phải 7,601. Hãy dùng @sec:eqc-predict-answer để giải thích độ lớn của khoảng dời này.

(c) Ở lần chạy 5, chương trình tìm ra 2,000 mmol/L $\ce{CaCO3}$ và pH 5,06. Vì sao pH giảm xa đến thế?
:::

## Xa hơn một bước

::: exercise exr:eqc-mineral-water {level=3 kind=data}
Nhãn của một chai nước khoáng bịa ra ghi, theo mg/L: calcium 100, magnesium 12, sodium 23, hydrogencarbonate 305, sulfate 48, chloride 18. Khối lượng một mol là 40,08; 24,31; 22,99; 61,02; 96,06 và 35,45 g.

::: figure fig:eqc-problem-hard-water {fig=f5-09-problem-hard-water width=0.9}
Sáu con số trên nhãn, tính thành milimol điện tích trong mỗi lít. Các con số là bịa ra.
:::

(a) Tính các điện tích cộng và các điện tích trừ theo mmol/L.

(b) Người xét một bản phân tích nước thường lấy hiệu rồi chia cho tổng của cả hai. Ở đây là bao nhiêu phần trăm? Với nước có 250 đến 1000 mg/L ion hoà tan, làm cẩn thận thì chỉ lệch 1 hoặc 2 phần trăm [@hem1985, page 164]. Bạn nói gì về cái nhãn này?

(c) Một người bạn nói: "Chỗ hở là nitrate. Nhãn đã quên nó." Bao nhiêu mg/L $\ce{NO3-}$ thì lấp được chỗ hở? Một mol là 62,00 g.

(d) Con số của bạn có chứng minh rằng có nitrate không? Còn có thể là gì khác?
:::

::: exercise exr:eqc-lemon-with-soda {level=3 kind=computation}
Nước cốt chanh chua vì có citric acid, $\mathrm{H_3Cit}$. Nó cho đi được ba $\ce{H+}$. Baking soda nhận chúng: mỗi $\ce{HCO3-}$ nhận một $\ce{H+}$ rồi ra đi dưới dạng $\ce{CO2}$ và nước, còn $\ce{Na+}$ của nó ở lại. Các viên gạch là $\ce{H+}$ và $\mathrm{Cit^{3-}}$. Các $\mathrm{p}K_\mathrm{a}$ của citric acid là 2,96; 4,38 và 5,68.

::: figure fig:eqc-problem-lemon {fig=f5-09-problem-lemon width=0.95}
Citric acid khi không có soda, và khi có một, hai rồi ba sodium cho mỗi phân tử acid. Trong mỗi cốc, bốn dạng chia nhau thế nào?
:::

(a) Viết hàng của $\mathrm{HCit^{2-}}$, $\mathrm{H_2Cit^-}$ và $\mathrm{H_3Cit}$, kèm hằng số.

(b) Acid có nồng độ 0,25 mol/L. Các tổng là bao nhiêu khi chưa có soda, và khi có một sodium cho mỗi phân tử acid?

(c) Chạy chương trình với số sodium từ không đến ba, hoặc đọc kết quả của nó:

```text
$ go run ./F5/cmd/09-lemon
Na per acid   pH
        0.0  1.79
        0.5  2.92
        1.0  3.67
        1.5  4.37
        2.0  5.03
        2.5  5.73
        3.0  9.54
```

Với hai sodium cho mỗi phân tử acid, pH là 5,03. Hãy tìm ra con số này bằng bút chì.

(d) Phác vào @fig:eqc-problem-lemon xem trong mỗi cốc dạng nào nhiều nhất.

(e) Từ 2,5 đến 3,0 sodium, pH nhảy gần bốn đơn vị. Từ 2,0 đến 2,5, nó chỉ dời 0,7. Vì sao?
:::

::: exercise exr:eqc-why-one-power {level=3 kind=derivation}
Hãy lấy một viên gạch chỉ có trong một dạng, là chính nó, với tổng $T$. Cuốn sổ là $10^x - T = 0$. Số đoán của bạn cho lượng $c = 10^x$.

(a) Hãy chỉ ra rằng bước là $d = 0{,}434\,(T/c - 1)$.

(b) Số đoán quá cao, $c > T$. Bước dài nhất có thể có là bao nhiêu, dù đoán tệ đến đâu?

(c) Số đoán quá thấp, chỉ bằng một phần 10 000. Bước dài bao nhiêu? Đúng ra nó phải dài bao nhiêu?

(d) Vậy vì sao chương trình chỉ cần giới hạn ở một hướng? Và vì sao giới hạn một luỹ thừa của mười chỉ làm tốn thêm vài bước?
:::

::: exercise exr:eqc-how-sure-is-the-ph {level=3 kind=estimation}
Có người báo cáo pH 7,60 cho nước giếng và nói rằng con số này chắc chắn trong khoảng 0,05.

(a) Lượng $\ce{H+}$ có thể lệch bao nhiêu phần trăm?

(b) pH dựa vào hiệu của hai hằng số. Giả sử mỗi hằng số được biết đến 0,05. Hiệu ấy chắc đến đâu, nếu hai sai số không liên quan gì đến nhau?

(c) Chương trình đã lắc mười hằng số và thấy pH phân tán 0,015. Khi chỉ lắc hai hằng số của carbonic acid thì được 0,008, và khi chỉ lắc hằng số của cặp $\ce{CaCO3}$ thì được 0,013. Ba con số này có hợp với nhau không? Nên đo lại hằng số nào?

(d) Quy tắc Davies làm pH dời đi 0,017. Bạn sẽ in 7,601, 7,60 hay 7,6? Hãy nêu lí do.
:::

::: exercise exr:eqc-a-solid-that-can-form {level=3 kind=derivation}
Đá vôi là $\ce{CaCO3}$, một chất rắn. Nước đã no chất này khi $\lg[\ce{Ca^{2+}}] + \lg[\ce{CO3^{2-}}] = -8{,}48$, ở 25 °C và không hiệu chỉnh theo muối.

(a) Logarit của hai lượng ấy trong nước giếng của ta là $-2{,}734$ và $-5{,}141$. Nước vượt giới hạn bao nhiêu? Chuyện gì có thể xảy ra trong chai, và chương trình của ta nói gì về chuyện ấy?

(b) Hãy để chất rắn tạo thành. Lượng $s$ của nó, theo mmol trên mỗi lít, là một ẩn số mới. Bạn có thêm phương trình nào? Chất rắn tham gia vào những tổng nào? Viết cuốn sổ của calcium và của carbonate.

(c) Vì sao không bao giờ được hỏi $\lg s$ theo cách của @sec:eqc-steps-in-logs, nếu bạn không biết là có chất rắn ở đó?

(d) Chất rắn tạo thành. pH tăng hay giảm? Hãy nghĩ xem $\ce{CO3^{2-}}$ đến từ đâu.
:::
