---
title: Bài tập
source: content/T2-transport-phenomena-and-unit-operations/06-pipes-pumps-and-packed-beds/exercises.md
source_hash: e5002b88
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc cần số liệu. Ba sao có thể mất cả một buổi tối, và mỗi bài ba sao đều có gợi ý ở phần lời giải. Nếu không nói gì khác thì nước có 998 kg/m³ và 1,0 mPa s, không khí có 1,2 kg/m³ và 0,018 mPa s, không khí bên ngoài có 101,3 kPa, $g = 9{,}81$ m/s², và mọi ống đều nhẵn. Với những đáp số có hệ số ma sát thì hai chữ số là đủ. Số nào là bịa ra thì đề bài có nói.

## Những bước đầu tiên

::: exercise exr:pum-garden-hose {level=1 kind=computation}
Một ống tưới vườn dài 20 m, bề ngang bên trong 13 mm. Trong một phút, nó cho 15 L nước.

- *(a)* Tìm áp suất mà ma sát lấy đi, theo bốn bước của @ex:pum-four-steps.
- *(b)* Làm lại cho một ống mềm 19 mm.
- *(c)* Vòi có 3,0 bar. Trong hai ống, ống nào vẫn cho tia nước mạnh ở đầu ra khi dài 80 m?
:::

::: exercise exr:pum-read-four-points {level=1 kind=data views=true}
Dùng @fig:pum-friction-chart.

- *Đường cong:* đọc hệ số ma sát ở các số Reynolds 100, 1000, 20 000 và 1 000 000.
- *Kí hiệu:* tính lại bốn số ấy bằng @eq:pum-laminar và @eq:pum-smooth. Mắt bạn đọc lệch bao nhiêu phần trăm?
- *Các hạt:* vẽ một sợi mực màu trong ống, cho điểm thứ hai và cho điểm thứ ba.
- *(d)* Bạn trả lời gì khi có người hỏi $f$ ở 3000?
:::

::: exercise exr:pum-height-into-bar {level=1 kind=computation}
- *(a)* Một tháp nước cao hơn vòi 50 m. Ở vòi, áp suất nhiều nhất là bao nhiêu bar?
- *(b)* Ở đáy một bể bơi sâu 3 m, áp suất lên tai nhiều hơn ở mặt nước bao nhiêu?
- *(c)* Một ngôi làng nằm cao hơn máy bơm 120 m. Bơm phải cho áp suất ít nhất là bao nhiêu?
- *(d)* Một cái bơm cho cột áp 24 m. Với nước thì đó là bao nhiêu bar, và với một thứ dầu 900 kg/m³ thì bao nhiêu?
:::

::: exercise exr:pum-which-pump {level=1 kind=data}
Một đường ống đòi $H = 15 + 0{,}05\,\dot V^2$, tính bằng mét, với $\dot V$ bằng m³/h. Cần ít nhất 12 m³/h. Một cửa hàng có ba cái bơm. Cột áp của chúng, tính bằng mét, là số bịa ra.

| $\dot V$, m³/h | 0 | 5 | 10 | 15 | 20 |
| --- | ---: | ---: | ---: | ---: | ---: |
| bơm A | 20 | 19 | 16 | 11 | 4 |
| bơm B | 40 | 38 | 32 | 22 | 8 |
| bơm C | 60 | 50 | 20 | không có | không có |

- *(a)* Vẽ ba đường đặc tính và đường của ống lên cùng một tờ giấy.
- *(b)* Mỗi bơm cho lưu lượng bao nhiêu?
- *(c)* Bạn lấy bơm nào? Bơm C có cột áp lớn nhất. Vì sao điều đó không giúp được gì?
:::

::: exercise exr:pum-suction-on-a-mountain {level=1 kind=estimation}
Càng lên cao, áp suất không khí càng giảm. Có một quy tắc cho điều đó là $p = 101\ \text{kPa}\times\mathrm{e}^{-h/8\,\text{km}}$. Nước có 10 °C và áp suất hơi 1,2 kPa.

