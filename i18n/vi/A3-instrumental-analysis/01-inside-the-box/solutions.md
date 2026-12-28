---
title: Lời giải
source: content/A3-instrumental-analysis/01-inside-the-box/solutions.md
source_hash: 8df4a4f4
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:five-boxes

1. Cái đèn yếu dần là nguồn. Dấu tay ở trên cốc, nên nó thuộc về mẫu. Sai bước sóng là bộ chọn. Ánh sáng từ cửa sổ rơi vào đầu dò. Chương trình làm tròn đến một chữ số sau dấu phẩy là con số.
2. Micrô là đầu dò. Cả hai đều là bộ chuyển đổi tín hiệu.
3. Nguồn là một cái đèn ở máy ảnh. Mẫu là biển số. Bộ chọn gồm ống kính và một tấm lọc cho màu của đèn. Đầu dò là con chip sau ống kính. Con số đến từ một bộ số hoá và một chương trình đọc chữ.
4. Bộ chọn. Cái cân không phân biệt được sức đẩy của gió với một vật nặng. Người đóng cửa sổ làm việc của hộp này.

:::

::: answer chk:from-light-to-a-current

1. \qty{22}{nA}. Ánh sáng cho $42 - 2 = \qty{40}{nA}$, một nửa của nó là 20, và dòng tối 2 vẫn còn đó.
2. Đèn đỏ, lớn hơn $675/450 = 1{,}5$ lần.
3. Không có gì chắc chắn. Nó bị bắt hoặc không bị bắt. Chỉ với một triệu photon, bạn mới nói được rằng một nửa trong số đó được đếm.
4. Nó có mặt trong số đọc của mẫu và trong số đọc của mẫu trắng, ở cùng một bước sóng, và phép chia làm nó mất đi.

:::

::: answer chk:from-a-current-to-a-number

1. Cầu thang 16 bậc là 4 bit, cầu thang 32 bậc là 5 bit, và đường trông trơn tru có 8 bit và 256 bậc.
2. $\qty{2}{V}/4096 = \qty{0.49}{mV}$.
3. Làm thẳng như vậy thì không. $1{,}90 \times 40 = 76$, vượt xa trần \qty{2}{V}. Trước hết phải trừ đi một điện áp không đổi \qty{1.90}{V}. Khi ấy phần còn lại là từ 0 đến \qty{0.05}{V}, và gấp 40 lần thì được từ 0 đến \qty{2}{V}.
4. Một bậc lớn bao nhiêu? Và khi bạn ấy thay đổi mẫu một chút, máy có còn chỉ đúng con số ấy không?

:::

::: answer chk:is-twice-as-much-twice-the-number

1. Năm điểm đầu. Điểm thứ sáu nằm hơi thấp hơn đường thẳng của các điểm kia, và hai điểm cuối nằm trên trần.
2. Gấp đôi. Hai phần ánh sáng là 0,503 và 0,251.
3. Một nửa của 0,92 là 0,46, mà số đọc là 0,71. Lần đọc thứ nhất nằm ở chỗ cong hoặc trên trần. Hãy pha loãng tiếp, đến khi nồng độ còn một nửa thì số đọc cũng còn một nửa, và chỉ dùng những số đọc ấy.
4. Số đọc run bao nhiêu? Và trần ở đâu? Độ dốc gấp mười mà độ run cũng gấp mười thì chẳng được lợi gì.

:::

::: answer chk:if-it-were-not-there

1. Cốc B, nước cam đã lọc trong, không có thuốc thử. Cốc A là nước có thuốc thử. Trong đó thiếu màu vàng của nước cam, nên màu của nước cam sẽ bị tính vào kết quả. Cốc C là nước cam đục, không có thuốc thử. Nó tán xạ ánh sáng, còn mẫu đã lọc thì không. Người cẩn thận đọc thêm một cốc nữa: nước có thuốc thử so với nước, vì thuốc thử có thể có màu riêng.
2. $(0{,}312 - 0{,}012)/(0{,}612 - 0{,}012) = 0{,}500$.
3. Không. Số đọc trống là số đọc của cái bát, khi chưa có đường, đặt ở đúng chỗ ấy trên đĩa cân.
4. Máy chỉ gì với nước không có chất độc ấy? Một con số không kèm mẫu trắng thì chẳng nói lên điều gì.

