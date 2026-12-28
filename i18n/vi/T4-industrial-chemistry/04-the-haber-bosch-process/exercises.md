---
title: Bài tập
source: content/T4-industrial-chemistry/04-the-haber-bosch-process/exercises.md
source_hash: 5dec8a80
translator: agent:vi-2026-12
reviewed_by: ""
---

Một sao là bước đầu tiên. Hai sao cần hai ý, hoặc một đồ thị. Ba sao có thể mất cả buổi tối, và bài nào cũng có một gợi ý trong phần lời giải. Nếu không nói gì khác thì khí gồm một phần nitơ và ba phần hydrogen, các chất khí là lí tưởng, $\Delta H^\circ = -46{\,}110$ J/mol, $\Delta S^\circ = -99{,}4$ J/(K mol) và $\Delta C_p^\circ = -22{,}7$ J/(K mol) cho một mol ammonia ở 25 °C. Con số không có nguồn là số tròn của chính chúng tôi. Mọi nhà máy ở đây đều chỉ có trên giấy.

## Những bước đầu tiên

::: exercise exr:hab-cool-point {level=1 kind=computation}
Một chất xúc tác mới làm việc ở 350 °C. Nhà máy có 100 bar.

- *(a)* Tính $\ln K$ với đường thẳng và với chỗ uốn cong, như trong @ex:hab-one-point.
- *(b)* Tính $c$, rồi tính phần ammonia khi cân bằng.
- *(c)* Đặt kết quả trở lại vào vế trái của @eq:hab-share. Có khớp không?
- *(d)* So với 450 °C và 200 bar trong @fig:hab-against-temperature. Nhà máy được thêm gì, và tiết kiệm được gì?
:::

::: exercise exr:hab-at-300-degrees {level=1 kind=context}
Có người tìm ra một chất xúc tác làm việc ở 300 °C tốt như sắt làm việc ở 450.

::: figure fig:hab-problem-new-catalyst {fig=t4-04-problem-new-catalyst width=1}
Cho @exr:hab-at-300-degrees. Ammonia khi cân bằng theo áp suất, ở hai nhiệt độ.
:::

- *(a)* Đọc phần ammonia ở 300 °C cho 20 và cho 50 bar.
- *(b)* Ở 450 °C, chất xúc tác cũ cần áp suất nào để có cùng phần ammonia như chất mới ở 20 bar?
- *(c)* Cạnh nào của cửa sổ trong @fig:hab-operating-window dời đi, và cạnh nào thì *không*, tuy trông có vẻ như thế?
- *(d)* Khí từ Chương 3 đến với 25 bar. Nhà máy có lẽ bỏ được cỗ máy nào?
- *(e)* Trên ammonia lỏng ở 20 °C dưới không lúc nào cũng có khí ammonia với áp suất khoảng 2 bar. Sau thiết bị làm mát, phần ammonia còn lại trong khí là bao nhiêu ở 200 bar, và bao nhiêu ở 20 bar? Điều này nói gì về câu *(d)*?
:::

::: exercise exr:hab-four-flows {level=1 kind=computation}
Trong cái vòng của @fig:hab-problem-loop, mỗi giây có 100 mol nitơ và hydrogen đi vào. Trong đó không có argon. 20 phần trăm khí vào tháp phản ứng, và 3 phần trăm khí chưa phản ứng bị xả đi.

::: figure fig:hab-problem-loop {fig=t4-04-problem-loop-with-numbers width=1}
Cho @exr:hab-four-flows. Còn thiếu bốn dòng.
:::

- *(a)* Tìm a, dòng đi vào tháp.
- *(b)* Tìm b, dòng ammonia. Hãy nhớ rằng hai mol khí thành một mol ammonia.
- *(c)* Tìm c và d.
- *(d)* Bao nhiêu phần trăm khí mới trở thành ammonia? Kiểm tra bằng @eq:hab-loop.
- *(e)* Kiểm tra khối lượng: thứ gì đi vào thì phải đi ra ở b và c.
:::

::: exercise exr:hab-hundred-kilograms {level=1 kind=computation}
Một người nông dân mua 100 kg ammonia dưới dạng phân bón.

