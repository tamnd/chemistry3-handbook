---
title: Bài tập
source: content/F1-mathematics-for-chemists/04-slopes/exercises.md
source_hash: b71a7a2b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu. Hai sao cần hai ý, hoặc cần một đồ thị. Ba sao có thể mất cả buổi tối, và mỗi bài ấy có một gợi ý ở phần lời giải. Bạn cần bút chì, thước kẻ và máy tính bỏ túi có $\mathrm{e}^x$ và $\ln$. Trước khi tính một độ dốc, hãy đoán dấu của nó.

## Những bước đầu

::: exercise exr:slo-four-curves {level=1 kind=data}
@fig:slo-prob-curves cho thấy bốn nồng độ. Hãy xếp chúng theo độ cao lúc 1 phút, rồi theo độ lớn của tốc độ lúc 1 phút. Làm lại như thế cho lúc 8 phút. Chất nào cao nhất cả hai lần, và có lúc nào chất ấy nhanh nhất không?
:::

::: figure fig:slo-prob-curves {fig=f1-04-prob-curves width=0.85}
Cho @exr:slo-four-curves. Bốn nồng độ theo thời gian. Các đường cong là tự đặt ra.
:::

::: exercise exr:slo-six-units {level=1 kind=computation}
Bạn vẽ đại lượng thứ nhất theo trục đứng và đại lượng thứ hai theo trục ngang. Hãy cho biết đơn vị của độ dốc. Ở câu nào làm được, hãy nói bằng lời xem độ dốc cho biết điều gì.

1. khối lượng của một mẫu, tính bằng gam, theo lượng chất, tính bằng mol;
2. độ hấp thụ, một con số thuần tuý, theo nồng độ, tính bằng mol/L;
3. áp suất không khí, tính bằng bar, theo độ cao, tính bằng kilômét;
4. logarit của hằng số tốc độ theo nhiệt độ, tính bằng kelvin;
5. lượng khí, tính bằng mol, theo thể tích của nó, tính bằng lít;
6. độ dốc của một nồng độ, tính bằng mol/L trên giây, theo thời gian, tính bằng giây.
:::

::: exercise exr:slo-sketch {level=1 kind=data views=true}
@fig:slo-prob-sketch cho thấy một nồng độ trong sáu giờ. Hãy vẽ thêm một hệ trục ở bên dưới, với cùng trục thời gian. Trên đó hãy vẽ độ dốc, có ghi số. Vào những lúc nào thì không có độ dốc? Lúc ấy độ dốc làm gì?

Hai đồ thị ấy là một cách nhìn. Bây giờ hãy cho một cách nhìn khác. Chất tan có màu xanh lam. Một người không có dụng cụ đo và không có đồ thị nhìn thấy gì trong cốc suốt sáu giờ ấy?
:::

::: figure fig:slo-prob-sketch {fig=f1-04-prob-sketch width=0.85}
Cho @exr:slo-sketch. Một nồng độ tăng lên, giảm xuống rồi đứng ở không. Các con số là tự đặt ra.
:::

::: exercise exr:slo-which-tangent {level=1 kind=context}
Có người đã học thuộc câu này: "Tiếp tuyến là đường thẳng chỉ gặp đường cong tại một điểm." Hãy nhìn bốn đường thẳng đi qua P trong @fig:slo-prob-which-tangent. Những đường nào là tiếp tuyến tại P? Với những đường nào trong bốn đường, câu ấy trả lời sai? Hãy viết một câu tốt hơn.
:::

::: figure fig:slo-prob-which-tangent {fig=f1-04-prob-which-tangent width=1}
Cho @exr:slo-which-tangent. Bốn đường thẳng đi qua điểm P của một đường cong.
:::