- *(a)* Ở 1500 m, ở 3000 m và ở 5000 m, một cái bơm hút nước lên cao nhất được bao nhiêu?
- *(b)* Một cái bơm thật cần 2,5 m ở cửa vào, và đường ống của nó lấy 1 m. Ở 3000 m, nó được đặt cao hơn mặt nước bao nhiêu?
- *(c)* Nếu trên đó nó phải *đẩy* nước lên 20 m thì cũng cái bơm ấy sẽ vất vả hơn hay nhẹ nhàng hơn?
:::

## Hai ý cùng một lúc

::: exercise exr:pum-eighty-or-hundred {level=2 kind=context}
Trang trại của @ex:pum-four-pipes phải chọn giữa 80 và 100 mm. Một mét ống 80 mm giá 12 đồng xu, một mét ống 100 mm giá 14 đồng xu. Một kilôoát giờ giá 0,20 đồng xu. Các giá này là bịa ra.

- *(a)* Sau bao nhiêu năm thì ống rộng hơn hoàn lại vốn?
- *(b)* Về sau trang trại cần 15 m³/h. Câu trả lời thay đổi thế nào? Hãy lấy cùng một $f$.
- *(c)* Hãy kể hai điều mà phép tính bỏ qua.
:::

::: exercise exr:pum-two-side-by-side {level=2 kind=data views=true}
Một cái bơm cho $H_\mathrm{p} = 20 - 0{,}05\,\dot V^2$ và một đường ống đòi $H = 5 + 0{,}10\,\dot V^2$, tính bằng mét và m³/h.

- *Kí hiệu:* tìm lưu lượng cho một bơm, cho hai bơm mắc song song và cho hai bơm mắc nối tiếp.
- *Đường cong:* vẽ cả bốn đường và đánh dấu ba điểm.
- *Lại kí hiệu:* một ống rộng hơn đòi $H = 5 + 0{,}01\,\dot V^2$. Hãy tìm ba lưu lượng ấy một lần nữa.
- *Lời:* viết một quy tắc dài một câu cho người bạn có hai cái bơm trong kho.
:::

::: exercise exr:pum-dirty-filter {level=2 kind=derivation}
Một bộ lọc cát làm việc chậm, nên chỉ phần thứ nhất của @eq:pum-ergun là đáng kể. Áp suất đặt lên tầng cát lúc nào cũng như nhau.

- *(a)* Cặn lấp đều vào các khe, và $\varepsilon$ giảm từ 0,40 xuống 0,36. Lưu lượng còn lại bao nhiêu phần?
- *(b)* Trong một bộ lọc khác, cặn nằm lại trên mặt thành một lớp 2 mm, với hạt 20 µm và $\varepsilon = 0{,}50$. Tính áp suất của lớp này ở 5 mm/s, rồi so với 1 m cát sạch 1 mm trong @ex:pum-sand-filter.
- *(c)* Dùng *(b)* để giải thích vì sao người ta cạo bỏ vài xentimét trên cùng của một bộ lọc chậm, còn phần dưới có thể để nguyên.
:::

::: exercise exr:pum-mixed-grains {level=2 kind=context}
Hai tầng hạt cao bằng nhau. Một tầng gồm các viên bi 5 mm. Trong tầng kia, khe giữa các viên bi như thế được lấp bằng cát 0,5 mm.

- *(a)* Khi không có cát, tầng bi có $\varepsilon = 0{,}40$. Cát lấp khe cũng có $\varepsilon = 0{,}40$ trong phần chỗ của riêng nó. Phần thể tích trống ở tầng thứ hai lớn bao nhiêu?
- *(b)* Bây giờ trong @eq:pum-ergun, đại khái phải tính với cỡ hạt nào? Với dòng chảy chậm, áp suất tăng cỡ luỹ thừa nào của mười?
- *(c)* Người ta làm đường trên một lớp đá. Vì sao thợ rửa sạch cát khỏi đá trước?
:::