- *(a)* Đó là bao nhiêu mol, và trong đó có bao nhiêu kilôgam nitơ?
- *(b)* Phương trình đòi bao nhiêu kilôgam methane (@eq:hab-whole)?
- *(c)* Một nhà máy tốt lấy 28 GJ cho một tấn. Với 100 kg thì đó là bao nhiêu kilôgam methane, nếu methane cho 802,3 kJ/mol?
- *(d)* Ứng với câu *(b)* là bao nhiêu carbon dioxide, và ứng với câu *(c)* là bao nhiêu?
- *(e)* Một ngôi nhà cần 40 GJ mỗi năm để sưởi. Năng lượng của câu *(c)* sưởi ấm nó được bao nhiêu ngày?
:::

## Hai ý cùng một lúc

::: exercise exr:hab-argon-account {level=2 kind=computation}
Khí mới có 1 mol argon trong 100 mol. Mỗi lượt, 15 phần trăm nitơ và hydrogen phản ứng. Hãy nhìn @fig:hab-argon-builds-up.

- *(a)* Không có dòng xả thì sau 100 vòng có bao nhiêu argon trong khí? Và đường thấp nhất kết thúc ở đâu?
- *(b)* Bây giờ 2 phần trăm khí phía sau bình tách bị xả đi, kể cả argon. Ở trạng thái dừng, cứ 100 mol khí mới thì phải có 1 mol argon đi ra. Khi ấy trong khí đi đến chỗ xả có bao nhiêu mol argon?
- *(c)* Bao nhiêu mol nitơ và hydrogen đi vào tháp? (99 mol trong đó là khí mới.)
- *(d)* Vậy phần argon trước tháp là bao nhiêu? So với đồ thị.
- *(e)* Trong chính dòng xả, phần argon lớn hơn ở trước tháp. Vì sao?
:::

::: exercise exr:hab-two-points-one-heat {level=2 kind=data}
Từ bảng số năm 1923: ở 30 atm có 10,09 phần trăm ammonia ở 400 °C và 3,48 phần trăm ở 500 °C [@larson1923].

- *(a)* Tính $y/(1-y)^2$ cho cả hai điểm.
- *(b)* Vì sao để tìm nhiệt, bạn không cần áp suất tính bằng bar, thậm chí không cần cả số 0,3248?
- *(c)* Tính nhiệt của phản ứng từ hai điểm này.
- *(d)* Giả sử phần thứ nhất nhỏ hơn giá trị đúng 1 phần trăm của nó, và phần thứ hai lớn hơn 1 phần trăm. Lượng nhiệt thay đổi bao nhiêu?
- *(e)* Bảng cho 25 °C ghi $-46{,}1$ kJ/mol. Con số của bạn có mâu thuẫn với nó không?
:::

::: exercise exr:hab-who-waits {level=2 kind=context views=true}
Trên sắt có sáu bước, và một bước trong đó thì chậm (@fig:hab-steps).

- *(a)* *Bằng hình vẽ.* Vẽ sáu bước thành sáu quầy trong một văn phòng, quầy này sau quầy kia. Hàng người đứng đợi ở đâu? Ở đâu có người ngồi không đợi việc?
- *(b)* *Bằng phân tử.* Một nhà hoá học tìm ra một bề mặt bẻ N₂ dễ dàng, nhưng giữ các nguyên tử nitơ chặt đến mức chúng hầu như không rời đi. Bây giờ bước nào là bước chậm? Khi làm việc, bề mặt ấy trông ra sao?
- *(c)* *Bằng công thức.* Một chất trợ xúc tác hạ ngọn đồi của bước chậm từ 100 xuống 90 kJ/mol. Ở 450 °C, phản ứng nhanh lên bao nhiêu lần (@law:fas-arrhenius)?
- *(d)* Ngọn đồi của đường về thay đổi ra sao, và $K$ thay đổi ra sao?
:::

::: exercise exr:hab-methane-rest {level=2 kind=computation}
Khí mới của một nhà máy có hai vị khách trong 100 mol: 0,9 mol argon từ không khí và 0,6 mol methane mà cái lò để sót lại. Vòng được phép mang 12 phần trăm khách.

- *(a)* Cứ 100 mol khí mới thì xả đi bao nhiêu mol?
- *(b)* Bao nhiêu phần trăm nitơ và hydrogen bị mất?
- *(c)* Một lần rửa lạnh hơn lấy ra phần lớn các vị khách, chỉ còn lại 0,1 mol. Làm lại câu *(a)* và câu *(b)*.
- *(d)* Dòng xả của câu *(a)* được đem đốt. Hydrogen cho 241,8 kJ/mol và methane cho 802,3. Với 100 mol khí mới thì đó là bao nhiêu nhiệt, và phần nào trong đó đến từ methane?
- *(e)* Vậy dòng xả có bị "mất" không? Hãy nói trong một câu có chữ "giá trị".
:::