:::

## Bài tập

::: answer exr:ins-ph-meter

(a) Nguồn: không có nguồn riêng, các ion làm việc này. Mẫu: chất lỏng. Bộ chọn: lớp thuỷ tinh, nó trả lời cho các ion hydrogen. Đầu dò: lớp thuỷ tinh cùng với điện cực thứ hai, chúng cho một điện áp. Con số: bộ số hoá và màn hình. (b) Xem ở dưới. (c) Bộ chọn. (d) Người ta dùng hai chất lỏng có pH đã biết.

:::

::: solution exr:ins-ph-meter

*(a)* Bầu thuỷ tinh đứng trong hai hộp. Nó chọn, vì nó trả lời cho các ion hydrogen mạnh hơn nhiều so với các ion khác, và nó biến lượng ion ấy thành một điện áp [@wikipediaglasselectrode2026]. Trong hộp của nguồn không có bộ phận nào của máy. Năng lượng cho điện áp đến từ chính các ion, ở bên trong và bên ngoài lớp thuỷ tinh.

*(b)* Chẳng hạn: các ion hydrogen của chất lỏng bám lên thuỷ tinh, điều này *thành* một điện áp giữa hai điện cực, điện áp *thành* một số bậc, và một chương trình đổi số bậc ra pH.

*(c)* Nhiệt kế chỉ sức nóng của bất cứ thứ gì chạm vào nó. Lớp thuỷ tinh thì kén chọn. Vậy máy đo pH có một bộ chọn, và không ai phải tách riêng các ion hydrogen ra trước.

*(d)* Điện áp giữa hai mặt lớp thuỷ tinh không có số 0 tự nhiên, và không có thứ nước nào "không có ion hydrogen". Người ta đọc hai dung dịch đệm có pH đã biết rồi kẻ một đường thẳng qua chúng. Hai dung dịch đệm làm việc của mẫu trắng *và* của đường chuẩn.

:::

::: answer exr:ins-photons-violet

(a) $2{,}0 \times 10^{12}$. (b) \qty{0.16}{\micro A}. (c) \qty{0.28}{\micro A}. (d) Một photon cho một electron, dù năng lượng của nó là bao nhiêu.

:::

::: solution exr:ins-photons-violet

*(a)* Một photon có $hc/\lambda = \qty{4.97e-19}{J}$, nên mỗi giây có $N = \qty{1.0e-6}{}/\qty{4.97e-19}{} = \qty{2.01e12}{}$ photon.

*(b)* $i = 0{,}50 \times \qty{2.01e12}{} \times \qty{1.602e-19}{} = \qty{1.6e-7}{A}$.

*(c)* Số photon tăng $700/400 = 1{,}75$ lần, và dòng điện cũng vậy: \qty{0.28}{\micro A}.

*(d)* Năng lượng mỗi giây của *ánh sáng* như nhau trong cả hai trường hợp, và công suất là \qty{1.0}{\micro W}. Ở ánh sáng tím, nó đến thành những gói ít hơn và lớn hơn. Điốt đếm số gói.

:::

::: answer exr:ins-steps-3v

(a) \qty{0.81}{mV}. (b) 2 hoặc 3 bậc. (c) Mẫu trắng sẽ thành \qty{200}{V}. Trước hết hãy trừ điện áp của mẫu trắng.

:::

::: solution exr:ins-steps-3v

*(a)* $\qty{3.3}{V}/4096 = \qty{0.806}{mV}$.

*(b)* $2{,}0/0{,}806 = 2{,}5$. Máy thấy một thay đổi 2 hoặc 3 bậc. Kết quả có thể sai một phần năm, và không chương trình nào sửa được.

