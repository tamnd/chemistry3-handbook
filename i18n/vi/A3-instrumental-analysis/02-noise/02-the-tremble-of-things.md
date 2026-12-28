---
title: Mọi thứ đều run
source: content/A3-instrumental-analysis/02-noise/02-the-tremble-of-things.md
source_hash: 24a3bd8e
translator: agent:vi-2026-12
reviewed_by: ""
---

Mưa chỉ là nguyên nhân thứ nhất, và là nguyên nhân duy nhất mà tiền không mua nổi cách tránh. Lớp lông tơ của một bản ghi thật còn có những thứ khác. Biết độ run đến từ cái hộp nào thì biết phải làm gì với nó (@fig:noi-boxes).

::: figure fig:noi-boxes {fig=a3-02-noise-in-each-box width=1}

Mỗi cái hộp trong năm cái hộp góp thêm độ run của mình. Những chữ dưới một cái hộp cho biết cái gì run ở đó, còn dòng cuối cho biết cách nào có ích.

:::

## Dòng điện cũng là mưa {#sec:noi-current}

Phần lớn các đầu dò không đếm. Chúng cho ra một dòng điện. Nhưng dòng điện là một cơn mưa electron, và dòng nhỏ là mưa nhỏ. Một nanôampe là $6{,}2\times 10^{9}$ electron mỗi giây.

Một dòng điện run bao nhiêu còn tuỳ bạn nhìn nó trong bao lâu. Phần điện tử phía sau đầu dò cho các thay đổi chậm đi qua và giữ các thay đổi nhanh lại. Bề rộng $\Delta f$ của dải mà nó cho qua tính bằng héc. Dải hẹp nghĩa là nhìn lâu: với dải 1 Hz, máy lấy trung bình của khoảng nửa giây. Định luật căn bậc hai cho các electron của nửa giây ấy viết được thành