::: exercise exr:hab-ten-hectares {level=2 kind=estimation}
Một nông trại có mười hecta lúa mì. Mỗi năm, người nông dân bón 100 kg nitơ cho mỗi hecta và gặt được từ đó 5 t hạt. Trong hạt có 2 phần trăm nitơ.

- *(a)* Hãy đoán trước: chỗ ammonia cho cánh đồng này để vừa trong một cái va li, một chiếc xe tải nhỏ, hay một toa tàu hoả? Hãy coi nó là chất lỏng, 0,6 kg trong một lít.
- *(b)* Tính khối lượng ammonia và thể tích của nó.
- *(c)* Bao nhiêu năng lượng đã đi vào đó, với 28 GJ cho một tấn? Như thế là bao nhiêu lít dầu diesel, với 36 MJ trong một lít?
- *(d)* So lượng nitơ trong vụ gặt với lượng nitơ đã bón.
- *(e)* Một kilôgam hạt chứa 14 MJ. Phần nào của con số này đã đi vào chỗ ammonia của nó?
- *(f)* Nói "chúng ta ăn khí thiên nhiên" thì có đúng không? Hãy trả lời bằng câu *(d)* và câu *(e)*.
:::

::: exercise exr:hab-second-bed {level=2 kind=computation}
Hãy đi theo tầng thứ hai của @fig:hab-stairs. Khí rời tầng thứ nhất ở 523 °C với 10,7 phần trăm ammonia. Một mol khí nhận 30 J cho mỗi độ.

- *(a)* Khí được làm mát xuống 430 °C. Bao nhiêu nhiệt rời khỏi 1 mol khí?
- *(b)* Trong tầng thứ hai, mỗi phần trăm thêm đem lại 14,7 độ. Tầng này kết thúc ở 14,6 phần trăm. Ở đó khí nóng bao nhiêu?
- *(c)* Ở 200 bar, thứ khí này cân bằng ở 507 °C. Tầng này dừng cách đó bao nhiêu, và có đúng như bài nói không?
- *(d)* Nếu thiết bị làm mát hỏng thì tầng thứ hai làm được gì? Hãy dùng @fig:hab-one-bed.
- *(e)* Tầng thứ nhất làm ra 7,7 phần trăm, tầng thứ hai 3,9. Vì sao tầng nào cũng làm ra ít hơn tầng trước nó?
:::

::: exercise exr:hab-check-a-sentence {level=2 kind=context}
*Kiểm tra một câu.* Câu này là tự nghĩ ra, nhưng bạn có thể gặp những câu giống nó: "Các nhà nghiên cứu đã tìm ra một chất xúc tác tăng gấp đôi hiệu suất ammonia."

- *(a)* Hãy nêu một nghĩa của chữ "hiệu suất" khiến câu này không thể đúng.
- *(b)* Hãy nêu một nghĩa mà với nó câu này có thể đúng.
- *(c)* Trong một cái ống thử nhỏ, chất xúc tác cũ làm ra 5 phần trăm ammonia, chất mới 10. Cả hai ống đều ở 450 °C và 100 bar. Mỗi ống còn cách đích bao xa, nếu đích nằm ở 14,5 phần trăm?
- *(d)* Một nhà máy đã biến 95 phần trăm khí của mình thành ammonia. Chất xúc tác mới có tăng gấp đôi con số ấy được không? Nó tiết kiệm được gì?
- *(e)* Hãy viết lại câu ấy sao cho đúng mà vẫn ngắn.
:::

## Cho một buổi tối dài

::: exercise exr:hab-two-hills {level=3 kind=derivation views=true}
Một thứ khí có phần ammonia cố định. Tốc độ tổng cộng của nó là $r = r_\mathrm f - r_\mathrm b$, như trong @der:hab-best-temperature. Hai ngọn đồi là $E_\mathrm f$ = 100 và $E_\mathrm b$ = 150 kJ/mol.