*(c)* Bộ khuếch đại nhân mọi thứ mà nó nhận được. Nó chỉ được nhận *hiệu số* giữa mẫu trắng và mẫu. Vậy trong hộp cần có một điện áp không đổi \qty{2.000}{V}, được trừ đi trước bộ khuếch đại. Khi ấy \qty{2.0}{mV} thành \qty{200}{mV}, tức là 248 bậc.

:::

::: answer exr:ins-three-values

(a) 0,051; 0,216 và 0,527. (b) 4,2 và 2,4. (c) Không phải mảng nào cả. Nó sẽ có 188.

:::

::: solution exr:ins-three-values

*(a)* Với 64: $v = 64/255 = 0{,}251$, và $((0{,}251 + 0{,}055)/1{,}055)^{2{,}4} = 0{,}290^{2{,}4} = 0{,}051$. Cũng theo cách ấy, ta được 0,216 và 0,527.

*(b)* $0{,}216/0{,}051 = 4{,}2$ và $0{,}527/0{,}216 = 2{,}4$. Khi giá trị tăng từng bậc bằng nhau, ánh sáng không tăng từng bậc bằng nhau, cũng không tăng cùng một số lần. Đó là một quy tắc riêng.

*(c)* Giá trị 192 gần đúng, với 0,527, nhưng một nửa ánh sáng là 188.

:::

::: answer exr:ins-three-samples

(a) 0,040 cho mỗi mg/L. (b) \qty{10}{mg/L}. (c) B nằm ở chỗ cong, quanh 29 hoặc \qty{30}{mg/L}, và không chắc. C nằm trên trần: hơn khoảng \qty{50}{mg/L}. (d) \qty{60}{mg/L}. (e) 29,5, nhỏ hơn số đúng 2 lần.

:::

::: solution exr:ins-three-samples

*(a)* Đường thẳng đi từ 0,02 của mẫu trắng đến 0,42 ở \qty{10}{mg/L}: $b_1 = 0{,}40/10 = 0{,}040$.

*(b)* $(0{,}42 - 0{,}02)/0{,}040 = \qty{10}{mg/L}$.

*(c)* Đường cong đạt 1,07 ở khoảng giữa 29 và \qty{30}{mg/L}. Ở đó nó đã kém dốc hơn, nên một sai số nhỏ của số đọc thành một sai số lớn hơn của nồng độ. Ở 1,20, đường cong nằm ngang. Mọi nồng độ trên khoảng \qty{50}{mg/L} đều cho số đọc này, và câu trung thực duy nhất là "hơn 50".

*(d)* $(0{,}26 - 0{,}02)/0{,}040 = \qty{6.0}{mg/L}$ trong cốc đã pha loãng, và gấp mười chừng ấy trong C, \qty{60}{mg/L}.

*(e)* $(1{,}20 - 0{,}02)/0{,}040 = 29{,}5$. Người ấy sai 2 lần, và trên màn hình chẳng có gì báo trước cho người ấy.

:::

::: answer exr:ins-unknown-box

(a) Bộ chọn là vị trí của đầu dò bên cạnh cốc. (b) Gần như không có gì. (c) Ánh sáng bay sang bên. Lúc đầu số đọc tăng, và khi có nhiều bùn thì nó lại giảm. (d) Độ đục của chất lỏng. Mẫu trắng là nước đã lọc trong chính cái cốc ấy.

:::

::: solution exr:ins-unknown-box

@fig:ins-answer-open-box có tên của các hộp.

::: figure fig:ins-answer-open-box {fig=a3-01-answer-open-box width=0.95}

Cái máy của @exr:ins-unknown-box với tên các hộp của nó.

:::

*(a)* Đèn: nguồn. Cốc: mẫu. Điốt: đầu dò. Bộ số hoá và màn hình: con số. Trong hình không có gì là tấm lọc. Nhưng đầu dò chỉ thấy ánh sáng đã đổi hướng. Ánh sáng đi thẳng không bao giờ đến được nó. Vậy ở đây *hình học* làm việc chọn.

*(b)* Nước sạch hầu như không gửi ánh sáng nào sang bên. Đầu dò chỉ số đọc tối của nó, cộng thêm một ít ánh sáng từ thành cốc.

