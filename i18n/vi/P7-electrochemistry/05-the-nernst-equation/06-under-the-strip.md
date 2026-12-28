---
title: Dưới dải giấy
source: content/P7-electrochemistry/05-the-nernst-equation/06-under-the-strip.md
source_hash: 9f23558c
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần các bảng dưới đây và một bảng tính, hoặc một máy tính bỏ túi có phím $\ln$. Một chương trình đã gõ lại các điện áp từ ảnh chụp những trang in, và một lần gõ thứ hai, cũng do một chương trình, cho kết quả trùng khớp. Chưa có người nào so chúng với bài báo.

## Câu hỏi {#sec:nst-the-question}

Trong 77 điện áp bị che, bạn viết ra được bao nhiêu số đúng đến một milivôn? Và khi bạn trượt một số, cái gì đã giới hạn bạn?

::: lab lab:nst-within-a-millivolt (Bảy mươi bảy con số) {kind=data data=P2/bates-bower-1954 materials=none}

Đây là tất cả những gì bạn được cho. Hàng đầu là số đo, ở 0,001 mol/kg [@bates1954]. Những cột khác là $RT/F$ và hai hằng số của đám mây, cho $\ln\gamma_\pm = -A\sqrt m/(1 + Ba\sqrt m)$. Chúng đến từ hằng số điện môi và khối lượng riêng của nước sạch [@iapws2011]. Không cái pin nào góp phần vào chúng.

| $t$, °C | $E$ ở 0,001 mol/kg, mV | $RT/F$, mV | $A$ | $B$, nm⁻¹ |
| --- | --- | --- | --- | --- |
| 0 | 563,30 | 23,538 | 1,129 | 3,24 |
| 10 | 570,19 | 24,400 | 1,146 | 3,26 |
| 20 | 576,31 | 25,262 | 1,165 | 3,28 |
| 25 | 579,09 | 25,693 | 1,175 | 3,28 |
| 30 | 581,78 | 26,123 | 1,185 | 3,29 |
| 40 | 586,83 | 26,985 | 1,206 | 3,31 |
| 50 | 591,25 | 27,847 | 1,230 | 3,33 |
| 60 | 595,25 | 28,709 | 1,254 | 3,34 |
| 70 | 598,60 | 29,570 | 1,281 | 3,36 |
| 80 | 601,50 | 30,432 | 1,309 | 3,38 |
| 90 | 604,30 | 31,294 | 1,339 | 3,40 |

**Việc của bạn.** Với máy tính bỏ túi, hãy lấy hai nhiệt độ. Với bảng tính, hãy lấy tất cả.

1. Dùng @eq:nst-common-cell để chứng tỏ rằng ở cùng một nhiệt độ, hai hàng lệch nhau
$$ E(m) - E(\qty{0.001}{}) = -\frac{2RT}{F}\left[\ln\frac{m}{\qty{0.001}{}} + \ln\gamma_\pm(m) - \ln\gamma_\pm(\qty{0.001}{})\right]. $$
2. Lấy $a = \qty{0.50}{nm}$. Tính $\ln\gamma_\pm$ cho 0,001; 0,002; 0,005; 0,01; 0,02; 0,05; 0,07 và 0,1 mol/kg.
3. Dự đoán bảy điện áp của mỗi nhiệt độ. Viết chúng ra với hai chữ số thập phân của milivôn.
4. Tính cả $E^\circ$ cho các nhiệt độ của bạn.
5. Trước khi xem kết quả, hãy nói bạn dự đoán chỗ sai lớn nhất ở góc nào của trang, và nó mang dấu gì.
6. Bây giờ sang mục sau và làm phép trừ. Đếm những chỗ sai dưới 1 mV. Tính độ lớn trung bình của các chỗ sai.
7. Làm lại bước 3 với $a = 0$, và với một cỡ ion do bạn chọn. Với acid này, bạn sẽ lấy cỡ nào?
:::

Một con số để thử bảng tính của bạn: ở 60 °C và 0,02 mol/kg, bạn phải được 429,32 mV.

Hãy tự làm trước. Phần còn lại của trang có các số bị che và kết quả của chúng tôi.

## So sánh {#sec:nst-under-the-strip}

Các điện áp tính bằng mV, từ 0 đến 40 °C:

| $m$, mol/kg | 0 | 10 | 20 | 25 | 30 | 40 |
| --- | --- | --- | --- | --- | --- | --- |
| 0,002 | 531,31 | 537,01 | 541,98 | 544,18 | 546,28 | 550,18 |
| 0,005 | 489,31 | 493,51 | 496,95 | 498,40 | 499,77 | 502,11 |
| 0,01 | 457,87 | 460,91 | 463,23 | 464,12 | 464,93 | 466,13 |
| 0,02 | 426,69 | 428,53 | 429,85 | 430,19 | 430,44 | 430,49 |
| 0,05 | 385,88 | 386,36 | 386,13 | 385,79 | 385,33 | 383,91 |
| 0,07 | 370,94 | 370,89 | 370,16 | 369,57 | 368,85 | 366,91 |
| 0,1 | 355,05 | 354,44 | 353,16 | 352,33 | 351,34 | 348,88 |

Và từ 50 đến 90 °C:

| $m$, mol/kg | 50 | 60 | 70 | 80 | 90 |
| --- | --- | --- | --- | --- | --- |
| 0,002 | 553,44 | 556,28 | 558,48 | 560,20 | 561,90 |
| 0,005 | 503,88 | 505,17 | 505,89 | 506,20 | 506,30 |
| 0,01 | 466,78 | 466,94 | 466,55 | 465,70 | 464,80 |
| 0,02 | 430,06 | 429,09 | 427,64 | 425,80 | 423,80 |
| 0,05 | 382,11 | 379,69 | 376,91 | 373,70 | 370,30 |
| 0,07 | 364,61 | 361,74 | 358,48 | 354,80 | 350,90 |
| 0,1 | 346,08 | 342,75 | 339,04 | 334,90 | 330,40 |

::: figure fig:nst-seventy-seven-errors {fig=p7-05-seventy-seven-errors width=1}
Các chỗ sai của chúng tôi, dự đoán trừ bài báo, với cỡ ion 0,50 nm. Mỗi chấm là một trong 77 số. Dải xám rộng 1 mV về mỗi phía. Vòng tròn đánh dấu số duy nhất nằm ngoài, ở 0,1 mol/kg và 10 °C. Số liệu từ [@bates1954].
:::

**Kết quả đếm.** Chúng tôi có 76 trên 77 số trong khoảng 1 mV. Độ lớn trung bình của các chỗ sai là 0,27 mV. Đến 0,02 mol/kg, không chỗ sai nào lớn hơn 0,23 mV.

**Góc trang.** Các chỗ sai nằm ở phía acid đặc của trang, và gần như tất cả đều dương. Ta bớt của acid hơi quá tay, vậy đám mây thật của nó mỏng hơn đám mây của ta. Với $a = 0{,}55$ hay 0,60 nm thì đủ cả 77. Với $a = 0$ chỉ được 29, và khi không có đám mây nào thì được 11.

**Phần nào đã làm việc?** Hãy bỏ một phần đi rồi xem. Nếu bạn dùng $RT/F$ của 25 °C cho mọi nhiệt độ, chỉ còn 9 trong 77 số, và số tệ nhất lệch 49 mV. Nếu bạn dùng *đám mây* của 25 °C cho mọi nhiệt độ, còn 71 số. Vậy hệ số gánh gần hết ảnh hưởng của nhiệt độ trong trang này.

**Hàng đầu ra làm chứng.** Từ hàng ấy, ta được $E^\circ = 236{,}51$; 222,31; 196,46 và 169,44 mV ở 0, 25, 60 và 90 °C. Các tác giả có 236,55; 222,34; 196,49 và 169,52 mV. Chỉ một hàng pin đã làm công việc của cả trang, vì cả trang là một định luật.

**Một lỗi in dưới dải giấy.** Ở 10 °C và 0,02 mol/kg, chỗ sai của chúng tôi là 0,21 mV, còn hai số bên cạnh có 0,10 và 0,09. Tập P2 đã tìm ra lí do: số in 428,53 phải là 428,63. Một lời dự đoán tốt có thể sửa được một trang in.

## Cái gì làm nên một milivôn? {#sec:nst-budget}

::: figure fig:nst-budget-of-a-millivolt {fig=p7-05-budget-of-a-millivolt width=1}
Sai sót lớn bao nhiêu thì đáng một milivôn trong cái pin này, ở 0,01 mol/kg và 25 °C. Các thanh cho thấy chỗ sai tính bằng mV do một sơ suất thường gặp ở mỗi số đầu vào. Hình tính ra.
:::