- *(a)* *Bằng hình vẽ.* Phác $r_\mathrm f$ và $r_\mathrm b$ theo nhiệt độ trong cùng một hình vẽ. Chúng cắt nhau ở đâu? Khoảng hở giữa chúng rộng nhất ở đâu?
- *(b)* *Bằng phân tử.* Hãy nói trong hai câu vì sao cái nóng giúp đường về nhiều hơn đường đi.
- *(c)* *Bằng công thức.* Chứng tỏ rằng ở nhiệt độ tối ưu thì $r_\mathrm b/r_\mathrm f = E_\mathrm f/E_\mathrm b$. Phần nào của tốc độ đi tới còn lại thành tốc độ tổng cộng?
- *(d)* Với 15 phần trăm ammonia và 200 bar, khí cân bằng ở 504 °C. Lấy $r_\mathrm f = 1$ ở 450 °C, hãy tính $r$ ở 400, 440, 465, 490 và 504 °C. (Dùng $r_\mathrm b/r_\mathrm f = \mathrm e^{-(E_\mathrm b - E_\mathrm f)(1/T - 1/T_\mathrm{eq})/R}$.)
- *(e)* Vẽ năm điểm ấy. Nếu phải nhầm thì bạn muốn nhầm về phía nào của nhiệt độ tối ưu?
:::

::: exercise exr:hab-pressure-proof {level=3 kind=derivation}
Áp suất cao hơn có phải lúc nào cũng cho nhiều ammonia hơn không, và có bao giờ nó cho tất cả không?

- *(a)* Chứng tỏ rằng $y/(1-y)^2$ lớn lên khi $y$ đi từ 0 đến 1. Từ đó suy ra điều gì cho $y$ khi áp suất tăng?
- *(b)* Chứng tỏ rằng với $c$ nhỏ thì phần ammonia là $y \approx c$. Nó thay đổi ra sao khi bạn tăng gấp đôi một áp suất thấp?
- *(c)* Chứng tỏ rằng với $c$ lớn thì $1 - y \approx 1/\sqrt c$.
- *(d)* Ở 450 °C, $K = 0{,}0061$. Tính $y$ cho 10, 100 và 1000 bar. Quy tắc nào trong hai quy tắc tốt ở đầu nào?
- *(e)* Ở 450 °C, muốn có 90 phần trăm ammonia thì cần áp suất nào? Bạn nói gì với một nhà phát minh muốn xây thứ đó?
:::

::: exercise exr:hab-three-not-thirty {level=3 kind=computation}
Một chương trình cho khí vào mỗi tầng ở 400 °C và 200 bar, và dừng mỗi tầng 20 độ trước bức tường. Khí đi vào với 3 phần trăm. Sau mỗi tầng có phần ammonia này:

| Số tầng | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| phần trăm | 10,7 | 16,0 | 19,7 | 22,4 | 24,4 | 25,8 | 26,8 | 27,5 |

- *(a)* Vẽ dãy số này. Mỗi tầng mới đem lại gì?
- *(b)* Mỗi phần trăm ammonia đáng giá 10 đồng xu một ngày, và mỗi tầng cùng thiết bị làm mát của nó tốn 30 đồng xu một ngày. Bao nhiêu tầng là tốt nhất?
- *(c)* Bây giờ mỗi tầng chỉ tốn 15 đồng xu. Bao nhiêu tầng là tốt nhất? Quy tắc là gì?
- *(d)* Với ba mươi tầng, dãy số đến gần một giá trị cuối cùng và không vượt qua nó. Ở đó bức tường có nhiệt độ nào, và phần ammonia là bao nhiêu? Hãy dùng @fig:hab-against-temperature.
- *(e)* Nhà máy này có một cái vòng. Vì sao điều đó làm cho lí lẽ đòi nhiều tầng càng yếu đi?
:::

::: exercise exr:hab-price-of-power {level=3 kind=computation}
Một nhà máy có thể lấy hydrogen từ methane hoặc từ nước. Theo cách thứ nhất, một tấn ammonia cần 28 GJ khí thiên nhiên. Theo cách thứ hai, nó cần 178 kg hydrogen với 50 kWh cho mỗi kilôgam, và thêm 1,1 MWh cho không khí và việc nén. Chỉ tính năng lượng và carbon, bỏ máy móc ra ngoài.

- *(a)* Với một tấn thì đó là bao nhiêu điện?
- *(b)* Khí thiên nhiên giá 8 euro một GJ. Điện giá bao nhiêu một MWh thì hai cách tốn như nhau?
- *(c)* Bây giờ mỗi tấn carbon dioxide tốn 80 euro, và nhà máy dùng khí có 1,54 t. Tìm giá điện mới.
- *(d)* Trong một cuộc khủng hoảng, khí đắt gấp ba. Làm lại câu *(c)*.
- *(e)* Bản thân điện cũng có carbon trong đó. Đứng sau một kWh được phép có nhiều nhất bao nhiêu kilôgam carbon dioxide, nếu cách thứ hai không được bẩn hơn?
- *(f)* Kể ra hai khoản chi phí đã bị bỏ ngoài. Chúng đẩy về phía nào?
:::