*(c)* Mỗi hạt bùn hắt ánh sáng ra mọi phía, và một phần bay đến đầu dò. Khi ít hạt, bùn gấp đôi thì ánh sáng gấp đôi. Khi nhiều bùn, ánh sáng không vào sâu được trong cốc, và ánh sáng hắt sang bên cũng không ra được. Số đọc đi qua một đỉnh rồi giảm. Vậy *một* số đọc có thể ứng với hai lượng bùn. Hãy pha loãng rồi đọc lại!

*(d)* Nó đo độ đục của nước. Mẫu trắng là chính thứ nước ấy sau khi qua một giấy lọc tốt, trong chính cái cốc ấy. Hình vẽ của bạn cho biết ánh sáng đi đâu, đồ thị cho biết con số đi theo ra sao, và chỉ khi có cả hai mới thấy vì sao một lượng lớn có thể trông như một lượng nhỏ.

:::

::: answer exr:ins-window-in-the-corner

(a) 1; 0,584 và 0,296. (b) 1,97 và 1,71. (c) Ô trắng đã chạm trần. Thật ra nó ở gần 1,17. (d) Giảm độ phơi sáng.

:::

::: solution exr:ins-window-in-the-corner

*(a)* và *(b)* $0{,}584/0{,}296 = 1{,}97$ gần bằng 2, đúng như phải có. $1/0{,}584 = 1{,}71$ thì không.

*(c)* Hai ô tối hơn khớp với nhau. Ô trắng thì không khớp, và 255 là giá trị lớn nhất mà tệp có. Vậy ô trắng đã bị cắt cụt. Tính từ ô một nửa, nó phải là $2 \times 0{,}584 = 1{,}17$, mà tệp không ghi được số này.

*(d)* Bạn ấy làm ảnh tối đi, đến khi ô trắng có giá trị khoảng 230. Chụp lại mười lần cũng không ích gì. Sẽ được 255 cả mười lần.

:::

::: answer exr:ins-dark-left

(a) 0,301; 1,000 và 2,000. (b) 0,297; 0,963 và 1,703. (c) Bạn sẽ nghĩ rằng đường chuẩn của chất màu bị cong.

:::

::: solution exr:ins-dark-left

*(a)* Mẫu trắng trừ mức tối là \qty{1.000}{V}, nên các phần ánh sáng là 0,500; 0,100 và 0,010.

*(b)* Các phần ánh sáng thành $0{,}510/1{,}010 = 0{,}505$; 0,109 và 0,0198.

*(c)* Các điểm đúng nằm trên một đường thẳng đi qua gốc, có độ dốc 0,100 cho mỗi mg/L. Các điểm kia cong ra khỏi đường ấy, lệch 1, 4 và 15 phần trăm. Người ta sẽ đi tìm lí do trong hoá học của chất màu. Mà lí do là một cái cửa chắn sáng không ai đóng.

:::

::: answer exr:ins-gain-or-time

(a) 800 bậc trong cả hai trường hợp. Một bậc bằng 2,5 phần trăm của tín hiệu lúc đầu và 0,13 phần trăm về sau. (b) 5 phần trăm với bộ khuếch đại, 1,1 phần trăm với thời gian dài hơn. (c) Thời gian, trừ khi mẫu thay đổi.

:::

::: solution exr:ins-gain-or-time

*(a)* Cách nào cũng được $40 \times 20 = 800$, và $1/40 = 2{,}5$ phần trăm, $1/800 = 0{,}13$ phần trăm.

*(b)* Bộ khuếch đại nhận tín hiệu của 400 photon. Chúng run $\sqrt{400} = 20$, tức là 5 phần trăm, và bộ khuếch đại làm tín hiệu và độ run cùng lớn lên. Trong thời gian dài gấp hai mươi lần có 8000 photon, với độ run $\sqrt{8000} = 89$, tức là 1,1 phần trăm.