::: exercise exr:slo-squeeze {level=1 kind=computation}
Một mol khí lí tưởng ở 298,15 K và 10 bar. Thể tích của nó là bao nhiêu, và ở đó độ dốc của thể tích theo áp suất là bao nhiêu? Hãy dùng độ dốc để nói khí co lại bao nhiêu khi áp suất tăng 0,5 bar. Rồi tính độ biến thiên chính xác. Vì sao độ biến thiên chính xác lại nhỏ hơn?
:::

::: exercise exr:slo-two-mays {level=1 kind=data}
Đây là các số đo $\ce{CO2}$ ở Mauna Loa vào tháng 5 của năm năm khác nhau [@scripps2026].

| Tháng 5 năm | 2005 | 2010 | 2015 | 2020 | 2025 |
| --- | --- | --- | --- | --- | --- |
| $\ce{CO2}$, ppm | 382,05 | 393,16 | 404,51 | 416,58 | 429,66 |

Hãy tính bốn độ dốc trung bình. Từ độ dốc này sang độ dốc sau, chúng thay đổi thế nào? Tháng 9 năm 2025, số đo là 424,11 ppm. Một tờ báo lấy tháng 5 năm 2020 và tháng 9 năm 2025, rồi viết rằng mức tăng đã chậm lại còn 1,4 ppm mỗi năm. Hãy kiểm tra con số ấy. Câu ấy sai ở đâu?
:::

::: exercise exr:slo-rate-falls {level=1 kind=context views=true}
Đây là ba câu trong sổ tay phòng thí nghiệm. Với mỗi câu, hãy cho biết dấu của độ dốc và dấu của đạo hàm cấp hai, rồi phác một đoạn của đường cong.

1. "Sản phẩm vẫn hình thành, nhưng ngày càng chậm."
2. "Nhiệt độ giảm, và mỗi phút lại giảm nhanh hơn."
3. "Độ hấp thụ đã thôi tăng và bắt đầu giảm."
:::

## Hai ý cùng lúc

::: exercise exr:slo-80 {level=2 kind=computation}
Một phản ứng có năng lượng hoạt hoá 80 kJ/mol. Khi thêm một kelvin, hằng số tốc độ của nó tăng bao nhiêu phần trăm, ở 25 °C và ở 100 °C? Hãy dùng @eq:slo-arrhenius. Bây giờ, từ mỗi nhiệt độ ấy, hãy tăng thêm mười kelvin. Tính xem hằng số tốc độ tăng bao nhiêu lần, trước hết từ độ dốc của $\ln k$, rồi từ chính định luật. Câu "thêm mười độ, nhanh gấp đôi" đúng hơn ở nhiệt độ nào?
:::

::: exercise exr:slo-inverse-square {level=2 kind=derivation}
Hãy tìm độ dốc của $1/x^2$ từ đầu, như chúng ta đã làm với $x^2$ và $1/V$: viết độ dốc trung bình trên một bước $\Delta x$, quy đồng hai phân số, chia, rồi cho bước nhỏ dần. So sánh với @eq:slo-power. Sau đó dùng máy tính bỏ túi để thử kết quả tại $x = 2$ với $\Delta x = 0{,}01$.
:::

::: exercise exr:slo-c-over-t {level=2 kind=data}
Một chất phản ứng theo $c = c_0\,\mathrm{e}^{-kt}$ với $k = 0{,}050$ trên phút.

| Thời gian, min | 0 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- |
| Nồng độ, mmol/L | 100,0 | 60,7 | 36,8 | 22,3 | 13,5 |

Một người bạn tính tốc độ lúc 20 phút là $36{,}8/20 = 1{,}84$ mmol/L trên phút. Hãy tính tốc độ thật từ công thức. Bạn ấy có đúng không? Thử như vậy với lúc 10 phút và lúc 30 phút. Rồi hãy nói vì sao cách ấy đúng lúc 20 phút, và chỉ đúng lúc ấy.
:::