::: exercise exr:hab-how-much-is-lost {level=3 kind=derivation}
Khí mới có phần argon $a$. Dòng xả có phần argon $b$.

- *(a)* Chứng tỏ rằng phần nitơ và hydrogen ra đi theo dòng xả là
$$ L = \frac{a\,(1-b)}{b\,(1-a)} . $$
- *(b)* Tính nó cho $a$ = 1 phần trăm và $b$ = 5, 10, 20 và 40 phần trăm. Vẽ một đồ thị.
- *(c)* Công thức cho gì với $b = a$ và với $b = 1$? Hãy nói bằng lời xem mỗi trường hợp là nhà máy kiểu gì.
- *(d)* Với 200 bar trong vòng, nitơ và hydrogen cộng lại chỉ có $(1-b) \times 200$ bar. Tính nó cho bốn giá trị. Nhà máy trả gì để mất ít?
- *(e)* Ở $b$ nào thì phần mất chỉ bằng một nửa so với ở 10 phần trăm?
:::

::: exercise exr:hab-steam-or-current {level=3 kind=context}
Máy nén của một nhà máy hiện đại cần khoảng 300 kWh cho mỗi tấn ammonia [@appl1997]. Có thể chạy nó bằng hơi nước từ nhiệt của nhà máy, hoặc bằng một động cơ điện.

- *(a)* 300 kWh là bao nhiêu GJ công?
- *(b)* Một tuabin hơi nước biến 30 phần trăm nhiệt thành công. Để làm việc này nó cần bao nhiêu nhiệt? So với 2,7 GJ mà chính phản ứng tổng hợp cho với mỗi tấn. Như thế có đủ không?
- *(c)* Ở Chương 3, còn chỗ nào có khí nóng đun sôi được nước?
- *(d)* Từ những năm 1960, các kĩ sư xây những nhà máy mà trong đó hơi nước của nhà máy chạy các cỗ máy lớn [@appl1997]. Hãy nêu một cái lợi và một cái phiền. (Hãy nghĩ đến giờ đầu tiên sau một lần ngừng.)
- *(e)* Một nhà máy dùng hydrogen từ nước thì không có lò. Cái gì chạy máy nén của nó? Và 2,7 GJ kia đi về đâu?
:::

::: exercise exr:hab-one-reactor {level=3 kind=data}
Một hãng nói: "Chất xúc tác của chúng tôi làm ra ammonia nhiều gấp ba lần chất của các bạn." Bạn có một thiết bị phản ứng trên giấy, ở 450 °C và 200 bar. Đây là phần ammonia lúc đi ra, theo thời gian khí ở trong tầng xúc tác. Mọi con số đều là tự nghĩ ra.

| Thời gian trong tầng, s | 1 | 2 | 4 | 8 | 16 | 32 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| chất xúc tác cũ, phần trăm | 3,6 | 6,6 | 11,3 | 17,2 | 21,7 | 23,2 |
| chất xúc tác mới, phần trăm | 11,3 | 17,2 | 21,7 | 23,2 | 23,3 | 23,3 |

- *(a)* Hãng ấy đã dùng điểm nào cho lời quảng cáo của mình?
- *(b)* Vẽ cả hai hàng, với thời gian theo từng bước gấp đôi (1, 2, 4, 8 cách đều nhau). Bạn thấy gì?
- *(c)* Chất xúc tác mới nhanh gấp bao nhiêu lần? Hãy cho một con số dùng được cho cả sáu cột.
- *(d)* Phép đo nào kiểm tra được rằng cả hai có cùng một đích? Bạn làm gì để không ai nói được "các bạn đợi chưa đủ lâu"? Hãy nhớ lại cách của Larson và Dodge.
- *(e)* Hãng ấy gửi lời quảng cáo thứ hai: "Ở 32 giây, chất của chúng tôi vẫn thắng, 23,3 so với 23,2." Bạn trả lời gì?
- *(f)* Hãy viết cho chất xúc tác này một lời quảng cáo trung thực mà vẫn khiến người ta muốn mua.
:::