*(c)* Ở đây cầu thang *không* phải là nỗi phiền lớn nhất, và chỉ thời gian dài hơn mới chữa được nỗi phiền kia. Nếu có hàng triệu photon thì ánh sáng sẽ êm, và bộ khuếch đại là đủ. Người ta cũng chọn bộ khuếch đại khi mẫu thay đổi hoặc phai màu trong vài giây.

:::

::: answer exr:ins-dying-detector

(a) 0,301; 0,300; 0,302; 0,301 và 0,301. (b) Đèn hoặc đầu dò bị ốm, tấm kính thì khoẻ. (c) Độ run tăng từ 0,25 lên 0,36 phần trăm của mẫu trắng. (d) 0,456.

:::

::: solution exr:ins-dying-detector

*(a)* Các tỉ số là 0,500; 0,501; 0,499; 0,500 và 0,500.

*(b)* Mẫu trắng và tấm kính đã mất đi cùng một phần. Tấm kính không thay đổi, vì tỉ số của nó giữ nguyên. Có thể đèn yếu đi, có thể đầu dò bắt được ít photon hơn. Bảng số không phân biệt được hai điều này, vì cả hai số đọc đều đi qua cả hai hộp. Lắp một cái đèn thứ hai, giữ nguyên đầu dò, thì sẽ biết.

*(c)* \qty{0.002}{V} bằng 0,25 phần trăm của 0,800 và 0,36 phần trăm của 0,560. Câu trả lời vẫn đúng, nhưng kém sắc nét dần. Rồi sẽ có ngày cái máy quá cùn cho công việc, dù trung bình của nó vẫn tốt.

*(d)* $-\log_{10}(0{,}280/0{,}800) = 0{,}456$, lớn hơn số đúng một nửa. Ai đọc mẫu trắng mỗi lần thì không bị sự mất mát chậm này làm hại.

:::

::: answer exr:ins-six-digits

(a) 16 777 216. (b) 0,4122 với 0,0019, nên hai chữ số là chắc và có thể viết thêm chữ số thứ ba. (c) Số chữ số không phải là thước đo của sai số. (d) Chẳng hạn: mười lần đọc phân tán bao nhiêu, và máy chỉ gì với mẫu trắng?

:::

::: solution exr:ins-six-digits

*(a)* $2^{24} = \qty{16777216}{}$, hơn 7 bậc luỹ thừa của mười.

*(b)* Trung bình là 0,41222 và độ lệch chuẩn là 0,0019. Chữ số thứ hai là chắc, chữ số thứ ba run 2 đơn vị. Ta viết 0,412 với độ lệch chuẩn 0,002. Ba chữ số cuối trên màn hình chỉ là các bậc của cầu thang.

*(c)* Bộ số hoá không phải là cái hộp run nhiều nhất. Dưới cùng một độ run, một cầu thang mịn hơn chẳng thay đổi được gì. Và "chính xác" thì phải có nghĩa là "gần với giá trị thật", điều mà màn hình không hề biết.

*(d)* Mười lần đọc cùng một cái cốc có độ lệch chuẩn bao nhiêu? Máy chỉ gì với một tấm kính có giá trị đã biết từ nơi khác? Nó còn thẳng đến số đọc nào? Đó là ba câu, và câu nào cũng đáng giá hơn một chữ số.

:::

::: hint exr:ins-grey-ink

Hãy cắt một mẩu của ô, rộng đúng một lần lặp, rồi cộng ánh sáng từ hai phần của nó. Với *(d)*: khi mực loang, tổng hai phần ánh sáng của các ô 1/4 và 3/4 thay đổi ra sao?

:::

::: answer exr:ins-grey-ink

(b) Lớn nhất ở ô có ít màu trắng nhất: 35 phần trăm với 1/8 và 1,7 phần trăm với 3/4. (c) $w - 2\delta/p$, vậy là 0,100 và 0,475. (d) Tổng ánh sáng của các ô 1/4 và 3/4 giảm từ $1 + k$ xuống thấp hơn khoảng 0,05, và các điểm không còn nằm trên cùng một đường cong trơn với ô trắng.

:::

::: solution exr:ins-grey-ink