::: exercise exr:slo-match {level=2 kind=data views=true}
Trong @fig:slo-prob-match, hàng trên có ba nồng độ, còn hàng dưới có các độ dốc của chúng, theo một thứ tự khác. Độ dốc nào thuộc về đường cong nào? Hãy nêu một lí do cho mỗi cặp. Rồi hãy rời các đồ thị và viết cho mỗi cặp một câu về các hạt đã tan: trong một giọt dung dịch, số hạt tăng hay giảm, và nhanh nhất vào lúc nào?
:::

::: figure fig:slo-prob-match {fig=f1-04-prob-match width=1}
Cho @exr:slo-match. Hàng trên: ba nồng độ theo thời gian. Hàng dưới: các độ dốc của chúng, đã đảo thứ tự. Các đường nét đứt là mức không của độ dốc. Các đường cong được tính ra.
:::

::: exercise exr:slo-three-absorbances {level=2 kind=data}
Một dung dịch có màu có độ hấp thụ 0,701 ở 400 nm, 0,748 ở 410 nm và 0,722 ở 420 nm. Nếu gần đỉnh có thể thay đường cong bằng một parabol, đỉnh nằm ở bước sóng nào? Ở đó độ hấp thụ là bao nhiêu? Mỗi số đo có thể sai 0,002. Hãy tăng số đo đầu lên chừng ấy và giảm số đo cuối đi chừng ấy. Đỉnh xê dịch bao nhiêu? In kết quả là 411,438 nm thì có trung thực không?
:::

::: exercise exr:slo-cold-lake {level=2 kind=estimation}
Một cái hồ sâu 10 m, chỗ nào cũng có nhiệt độ 8 °C. Không khí lạnh lấy đi 100 jun mỗi giây từ mỗi mét vuông. Con số này là giả định. Mất bao lâu thì cả hồ xuống đến 4 °C? Sau đó chỉ có lớp trên cùng nguội đi. Mất bao lâu thì một lớp dày 10 cm đi từ 4 °C xuống 0 °C? Một kilôgam nước cần 4,2 kJ cho mỗi kelvin. So sánh hai thời gian ấy, bạn nói được gì về ao nhỏ và hồ lớn? Đây là một bài tính trên giấy. Nó không cho biết khi nào băng chịu được một người.
:::

::: exercise exr:slo-best-gap {level=2 kind=computation}
Bạn muốn có độ dốc của đường cong năm 1850 tại 60 phút từ hai số đo, một số đo trước đó $h$ phút và một số đo sau đó $h$ phút. Nhiễu gây ra sai số $\sqrt{2}\,\sigma/(2h)$ với $\sigma = 0{,}1$ độ. Với đường cong $D\,\mathrm{e}^{-kt}$, độ cong gây ra sai số gần bằng $D\,k^3h^2/6$. Ở đây $D$ là khoảng cách đến điểm cuối tại 60 phút, bằng 54,3 độ, và $k = 0{,}0031$ trên phút. Hãy tính cả hai sai số cho $h$ = 15; 30; 45; 60 và 90 phút. Cộng bình phương của chúng rồi lấy căn. $h$ nào tốt nhất? Trong bài chúng tôi đã lấy 15. Chọn thế có tốt không?
:::

## Những bài dài hơn

::: exercise exr:slo-why-peak {level=3 kind=derivation}
Người ta chuẩn độ một acid mạnh bằng một base mạnh. Gọi $d$ là phần acid nhiều hơn base: $d = [\ce{H^+}] - [\ce{OH^-}]$. Các giọt làm $d$ thay đổi đều đặn. Nước giữ cho $[\ce{H^+}][\ce{OH^-}] = K_\mathrm{w}$, bằng $1{,}0 \times 10^{-14}$ khi nồng độ tính bằng mol/L.