$$ s_I = \sqrt{2\,q\,I\,\Delta f}, $$ {#eq:noi-shot}

trong đó $q$ là điện tích của một electron, $1{,}602\times 10^{-19}$ C [@wikipediashotnoise2026].

::: example ex:noi-nanoampere (Một nanôampe)

Một dòng 1 nA run bao nhiêu, nếu đọc nó trong dải 1 Hz?

Theo công thức, đó là $\sqrt{2 \times 1{,}602\times 10^{-19} \times 10^{-9} \times 1} = 1{,}8\times 10^{-14}$ A, tức là 0,018 pA.

Cách thứ hai là đếm. Trong nửa giây có $3{,}1\times 10^{9}$ electron đến. Căn bậc hai là 56 000. Đó là một phần bằng $1{,}8\times 10^{-5}$, và phần ấy của 1 nA lại là 0,018 pA.

*Điều này có nghĩa là:* dòng điện vững đến 18 phần triệu. Nếu ánh sáng chỉ còn một phần trăm thì dòng là 10 pA, và phần run ấy lớn gấp mười.

:::

## Mưa mà không có mây {#sec:noi-dark}

Tắt đèn và đậy nắp lại. Đầu dò vẫn cho một dòng nhỏ. Nhiệt lay tinh thể, và thỉnh thoảng làm bật ra một electron, đúng như một photon vẫn làm. Đây là **dòng tối** [@wikipediadarkcurrent2026].

Bạn có thể đọc nó một lần khi tắt đèn rồi trừ đi. *Thế là hết dòng tối ư?* Chỉ hết phần trung bình của nó. Các electron tối cũng là một cơn mưa. Nếu mỗi lần đọc có trung bình 900 electron tối thì khi có 870, khi có 930, và độ run $\sqrt{900} = 30$ ấy vẫn ở lại trong kết quả sau phép trừ.

Cách có ích là làm lạnh. Khi đó ít electron bị lay ra hơn, nên phải trừ ít hơn, và phần run cũng ít hơn (@fig:noi-dark-cold). Vì thế người ta làm lạnh máy ảnh của kính thiên văn.

::: figure fig:noi-dark-cold {fig=a3-02-dark-current-with-heat width=1}

Một mô hình của dòng tối trong một đầu dò ở 20 °C và ở −20 °C. Mỗi chấm là một lần đọc trong bóng tối. Đầu dò đã làm lạnh có trung bình thấp hơn và phân tán ít hơn. Các con số ở 20 °C do chúng tôi đặt ra, rồi từ đó tính tiếp theo khe năng lượng của silicon.

:::

## Sợi dây ấm {#sec:noi-warm-wire}

Đầu dò được nối với một điện trở, và máy đọc điện áp trên điện trở ấy. Hãy tháo đầu dò ra. Bây giờ không có dòng nào chạy, và điện áp phải bằng 0. Nó chỉ bằng 0 tính trung bình. Các electron trong dây có nhiệt của căn phòng, và chúng chạy lung tung trong đó như các phân tử khí trong một cái hộp. Có lúc ở đầu trái nhiều hơn đầu phải vài electron, rồi lúc sau lại ngược lại (@fig:noi-warm-wire).

::: figure fig:noi-warm-wire {fig=a3-02-electrons-in-a-warm-wire width=1}

Hai khoảnh khắc trong một điện trở ấm. Số electron ở mỗi nửa luôn run, nên điện áp giữa hai đầu nhảy quanh 0. Đây là hình vẽ, với số electron ít hơn thật rất nhiều.

:::

John B. Johnson đã đo độ run này ở Bell Labs, và Harry Nyquist tìm ra công thức cho nó [@johnson1928; @nyquist1928; @wikipediajohnsonnoise2026]:

$$ s_V = \sqrt{4\,k_\mathrm{B}\,T\,R\,\Delta f}. $$ {#eq:noi-warm}

Ở đây $k_\mathrm{B}$ là hằng số Boltzmann, $T$ là nhiệt độ tính bằng kelvin và $R$ là điện trở. Trong công thức không có tính chất nào của vật liệu. Một điện trở bằng than và một điện trở bằng kim loại gây ra cùng một mức nhiễu.

::: example ex:noi-warm-resistor (Một điện trở ấm)

Một điện trở 1 MΩ nằm trong căn phòng 25 °C. Trong dải 1 Hz nó cho nhiễu bao nhiêu?

$$ s_V = \sqrt{4 \times \qty{1.381}{}\times 10^{-23} \times 298 \times 10^{6} \times 1} = \qty{1.3}{}\times 10^{-7}\ \mathrm{V} = \qty{0.13}{}\ \text{µV}. $$

Theo định luật Ohm, nhìn từ ngoài thì như có một dòng bằng 0,13 µV chia cho 1 MΩ, tức là 0,13 pA.

*Điều này có nghĩa là:* hãy so với một nanôampe trong @ex:noi-nanoampere. Cơn mưa electron của nó gây ra 0,018 pA, còn điện trở ấm gây ra gấp bảy lần. Khi ít ánh sáng, sợi dây ồn hơn cơn mưa. Hai bên bằng nhau khi dòng điện tạo ra điện áp 51 mV trên điện trở, và ở đây đó là 51 nA.

:::

Công thức cũng chỉ ra các lối thoát. Làm lạnh có ích, nhưng chậm: ở 77 K, nhiệt độ của nitrogen lỏng, vẫn còn một nửa mức nhiễu. Dải hẹp có ích, tức là phải nhìn lâu hơn. Còn trong ống nhân quang, đầu dò của Chương 1 biến một electron thành một triệu, tín hiệu lớn lên *trước khi* gặp điện trở.

## Ba bản ghi {#sec:noi-three-records}

Nhiễu hạt và nhiễu của sợi dây ấm giống nhau ở một điểm. Mỗi khoảnh khắc không biết gì về khoảnh khắc trước đó. Số đọc tiếp theo có thể cao hơn hay thấp hơn, khả năng như nhau. Loại nhiễu này gọi là nhiễu *trắng*, vì mọi tần số đều có mặt như nhau trong đó, giống như mọi màu trong ánh sáng trắng.

Không phải nhiễu nào cũng như vậy. Hãy nhìn ba đường trong @fig:noi-three-records. Theo chiều từ trên xuống dưới trang giấy, cả ba run như nhau.

::: figure fig:noi-three-records {fig=a3-02-three-records width=1}

Ba bản ghi của cùng một cốc trống. Trên: nhiễu trắng. Giữa: nhiễu chậm. Dưới: một sự trôi kèm theo chút nhiễu trắng. Độ lệch chuẩn của cả ba bằng nhau. Số liệu mô phỏng.

:::

- **Nhiễu trắng.** Nó không có trí nhớ. Trung bình của nửa trái và trung bình của nửa phải gần như bằng nhau.
- **Nhiễu chậm.** Nó có trí nhớ. Một số đọc cao có những số đọc cao bên cạnh. Tên khác của nó là **nhiễu nhấp nháy**. Gần như mạch điện tử nào cũng có nó, và nhìn càng chậm thì nó càng lớn [@wikipediaflickernoise2026]. Một cái đèn cũng thế: ánh sáng của nó lên một chút rồi xuống một chút, kéo dài hàng phút.
- **Sự trôi.** Cả đường cùng đi về một phía. Đèn nóng dần lên, căn phòng nguội đi, một chất lỏng bay hơi. Ta sẽ trở lại chuyện này ở @sec:noi-drift.

*Chỉ nhìn độ lệch chuẩn thì có phân biệt được ba loại này không?* Không. Cả ba có cùng một con số. Bạn phải nhìn vào bản ghi, theo đúng thứ tự các số đọc đã đến.

## Tiếng ù của điện lưới {#sec:noi-mains}

Còn một loại thứ tư, và nó chẳng hề ngẫu nhiên. Dòng điện từ ổ cắm dao động 50 lần mỗi giây, ở một số quốc gia là 60 lần. Mỗi sợi cáp trong phòng gửi một chút dao động ấy vào các dây của máy (@fig:noi-mains).

::: figure fig:noi-mains {fig=a3-02-mains-in-the-signal width=1}

Một sóng 50 Hz trên một đường nằm ngang. Trong 20 mili giây, sóng lên và xuống một lần, và trung bình của nó trong thời gian ấy bằng 0. Một mô hình.

:::

Nó có một điểm yếu: nó đều đặn. Lấy trung bình trên trọn một sóng, 20 ms, thì nó tự triệt tiêu hết. Trên 10 ms, khi chỉ có nửa trên của sóng lọt vào, vẫn còn đến 64 phần trăm chiều cao của nó. Vậy lâu hơn không phải lúc nào cũng tốt hơn. Trên 30 ms thì có đến 21 phần trăm quay lại. Nhiều máy lấy 100 ms. Đó là năm sóng 50 Hz và cũng là sáu sóng 60 Hz, nên một loại máy dùng được ở mọi quốc gia.

Nếu xếp độ run theo tần số, bạn thấy tất cả các loại trong một hình (@fig:noi-by-frequency). Ở bên trái, nơi mọi thứ chậm, nhiễu nhấp nháy dốc lên. Ở xa phía phải chỉ còn cái sàn bằng phẳng của nhiễu trắng. Tiếng ù của điện lưới dựng lên như một cái kim mảnh ở 50 Hz. Cách tách một bản ghi thành các tần số được kể trong tập N8 của bộ Mathematics 3.0.

::: figure fig:noi-by-frequency {fig=a3-02-noise-by-frequency width=1}

Nhiễu xếp theo tần số, trên các trục đi theo luỹ thừa của mười. Nhiễu chậm dốc lên về phía trái, nhiễu trắng là cái sàn bằng phẳng, còn điện lưới là một cái kim. Chỗ yên tĩnh để đo nằm trên cái sàn, bên phải con dốc và cách xa cái kim. Một mô hình.

:::

::: check chk:noi-which-noise

@fig:noi-check-which cho thấy bốn bản ghi, từ A đến D. Bốn nguồn gây nhiễu là: nhiệt độ phòng giảm sau khi mặt trời lặn, quá ít photon, một sợi cáp nằm cạnh đầu dò, và một cái đèn nhấp nháy chậm.

1. Bản ghi nào thuộc về nguồn nào?
2. Trong bốn trường hợp, trường hợp nào đóng cửa thì đỡ, và trường hợp nào cần đèn sáng hơn?
3. Có một trường hợp loại bỏ được hoàn toàn, chỉ cần chọn đúng thời gian của một lần đọc. Trường hợp nào?

:::

::: figure fig:noi-check-which {fig=a3-02-check-which-noise width=1}

Dùng cho @chk:noi-which-noise. Số liệu mô phỏng.

:::