*(a)* Một mẩu có bề rộng 1 gồm phần $w$ là giấy, gửi đi $w \times 1$, và phần $1 - w$ là mực, gửi đi $(1 - w)k$. Với $w = 1$ tổng bằng 1, và với $w = 0$ tổng bằng $k$, đúng như phải có.

*(b)* $(s - w)/w = (1 - w)k/w$. Với $w = 1/8$, số này là $7 \times 0{,}05 = 0{,}35$. Với $w = 3/4$, nó là $0{,}05/3 = 0{,}017$. Các ô tối cần hiệu chỉnh, còn các ô sáng hầu như không thấy ảnh hưởng gì.

*(c)* Mỗi lần lặp có một sọc trắng với hai mép, và nó mất $\delta$ ở mỗi mép. Bề rộng màu trắng giảm từ $wp$ xuống $wp - 2\delta$, và phần trắng thành $w' = w - 2\delta/p$. Với $2\delta/p = 0{,}10/4 = 0{,}025$, ta được $0{,}125 - 0{,}025 = 0{,}100$ và 0,475. *Cùng* một đoạn dài ấy lấy mất một phần năm của sọc trắng mảnh nhất và một phần hai mươi của ô một nửa.

*(d)* Khi mực nằm yên tại chỗ, hai ô 1/4 và 3/4 cùng gửi đi $\frac14 + \frac34 k + \frac34 + \frac14 k = 1 + k$. Khi mực loang, mỗi ô mất 0,025 phần trắng, và tổng giảm khoảng 0,05. Mọi ô có sọc đều tối đi cùng một phần 0,025, còn ô trắng và ô đen thì không, vì chúng không có mép. Nếu bạn vẽ đường cong với những phần trắng đo bằng thước thì các ô có sọc nằm hơi thấp quá, và gần ô trắng có một bước nhảy. Một tấm thẻ thứ hai có sọc rộng gấp đôi sẽ giải quyết dứt điểm. Phần mất đi của nó chỉ bằng một nửa, nên cùng một ô ở đó trông sáng hơn.

:::

::: hint exr:ins-photons-in-the-eye

Hãy đi ba bước: số lumen trên trang giấy, số oát rời trang giấy, phần đi vào mắt. Bạn cần diện tích con ngươi tính bằng mét vuông.

:::

::: answer exr:ins-photons-in-the-eye

(a) Khoảng \qty{0.08}{W}. (b) Khoảng 1 phần trong 40 000. (c) Khoảng $6 \times 10^{12}$. (d) Đó là khoảng \qty{2}{\micro W}: không.

:::

::: solution exr:ins-photons-in-the-eye

*(a)* Trang giấy có \qty{0.062}{m^2} và nhận $500 \times 0{,}062 = 31$ lumen. Nó gửi lại 25 lumen, và $25/300 = \qty{0.083}{W}$.

*(b)* Con ngươi có diện tích $\pi (\qty{2e-3}{m})^2 = \qty{1.26e-5}{m^2}$. Phần ánh sáng là $\qty{1.26e-5}{}/(\pi \times 0{,}40^2) = \qty{2.5e-5}{}$.

*(c)* $0{,}083 \times \qty{2.5e-5}{} = \qty{2.1e-6}{W}$. Một photon \qty{550}{nm} có \qty{3.6e-19}{J}, nên mỗi giây có khoảng \qty{5.8e12}{} photon.

*(d)* Đó là hai lần micrôoát của chúng ta. Vậy đọc sách không phải là việc của một đầu dò cho ánh sáng yếu, và mắt còn dư sức rất nhiều. Trong một căn phòng chỉ có một phần nghìn chừng ấy ánh sáng, mỗi giây ta vẫn nhận hàng nghìn triệu photon, và vẫn tìm được cửa. Con số 300 lumen cho mỗi oát là giá trị cao nhất với ánh sáng trắng. Với một cái đèn thật, mỗi oát ánh sáng cho ít lumen hơn, nên có nhiều photon hơn. Lệch 3 lần không quan trọng ở đây.