::: exercise exr:pum-scale {level=2 kind=computation}
**Trở lực nào?** Nước cứng để lại cặn trong ống 50 mm của @ex:pum-four-pipes. Dọc cả đường ống, bề ngang nhỏ đi một phần mười.

- *(a)* Giữ nguyên lưu lượng. Áp suất tăng mấy lần? Hãy lấy cùng một $f$.
- *(b)* Giữ nguyên áp suất. Lưu lượng còn lại bao nhiêu phần?
- *(c)* Trên một đường ống khác, chỉ một phần mười chiều dài có lớp cặn này. Với cùng lưu lượng, áp suất ở đó tăng bao nhiêu?
- *(d)* Lớp cặn còn nhám nữa. Điều đó làm cho đáp số của bạn quá lớn hay quá nhỏ?
:::

::: exercise exr:pum-re-in-a-bed {level=2 kind=derivation}
Hãy lấy các ống nhỏ của @eq:pum-thin-pipe, với tốc độ $u_0/\varepsilon$ ở trong.

- *(a)* Chứng tỏ rằng số Reynolds của chúng là $\dfrac23\,\dfrac{\rho u_0d_\mathrm{p}}{\eta(1-\varepsilon)}$.
- *(b)* Tại chỗ hai phần của @eq:pum-ergun bằng nhau thì số ấy lớn bao nhiêu?
- *(c)* Trong ống thẳng, xoáy xuất hiện ở khoảng 2300. Điều gì làm cho tầng hạt khác đến thế?
:::

::: exercise exr:pum-three-tanks {level=2 kind=computation}
Một ống chính cấp nước cho ba bể bằng nhau qua ba ống (@fig:pum-problem-three-tanks). Mọi đầu ra đều ở cùng một độ cao, và mọi ống có cùng một $f$. Ống A là 20 mm và 10 m, ống B là 25 mm và 20 m, ống C là 32 mm và 100 m.

- *(a)* Đoán trước đã. Bể nào đầy trước tiên, và bể nào đầy sau cùng?
- *(b)* Chứng tỏ rằng lưu lượng trong mỗi ống tỉ lệ với $\sqrt{d^5/L}$.
- *(c)* Ống chính cho 10 m³/h. Qua mỗi ống có bao nhiêu?
- *(d)* Có người khoá ống B, còn áp suất của ống chính vẫn giữ nguyên. Lưu lượng ở A và C ra sao?
:::

::: figure fig:pum-problem-three-tanks {fig=t2-06-problem-three-tanks width=1}
Ba ống đi từ một ống chính vào ba bể bằng nhau: một ống hẹp và ngắn, một ống vừa, một ống rộng và dài. Bể nào đầy trước tiên?
:::

::: exercise exr:pum-sugar-in-air {level=2 kind=computation}
Các tinh thể đường 0,5 mm phải lơ lửng trong không khí 20 °C. Lấy 1590 kg/m³ cho đường và $\varepsilon = 0{,}42$.

- *(a)* @eq:pum-umf cho tốc độ bao nhiêu?
- *(b)* Dùng @eq:pum-ratio để xem có được bỏ phần thứ hai không. Với cả hai phần thì được 0,17 m/s. Đáp số *(a)* sai bao nhiêu phần trăm?
- *(c)* Dưới một tầng hạt 20 cm, áp suất lớn bao nhiêu? Hãy cho kết quả bằng pascal và bằng xentimét nước.
- *(d)* Tầng hạt ra sao khi mọi tinh thể bị nghiền còn một phần tư cỡ cũ?
:::

## Cho một buổi tối dài

::: exercise exr:pum-cheapest-width {level=3 kind=derivation}
Mỗi năm, một đường ống tốn $a\,x^{3/2}$, trong đó $x$ là bề ngang của nó chia cho 100 mm. Ma sát của nó tốn $b\,x^{-5}$ mỗi năm.