| Một sơ suất | làm điện áp lệch |
| --- | --- |
| 1 phần trăm ở nồng độ molan | 0,51 mV |
| hydrogen ở 1 bar thay vì 1 atm | 0,17 mV |
| quên hơi nước lẫn trong hydrogen, 3 phần trăm | 0,41 mV |
| cỡ ion 0,40 thay vì 0,50 nm | 0,15 mV |
| không có đám mây nào | 5,2 mV |

Ngày nay, *đọc* được một phần mười milivôn là chuyện dễ. Muốn thật sự *có* nó, bạn phải biết lượng acid đúng đến 0,2 phần trăm, và bạn phải trừ hơi nước ra khỏi áp suất.

## Bảy cái cốc, chỉ để xem {#sec:nst-watched}

Trang tiếp theo là của giáo viên. Nó cho thấy hệ số khi có *hai* electron.

::: lab lab:nst-seven-ratios (Bảy tỉ số của đồng và kẽm, chỉ để xem) {kind=supervised data=P2/nbs-270}

Bạn xem, và chỉ giáo viên làm. Một số giáo viên cho xem dãy pin này trong phòng thí nghiệm của trường, theo nội quy của trường. Nếu trường bạn không làm, hãy lấy các điểm của hình bên dưới. Bạn không mất gì cả. Trang này không nói cách làm, và không ai làm nó ở nhà.

::: safety {ghs=GHS05,GHS07,GHS09}

Hai muối kim loại ở thể rắn mang những kí hiệu này. Chúng làm hại mắt, chúng có hại khi nuốt phải, và chúng đầu độc nước có sinh vật sống.

- **Chỉ xem:** trong lớp, bạn đeo kính bảo hộ và không chạm vào cốc cũng như vào các lá kim loại.
- **Trong phòng:** khi có chuyện không ổn, hãy làm theo lời giáo viên. Giáo viên cũng là người thu gom các dung dịch.

:::

Cái pin gồm đồng trong ion của nó và kẽm trong ion của nó, có một cây cầu nối. Từ cốc này sang cốc khác, chỉ tỉ số $Q_\mathrm{r} = a(\ce{Zn^2+})/a(\ce{Cu^2+})$ thay đổi.

1. Trước lần đọc đầu tiên, hãy viết ra điều bạn dự đoán cho mỗi tỉ số. Lấy $E^\circ = \qty{1.1015}{V}$ và hai electron.
2. Chép lại bảng và điền số mà đồng hồ chỉ.
3. Vẽ cả hai hàng theo $\lg Q_\mathrm{r}$. Đọc độ dốc của mỗi hàng.
4. Đánh dấu mỗi số là "đã thấy" hay "tính ra".

| $\lg Q_\mathrm{r}$ | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dự đoán, V | | | | | | | |
| đã thấy, V | | | | | | | |

:::

::: figure fig:nst-seven-ratios {fig=p7-05-seven-ratios width=1}
Điều định luật dự đoán cho đồng và kẽm tại 25 °C. Độ dốc là $-29{,}6$ mV cho mỗi hệ số mười, bằng một nửa so với khi có một electron. Các điểm được tính từ năng lượng Gibbs [@wagman1968]. Chúng không phải là số đo.
:::

Định luật dự đoán 1,190; 1,161; 1,131; 1,102; 1,072; 1,042 và 1,013 V. Một dãy cốc thật cho một đường thoải hơn hoặc bị dời đi. Có ba lí do chắc chắn. Các ion có hai điện tích, nên đám mây của chúng dày đặc. Các lượng ghi trên nhãn là nồng độ, còn định luật đòi hoạt độ. Và cây cầu cộng thêm vài milivôn của riêng nó (@sec:sit-two-waters). Đừng sửa các số đọc được. Hãy hỏi lí do nào có đúng dấu và đúng độ lớn.

## Thay đổi một điều {#sec:nst-change-one-thing}

- Che hàng trên cùng và cho mình hàng *dưới cùng*. Bây giờ bạn được bao nhiêu trong 77 số? Vì sao ít hơn?
- Lấy hai hàng, 0,001 và 0,1 mol/kg ở 25 °C, và không cho cỡ ion. Với $a$ nào thì chúng cho cùng một $E^\circ$?
- Đặt $A$ và $B$ của 25 °C vào mọi cột, rồi xem những nhiệt độ nào rời khỏi dải trước tiên.