:::

::: hint exr:ins-between-two-steps

Hãy vẽ đoạn từ bậc $n$ đến bậc $n + 2$ thành một đoạn thẳng. Điện áp cùng với phần cộng thêm nằm ở đâu, và phần nào của đoạn ấy cao hơn bậc $n + 1$?

:::

::: answer exr:ins-between-two-steps

(a) Lần nào cũng là $n$, và trung bình là $n$. (c) $n + f$. (d) Không.

:::

::: solution exr:ins-between-two-steps

*(a)* Điện áp luôn như cũ, cao hơn bậc $n$ và thấp hơn bậc $n + 1$. Mọi số đọc đều là $n$, và trung bình sai một lượng $f$. Một trăm lần đọc cũng không giúp được gì.

*(b)* Phần cộng thêm $u$ nằm giữa 0 và 1, giá trị nào cũng có khả năng như nhau. Điện áp cùng với phần cộng thêm là $n + f + u$. Bộ số hoá nói $n + 1$ khi $f + u \ge 1$, tức là khi $u \ge 1 - f$. Đoạn từ $1 - f$ đến 1 có độ dài $f$, nên điều này xảy ra trong phần $f$ của tất cả các lần đọc. Trong các lần còn lại, bộ số hoá nói $n$.

*(c)* Trung bình là $(1 - f)\,n + f\,(n + 1) = n + f$, đúng giá trị thật. *Độ run đã mang hiểu biết vượt qua cái bậc.* Bây giờ đọc nhiều lần thì có ích, còn khi không có độ run thì không. Các máy đo dùng điều này một cách có chủ ý [@wikipediaadc2026]. Nó không làm một bộ số hoá sai thành đúng. Nếu các bậc nằm sai độ cao thì chúng vẫn sai như thế.

*(d)* Sau bộ số hoá, mọi số đọc đều là $n$, và $f$ đã mất. Điều đã mất ở một hộp thì không tìm lại được ở hộp sau. Các số ngẫu nhiên trong chương trình chỉ thêm nhiễu mà thôi.

:::

::: hint exr:ins-two-blanks-sea-water

Có hai thứ để chọn, mẫu trắng và độ dốc. Hãy thay đổi mỗi lần một thứ, và bạn được bốn câu trả lời.

:::

::: answer exr:ins-two-blanks-sea-water

(a) 0,43 và \qty{0.24}{mg/L}. (b) 1,8 lần. Mẫu trắng gây ra 2,1 lần, và độ dốc gây ra 1,2 lần theo chiều ngược lại. (c) Trong muối có kim loại ấy hay không.

:::

::: solution exr:ins-two-blanks-sea-water

*(a)* Nước tinh khiết: $(0{,}019 - 0{,}002)/0{,}040 = \qty{0.43}{mg/L}$. Nước muối: $(0{,}019 - 0{,}011)/0{,}034 = \qty{0.24}{mg/L}$.

*(b)* Hai kết quả khác nhau 1,8 lần. Với mẫu trắng đúng và độ dốc sai, ta được $0{,}008/0{,}040 = 0{,}20$. Vậy mẫu trắng đưa kết quả từ 0,43 xuống 0,20, giảm 2,1 lần. Độ dốc đưa nó từ 0,20 lên 0,24, tăng 1,2 lần. Hai sai số đi ngược chiều nhau và che bớt cho nhau. Điều đó chẳng đáng mừng.

*(c)* Muối có thể mang theo một vết của kim loại ấy. Khi đó một phần của 0,011 không phải do muối mà do kim loại, và ta trừ đi quá nhiều. Người ta đọc nước muối ở một bước sóng thứ hai, hoặc làm sạch nó, hoặc tìm mua muối có hàm lượng đã biết.

*(d)* Chẳng hạn: "Mẫu trắng là nước muối pha từ ..., đi qua cùng các bước như mẫu; nó cho số đọc 0,011, so với 0,002 của nước tinh khiết." Có câu này, người khác quyết định được nên tin con số \qty{0.24}{mg/L} đến đâu.

:::