1. Hãy tìm $[\ce{H^+}]$ từ $d$, rồi tìm độ dốc của pH theo $d$.
2. Với $d$ nào thì độ dốc mạnh nhất, không kể dấu? Khi đó nó lớn bao nhiêu?
3. Trong bình có 25 mL acid, và cả hai dung dịch đều là 0,100 mol/L. Tại điểm tương đương, mỗi mililít làm $d$ thay đổi bao nhiêu? Ở đó độ dốc của pH theo mililít lớn bao nhiêu?
4. Ở nửa chiều cao, đỉnh rộng bao nhiêu mililít? Một giọt có khoảng 0,05 mL. Máy đo cho thấy được gì của đỉnh này?
:::

::: exercise exr:slo-warm-room {level=3 kind=data}
Hãy kiểm tra ý này: gần trưa, căn phòng ấm đã làm phản ứng của Wilhelmy nhanh hơn. Các nhiệt độ trong bảng của ông là 15,5 °C lúc 15 phút, 18 °C lúc 330, 16 °C lúc 390, 15 °C lúc 510 và 14,5 °C lúc 630.

| Thời gian, min | 15 | 105 | 270 | 390 | 510 | 630 |
| --- | --- | --- | --- | --- | --- | --- |
| Góc, ° | 43,75 | 28,25 | 8,25 | −1,75 | −7,00 | −10,00 |

1. Hãy tính tốc độ tương đối trong các khoảng từ 15 đến 105, từ 270 đến 390 và từ 510 đến 630 phút, bằng logarit của khoảng cách đến $-18{,}54$ độ.
2. Nếu mỗi số đo sai 0,1 độ, sai số của mỗi tốc độ là bao nhiêu?
3. Ba giá trị ấy có đi theo nhiệt độ không? Từ giá trị thứ nhất và thứ hai sẽ tính ra năng lượng hoạt hoá nào, nếu giá trị thứ nhất ứng với 15,5 °C và giá trị thứ hai ứng với 17,5 °C?
4. Wilhelmy cho điểm cuối là $-17{,}98$ độ với giờ ấm nhất và $-18{,}89$ độ với giờ sau cùng. Hãy dùng hai số này cho khoảng thứ hai và khoảng thứ ba. Năng lượng hoạt hoá tính giữa hai khoảng ấy thay đổi thế nào, và bạn tin nó đến đâu?
:::

::: exercise exr:slo-two-decays {level=3 kind=derivation}
Trong một ống nhỏ có hai loại hạt nhân cùng phân rã, không loại nào ảnh hưởng đến loại kia: $N = N_1 + N_2$, với các hằng số $k_1$ và $k_2$. Hãy chứng tỏ rằng tốc độ tương đối $-\mathrm{d}\ln N/\mathrm{d}t$ là trung bình của $k_1$ và $k_2$, trong đó mỗi loại được tính theo tỉ lệ của mình. Hãy chứng tỏ rằng trung bình này chỉ có thể giảm theo thời gian. Đồ thị của $\ln N$ trông thế nào, và làm sao đọc được cả hai hằng số từ đồ thị ấy?
:::

::: exercise exr:slo-when-does-it-show {level=3 kind=data}
Bảng này ghi giá trị $\ce{CO2}$ của tháng cao nhất và tháng thấp nhất ở Mauna Loa trong tám năm, tính bằng ppm [@scripps2026].

| Năm | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Cao nhất | 411,94 | 414,90 | 416,58 | 419,42 | 420,90 | 424,12 | 427,17 | 429,66 |
| Thấp nhất | 405,46 | 408,61 | 410,71 | 413,36 | 415,38 | 417,38 | 421,60 | 424,11 |

Mỗi năm bạn chỉ được đo không khí một lần, vào một tháng do người khác chọn. Phải cách nhau bao nhiêu năm thì giá trị sau chắc chắn lớn hơn giá trị trước? Trước hết hãy ước lượng từ độ lớn của mùa và mức tăng của một năm. Rồi kiểm tra bằng bảng. Câu trả lời của bạn dạy ta điều gì về một xu hướng chỉ được đo trong thời gian ngắn?
:::