- *(a)* Vì sao ma sát có số mũ −5?
- *(b)* Tìm bề ngang có tổng thấp nhất.
- *(c)* Chứng tỏ rằng ở điểm thấp nhất, tiền ống gấp $10/3$ lần tiền ma sát, dù $a$ và $b$ là bao nhiêu.
- *(d)* Đặt $a = 1500$ và $b = 112$ (số bịa ra, tính bằng đồng xu cho mỗi năm). Tìm bề ngang tốt nhất. Dùng 63 mm thì phải trả thêm bao nhiêu, và dùng 100 mm thì thêm bao nhiêu?
- *(e)* Giá năng lượng tăng gấp đôi. Bề ngang tốt nhất thay đổi bao nhiêu phần trăm?
:::

::: exercise exr:pum-carry-sand-up {level=3 kind=estimation}
Nước phải mang cát đi lên trong một ống đứng 100 mm.

- *(a)* Dùng định luật Stokes tính xem một hạt 0,5 mm chìm nhanh bao nhiêu trong nước đứng yên. Kiểm tra Re. Vì sao đáp số này phải sai, và sai về phía nào?
- *(b)* Đến số Reynolds cỡ vài trăm, lực cản lên một hạt bằng lực cản Stokes nhân với $1 + 0{,}15\,\mathrm{Re}^{0{,}687}$ (@sec:vsc-stokes-stops). Hãy thử số để tìm tốc độ.
- *(c)* Cần lưu lượng ít nhất bao nhiêu L/s? Trong thực tế bạn sẽ lấy bao nhiêu, và vì sao?
- *(d)* Một hạt 1 mm chìm với 0,16 m/s. Hãy so sự tăng này với bình phương của cỡ hạt.
:::

::: exercise exr:pum-magic-device {level=3 kind=context}
**Điều này có đúng được không?** Một người bán hàng viết: "Hãy kẹp thiết bị của chúng tôi lên ống nước nhà bạn. Nó sắp nước lại cho có trật tự, và bơm của bạn chỉ cần một nửa công suất." Ngôi nhà có một cái bơm nâng nước lên 30 m và cho 20 m ở vòi. Ma sát lấy 3 m.

- *(a)* Giả sử thiết bị lấy đi *toàn bộ* ma sát. Công suất tiết kiệm được bao nhiêu phần?
- *(b)* Bây giờ là một đường ống dài trên đất bằng, nơi ma sát là tất cả. Muốn còn một nửa công suất thì $f$ phải giảm mấy lần? Hãy so với ống nhẵn trong @fig:pum-friction-chart. Ống thép có $f = 0{,}023$ ở Re = 70 000.
- *(c)* Trước khi mua, bạn muốn thấy người ta đo điều gì? Hãy nêu một phép thử có đối chứng.
- *(d)* Có những cách trung thực nào để tiết kiệm một nửa công suất trong một đường ống dài?
:::

::: exercise exr:pum-three-grains-wide {level=3 kind=data}
**Làm cho nó gãy.** Có người đổ các viên bi 5 mm vào một ống 15 mm rồi cho nước chảy qua chậm rãi. Áp suất đo được đem so với @eq:pum-ergun, với $\varepsilon = 0{,}40$. Các con số là bịa ra.

| Ống chia cho bi | 3 | 5 | 10 | 20 | 50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| đo được chia cho tính ra | 0,40 | 0,62 | 0,83 | 0,92 | 0,98 |

- *(a)* Vẽ tỉ số theo hàng thứ nhất. Từ bề ngang nào trở đi, bạn tin công thức đến mức 10 %?
- *(b)* Ở sát thành phẳng, các viên bi không nằm khít được như ở bên trong. $\varepsilon$ nào giải thích được số đầu tiên, nếu chỉ phần thứ nhất của phương trình là đáng kể? Hãy thử số.
- *(c)* Có một tác dụng thứ hai theo chiều ngược lại. Thành ống cũng giữ nước, mà @eq:pum-ergun không tính đến thành này. Với ống 15 mm, hãy tính diện tích thành ống và diện tích bề mặt các viên bi trong một mét.
- *(d)* Một sinh viên làm mô hình nhỏ của một thiết bị phản ứng lớn, chỉ rộng bằng 3 viên bi, rồi đo áp suất trong đó. Bạn khuyên điều gì?
:::
